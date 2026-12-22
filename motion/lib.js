// Shared toolbox for MARK II motion videos: easing, 3D text, tickets/cards, particles, post effects, captions.
// Everything is a pure function of time, so any frame can be rendered alone.
import * as THREE from 'three';
import { TTFLoader } from 'three/examples/jsm/loaders/TTFLoader.js';
import { Font } from 'three/examples/jsm/loaders/FontLoader.js';
import { TextGeometry } from 'three/examples/jsm/geometries/TextGeometry.js';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/examples/jsm/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
export { THREE, RoundedBoxGeometry };

export const C = { cyan: 0x35d6ff, orange: 0xff6a2b, yellow: 0xffc93c, red: 0xff2e4d, white: 0xf4f8ff, ink: 0x04070d, navy: 0x0b1626 };
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const seg = (t, a, b) => cl((t - a) / (b - a));
export const eo = (k, p = 3) => 1 - Math.pow(1 - cl(k), p);           // ease out
export const ei = (k, p = 3) => Math.pow(cl(k), p);                   // ease in
export const eio = k => { k = cl(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
export const back = (k, s = 1.7) => { k = cl(k); if (k <= 0) return 0; return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); };
export const spring = (x, f = 3.2, z = 5) => x <= 0 ? 0 : 1 - Math.exp(-z * x) * Math.cos(f * 2 * Math.PI * x * .5);
export const rng = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// decaying shake after an impact at time t0
export const shake = (t, t0, amp = .2, d = .45) => { const u = t - t0; if (u < 0 || u > d) return [0, 0]; const k = amp * Math.pow(1 - u / d, 2); return [k * Math.sin(u * 91), k * Math.cos(u * 77)]; };

let font3d;
export async function loadFonts() {
  const buf = await (await fetch('/assets/Inter-Black.otf')).arrayBuffer();
  font3d = new Font(new TTFLoader().parse(buf));
  for (const [n, f] of [['Black', 'Inter-Black.otf'], ['XBold', 'Inter-ExtraBold.otf'], ['Semi', 'Inter-SemiBold.otf'], ['Mono', 'DejaVuSansMono-Bold.ttf']]) {
    const ff = new FontFace(n, `url(/assets/${f})`); await ff.load(); document.fonts.add(ff);
  }
}
// extruded, bevelled, centred 3D word. Returns a Mesh with .size
export function text3(str, { size = 1, depth = .28, mat, side, bevel = .02, tight = .94 } = {}) {
  const g = new TextGeometry(str, { font: font3d, size, depth: depth * size, curveSegments: 6, bevelEnabled: true, bevelThickness: bevel * size, bevelSize: bevel * size * .7, bevelSegments: 2 });
  g.computeBoundingBox(); const b = g.boundingBox, s = new THREE.Vector3(); b.getSize(s);
  g.translate(-(b.min.x + s.x / 2), -(b.min.y + s.y / 2), -(b.min.z + s.z / 2)); g.scale(tight, 1, 1); s.x *= tight;
  const m = new THREE.Mesh(g, side ? [mat, side] : mat); m.size = s; m.castShadow = m.receiveShadow = true; return m;
}
// a word as separate letters (Group with .letters), for letter-by-letter motion
export function letters3(str, opt = {}) {
  const G = new THREE.Group(); G.letters = []; const sz = opt.size || 1; let x = 0; const gap = sz * .07;
  for (const ch of str) { if (ch === ' ') { x += sz * .35; continue; } const m = text3(ch, opt); m.position.x = x + m.size.x / 2; m.userData.x = m.position.x; x += m.size.x + gap; G.add(m); G.letters.push(m); }
  const w = x - gap; for (const m of G.letters) { m.position.x -= w / 2; m.userData.x = m.position.x; } G.width = w; return G;
}
export const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .35, metalness: .1, ...o });
export const glow = (color, k = 2.2, o = {}) => new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(k), toneMapped: true, ...o });

export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
export async function imageTex(url) { const t = await new THREE.TextureLoader().loadAsync(url); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }

// studio lighting used for reflections: dark room with coloured softboxes
export function studioEnv(renderer, boxes) {
  const s = new THREE.Scene(); s.background = new THREE.Color(0x2c3446);
  for (const [col, k, x, y, z, w, h] of boxes) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); }
  const p = new THREE.PMREMGenerator(renderer); const rt = p.fromScene(s, .03); return rt.texture;
}
export function softSprite(color, k = 1) {
  const t = canvasTex(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.35, 'rgba(255,255,255,.35)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  return new THREE.SpriteMaterial({ map: t, color: new THREE.Color(color).multiplyScalar(k), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true });
}
// floating dust that gives depth to every shot
export function dust(n, box, color, size, seed = 7) {
  const r = rng(seed), p = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) p[i * 3 + k] = (r() - .5) * box[k];
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  return new THREE.Points(g, new THREE.PointsMaterial({ map: softSprite(0xffffff).map, color, size, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
}
// instanced cubes thrown from a point: burst.set(u) with u = seconds since the hit
export function burst(n, { size = .08, speed = 6, grav = 9, mat, seed = 3, spread = [1, 1, 1], up = .6, origin = [0, 0, 0], area = [0, 0, 0], life = 1.6, floor = null }) {
  const r = rng(seed), m = new THREE.InstancedMesh(new THREE.BoxGeometry(size, size, size), mat, n); m.frustumCulled = false; const P = [];
  for (let i = 0; i < n; i++) { const v = new THREE.Vector3((r() - .5) * 2 * spread[0], (r() - .5 + up) * 2 * spread[1], (r() - .5) * 2 * spread[2]).normalize().multiplyScalar(speed * (.25 + r())); P.push({ v, o: [origin[0] + (r() - .5) * area[0], origin[1] + (r() - .5) * area[1], origin[2] + (r() - .5) * area[2]], a: r() * 9, w: (r() - .5) * 18, s: .35 + r() * 1.3 }); }
  const O = new THREE.Object3D();
  m.set = u => { m.visible = u > 0 && u < life; if (!m.visible) return; P.forEach((q, i) => { const dr = (1 - Math.exp(-1.6 * u)) / 1.6; let y = q.o[1] + q.v.y * dr - grav * u * u * .5; if (floor !== null) y = Math.max(floor + size * q.s / 2, y); O.position.set(q.o[0] + q.v.x * dr, y, q.o[2] + q.v.z * dr); O.rotation.set(q.a + q.w * u, q.a * 2 + q.w * u, 0); O.scale.setScalar(q.s * (1 - ei(u / life, 4))); O.updateMatrix(); m.setMatrixAt(i, O.matrix); }); m.instanceMatrix.needsUpdate = true; };
  m.set(-1); return m;
}
// tube along an arc (open loop): a0..a1 radians
export class Arc extends THREE.Curve { constructor(r, a0, a1) { super(); Object.assign(this, { r, a0, a1 }); } getPoint(t, o = new THREE.Vector3()) { const a = lerp(this.a0, this.a1, t); return o.set(Math.cos(a) * this.r, Math.sin(a) * this.r, 0); } }
export const arcGeo = (r, tube, a0, a1, n = 160) => new THREE.TubeGeometry(new Arc(r, a0, a1), n, tube, 14, false);

const FX = { uniforms: { tDiffuse: { value: null }, ca: { value: .0015 }, whip: { value: new THREE.Vector2() }, zoom: { value: 0 }, flash: { value: 0 }, fcol: { value: new THREE.Color(1, 1, 1) }, seed: { value: 0 }, vig: { value: .55 }, grain: { value: .035 }, dark: { value: 0 } },
  vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `varying vec2 v;uniform sampler2D tDiffuse;uniform float ca,zoom,flash,seed,vig,grain,dark;uniform vec2 whip;uniform vec3 fcol;
  float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+seed)*43758.5453);}
  vec3 S(vec2 u){vec2 d=(u-.5)*ca*2.;return vec3(texture2D(tDiffuse,u+d).r,texture2D(tDiffuse,u).g,texture2D(tDiffuse,u-d).b);}
  void main(){vec3 c;float b=length(whip)+abs(zoom);
   if(b>.0005){c=vec3(0.);float j=h(v*991.)-.5;for(int i=0;i<12;i++){float k=(float(i)+j)/11.-.5;vec2 u=v+whip*k+(v-.5)*zoom*k;c+=S(clamp(u,.001,.999));}c/=12.;}else c=S(v);
   float r=length((v-.5)*vec2(.9,1.05));c*=1.-vig*smoothstep(.25,.85,r);c+=(h(v*777.)-.5)*grain;c=mix(c,fcol,flash);c*=1.-dark;gl_FragColor=vec4(c,1.);}` };

export function makeStage(canvas, W, H) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true }); renderer.setPixelRatio(1); renderer.setSize(W, H, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
  const comp = new EffectComposer(renderer, rt), rp = new RenderPass(new THREE.Scene(), new THREE.PerspectiveCamera()), bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .4, .5, 1.0), fx = new ShaderPass(FX);
  comp.addPass(rp);
  // cap highlights before the bloom so chrome and lamps never white out the frame
  comp.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null } }, vertexShader: FX.vertexShader, fragmentShader: 'varying vec2 v;uniform sampler2D tDiffuse;void main(){vec3 c=texture2D(tDiffuse,v).rgb;float m=max(c.r,max(c.g,c.b));gl_FragColor=vec4(m>1.?c*(1.+min(m-1.,3.)*.35)/m:c,1.);}' }));
  comp.addPass(bloom); comp.addPass(new OutputPass()); comp.addPass(fx);
  return { renderer, bloom, fx: fx.uniforms, render(scene, camera) { rp.scene = scene; rp.camera = camera; comp.render(); } };
}

// word-synced captions: chunks of 1-4 words, the spoken word pops in colour
export function captions(words, { max = 3, y = .735, size = 78, colors = {} } = {}) {
  const chunks = []; let cur = [];
  words.forEach((w, i) => { cur.push(w); const end = /[.?!,]$/.test(w.t) || w.t.endsWith('...'); const chars = cur.reduce((a, b) => a + b.t.length + 1, 0); if (end || cur.length >= max || chars > 15 || i === words.length - 1) { chunks.push(cur); cur = []; } });
  chunks.forEach((c, i) => { c.a = c[0].s - .04; c.b = i + 1 < chunks.length ? Math.min(chunks[i + 1][0].s - .04, c[c.length - 1].e + .35) : c[c.length - 1].e + .2; });
  return (g, W, H, t, off = 0) => {
    const c = chunks.find(c => t >= c.a && t < c.b); if (!c) return; const k = back(seg(t, c.a, c.a + .13), 2.2);
    g.save(); g.translate(W / 2, H * (y + off)); g.scale(lerp(.8, 1, k), lerp(.8, 1, k)); g.textAlign = 'left'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    let s = size; const T = c.map(w => w.t.replace(/\.\.\.$/, '').replace(/[.,]$/, '').toUpperCase()); const meas = () => { g.font = `${s}px Black`; const sp = g.measureText(' ').width * 1.05; const ws = T.map(x => g.measureText(x).width); return [ws, sp, ws.reduce((a, b) => a + b, 0) + sp * (T.length - 1)]; };
    let [ws, sp, tw] = meas(); if (tw > W * .86) { s *= W * .86 / tw;[ws, sp, tw] = meas(); }
    let x = -tw / 2; T.forEach((x0, i) => { const w = c[i], on = t >= w.s - .03, act = on && t < (c[i + 1]?.s ?? 1e9) - .03; g.globalAlpha = on ? 1 : .35; g.shadowColor = 'rgba(0,0,0,.75)'; g.shadowBlur = 26; g.shadowOffsetY = 6; g.lineWidth = s * .17; g.strokeStyle = 'rgba(3,6,12,.95)'; const dy = act ? -6 * (1 - seg(t, w.s, w.s + .16)) : 0; g.strokeText(x0, x, dy); g.shadowBlur = 0; g.shadowOffsetY = 0; g.fillStyle = act ? (colors[w.t.toLowerCase().replace(/[^a-z']/g, '')] || '#ffc93c') : '#ffffff'; g.fillText(x0, x, dy); x += ws[i] + sp; });
    g.restore();
  };
}
