import { THREE, RoundedBoxGeometry, C, cl, lerp, seg, eo, ei, eio, back, spring, rng, shake, loadFonts, text3, letters3, std, glow, canvasTex, imageTex, studioEnv, softSprite, dust, burst, arcGeo, makeStage, captions } from '../../lib.js';
import words from './words.js';
const W = document.getElementById('gl').width, H = document.getElementById('gl').height, DUR = 33.87, TAU = Math.PI * 2;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
await loadFonts();
const st = makeStage(document.getElementById('gl'), W, H), out = document.getElementById('out').getContext('2d');
const env = studioEnv(st.renderer, [[C.white, 3.4, 0, 6, 1, 7, 2], [C.cyan, 2.4, -7, 1, 2, 2, 8], [C.orange, 2.4, 7, 0, 1, 2, 8], [C.white, 1.2, 0, 1, 8, 9, 1.2]]);
const strip = await imageTex('/assets/app_strip.png');

// ---------- helpers for this film ----------
function shot(a, b, { fog = [0x04070d, 9, 30], bg = 0x04070d, envK = .7, fov = 52 } = {}) {
  const s = new THREE.Scene(); s.background = new THREE.Color(bg); s.fog = new THREE.Fog(...fog); s.environment = env; s.environmentIntensity = envK;
  const cam = new THREE.PerspectiveCamera(fov, W / H, .05, 120); return { a, b, scene: s, cam, look: (px, py, pz, tx, ty, tz, roll = 0) => { cam.position.set(px, py, pz); cam.up.set(0, 1, 0); cam.lookAt(tx, ty, tz); cam.rotateZ(roll); } };
}
const spot = (s, col, k, x, y, z, tx = 0, ty = 0, tz = 0, ang = .5, sh = true) => { const l = new THREE.SpotLight(col, k * .62, 0, ang, .7, 1.6); l.position.set(x, y, z); l.target.position.set(tx, ty, tz); if (sh) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.0006; l.shadow.normalBias = .03; } s.add(l, l.target); return l; };
const pt = (s, col, k, x, y, z, d = 0) => { const l = new THREE.PointLight(col, k * .3, d, 1.7); l.position.set(x, y, z); s.add(l); return l; };
const floor = (s, col = 0x0a111c, r = .32, y = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), std(col, { roughness: r, metalness: .55 })); m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true; s.add(m); return m; };
const fitW = (m, w) => { const k = w / (m.size ? m.size.x : m.width); m.scale.setScalar(k); m.userData.k = k; return m; };
const hide = (o, v) => { o.visible = v; return v; };
const S = [];

// ---------- 1 · START crushed by FINISH ----------

{
  const s = shot(0, 3.34, { bg: 0x1238c8, fog: [0x1238c8, 9, 30] }), sc = s.scene; floor(sc, 0x1238c8, .55).material.metalness = 0; sc.add(new THREE.HemisphereLight(0x9db8ff, 0x1a3cff, 1.1));
  const key = spot(sc, 0xfff0e0, 160, -3, 8, 6, 0, .6, 0, .5), rim = pt(sc, C.cyan, 40, 3.5, 2.5, -3), red = pt(sc, C.red, 0, 0, 1.2, 3.5);
  const start = letters3('START', { size: 1, depth: .5, mat: std(C.orange, { roughness: .28, emissive: C.orange, emissiveIntensity: .25 }), side: std(0xa83a10, { roughness: .4 }) }); fitW(start, 3.05); sc.add(start);
  const sh0 = start.letters[0].size.y * start.userData.k;
  const mono = new THREE.Group(), body = new THREE.Mesh(new RoundedBoxGeometry(3.7, 3.5, 1.9, 4, .06), std(0xe9edf5, { roughness: .55 })); body.castShadow = body.receiveShadow = true; body.position.y = 1.75; mono.add(body);
  const chk = canvasTex(1024, 128, (g, w, h) => { for (let i = 0; i < 32; i++) for (let j = 0; j < 4; j++) { g.fillStyle = (i + j) % 2 ? '#0a0d14' : '#f4f6fb'; g.fillRect(i * 32, j * 32, 32, 32); } });
  for (const y of [.36, 3.14]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(3.6, .45), new THREE.MeshStandardMaterial({ map: chk, roughness: .5 })); p.position.set(0, y, .956); mono.add(p); }
  const fin = fitW(text3('FINISH', { size: 1, depth: .35, mat: std(C.red, { roughness: .3, emissive: C.red, emissiveIntensity: .45 }), side: std(0x7d1022) }), 3.2); fin.position.set(0, 1.75, 1.02); mono.add(fin); sc.add(mono);
  const deb = burst(170, { size: .11, speed: 7, mat: std(C.orange, { emissive: C.orange, emissiveIntensity: .5 }), area: [3.2, .1, 1], spread: [1.3, .7, 1.4], origin: [0, .25, .5], floor: 0, seed: 11 }), deb2 = burst(140, { size: .07, speed: 5, mat: std(0xcfd6e4), area: [3.6, .1, 1.6], spread: [1.6, .4, 1.3], origin: [0, .1, .6], floor: 0, seed: 4 }); sc.add(deb, deb2);
  const ringM = new THREE.MeshBasicMaterial({ color: 0xffd9c0, transparent: true, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false }), wave = new THREE.Mesh(new THREE.RingGeometry(.93, 1, 80), ringM); wave.rotation.x = -Math.PI / 2; wave.position.y = .02; sc.add(wave);
  const du = dust(220, [9, 7, 9], 0xffc9a0, .05); du.position.y = 3; sc.add(du);
  const T = 2.6;
  s.update = t => {
    const hit = t >= T, u = t - T, sq = hit ? lerp(1, .1, eo(u / .07)) : 1, strain = seg(t, .24, .5) * (1 - seg(t, 1.6, 1.9)), scared = seg(t, 1.7, 2.4);
    start.letters.forEach((m, i) => { const p = spring(t + .42 - i * .05, 2.6, 6), j = strain * .05 * Math.sin(t * 60 + i * 2) + scared * .035 * Math.sin(t * 80 + i * 3); m.position.set(m.userData.x + j + (hit ? (i - 2) * .07 : 0), m.size.y / 2, .12 * strain * Math.sin(t * 9 + i)); m.scale.set(1, Math.max(.02, p), 1); m.rotation.x = -.28 * eio(scared) * (1 - +hit); m.rotation.z = strain * .07 * Math.sin(t * 22 + i * 1.7); });
    start.scale.set(start.userData.k * (hit ? 1.12 : 1), start.userData.k * sq, start.userData.k * (hit ? 1.5 : 1));
    const drop = seg(t, 2.02, T); mono.position.y = hit ? sh0 * .1 + .22 * Math.abs(Math.sin(u * 13)) * Math.exp(-9 * u) : lerp(11, sh0 * .1, ei(drop, 2.4)); mono.rotation.z = hit ? .02 * Math.sin(u * 26) * Math.exp(-7 * u) : .05 * (1 - drop);
    deb.set(u); deb2.set(u); wave.visible = u > 0 && u < .6; wave.scale.setScalar(1 + 11 * eo(u / .6)); ringM.opacity = .8 * (1 - cl(u / .6));
    key.intensity = .62 * lerp(160, hit ? 120 : 55, seg(t, 1.6, 2.5)); red.intensity = .3 * (hit ? 70 * Math.exp(-1.2 * u) + 18 : 0);
    const [dx, dy] = shake(t, T, .42, .6), k = eio(seg(t, 0, 2.2)), up = eio(seg(t, 1.55, 2.3)) * (1 - eo(seg(t, T, T + .25)));
    s.look(lerp(-1.6, .7, k) + dx, lerp(.55, .75, k) + .35 * seg(t, T, 3.3) + dy, lerp(5.9, 6.7, k) + 1.7 * eo(seg(t, T, T + .5)), dx, lerp(.42, .75, k) + .25 * up + (hit ? .45 : 0), 0, lerp(.09, -.03, k) + dx * .05);
    return { whip: [0, t > 3.22 ? .5 * ei(seg(t, 3.22, 3.34)) : 0], flash: hit ? .55 * Math.exp(-16 * u) : 0, ca: hit ? .0015 + .012 * Math.exp(-7 * u) : .0015, zoom: hit ? .12 * Math.exp(-9 * u) : 0 };
  }; S.push(s);
}

// ---------- order tickets ----------

const items = [['2 WIENER SCHNITZEL', '7.80'], ['1 GOULASH', '3.20'], ['3 PILSNER', '2.40'], ['1 APFELSTRUDEL', '1.90'], ['4 COFFEE', '2.80'], ['2 RIESLING', '4.10'], ['1 POTATO SOUP', '1.60']];
const ticketTex = (n, stamp) => canvasTex(512, 820, (g, w, h) => {
  g.fillStyle = '#f3ead6'; g.fillRect(0, 0, w, h); const r = rng(n * 7 + 1); g.fillStyle = 'rgba(120,90,40,.05)'; for (let i = 0; i < 60; i++) g.fillRect(r() * w, r() * h, r() * 90, 2);
  g.fillStyle = '#17130c'; g.textAlign = 'center'; g.font = '34px Mono'; g.fillText('CAFÉ BERLIN · 1927', w / 2, 74); g.font = '92px Black'; g.fillText('TABLE ' + String(n).padStart(2, '0'), w / 2, 180); g.fillRect(40, 214, w - 80, 5);
  g.font = '27px Mono'; let y = 282, tot = 0; for (let i = 0; i < 5; i++) { const it = items[(n * 3 + i * 2) % items.length]; g.textAlign = 'left'; g.fillText(it[0], 40, y); g.textAlign = 'right'; g.fillText(it[1], w - 40, y); tot += +it[1]; y += 52; }
  g.fillRect(40, y - 14, w - 80, 4); g.textAlign = 'left'; g.font = '52px Black'; g.fillText('TOTAL', 40, y + 52); g.textAlign = 'right'; g.fillText(tot.toFixed(2), w - 40, y + 52);
  if (stamp) { g.save(); g.translate(w / 2, h - 138); g.rotate(-.13); g.strokeStyle = g.fillStyle = stamp[1]; g.lineWidth = 11; g.strokeRect(-190, -62, 380, 124); g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '88px Black'; g.fillText(stamp[0], 0, 6); g.restore(); }
  g.fillStyle = '#04070d'; for (let i = 0; i < 17; i++) { g.beginPath(); g.moveTo(i * 32, h); g.lineTo(i * 32 + 16, h - 16); g.lineTo(i * 32 + 32, h); g.fill(); }
});
const TT = Array.from({ length: 6 }, (_, i) => ticketTex([7, 12, 3, 9, 21, 5][i], ['UNPAID', '#d3122f'])), clean = ticketTex(12, null);
const paper = map => new THREE.MeshStandardMaterial({ map, color: 0xd6d0c4, roughness: .9, side: THREE.DoubleSide, envMapIntensity: .5 });
const curl = (w, h, bend) => { const g = new THREE.PlaneGeometry(w, h, 1, 14), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const v = (h / 2 - p.getY(i)) / h; p.setZ(i, bend * v * v); } g.computeVertexNormals(); return g; };

// ---------- 2 · the world is upside down, then the cloche opens ----------

{
  const s = shot(3.34, 6.54, { bg: 0x4a0a1c, fog: [0x4a0a1c, 9, 26], envK: 1 }), sc = s.scene;
  const cloth = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.5, .18, 96), std(0xc21f3a, { roughness: .8 })); cloth.position.y = -.09; cloth.receiveShadow = true; sc.add(cloth); floor(sc, 0x4a0a1c, .6, -2.5);
  const chrome = new THREE.MeshStandardMaterial({ color: 0xe8edf5, metalness: 1, roughness: .13, side: THREE.DoubleSide }), gold = new THREE.MeshStandardMaterial({ color: 0xffc870, metalness: 1, roughness: .2 });
  const plate = new THREE.Mesh(new THREE.LatheGeometry([[0, .04], [1.25, .04], [1.5, .12], [1.86, .17], [1.9, .14], [1.5, .05], [1.2, 0], [0, 0]].map(p => new THREE.Vector2(...p)), 96), chrome); plate.castShadow = plate.receiveShadow = true; sc.add(plate);
  const cl0 = new THREE.Group(), prof = []; for (let i = 0; i <= 30; i++) { const a = i / 30 * Math.PI / 2; prof.push(new THREE.Vector2(Math.cos(a) * 1.42, Math.pow(Math.sin(a), .92) * 1.32)); }
  const dome = new THREE.Mesh(new THREE.LatheGeometry(prof, 96), chrome); dome.castShadow = true; const rim = new THREE.Mesh(new THREE.TorusGeometry(1.44, .055, 16, 96), gold); rim.rotation.x = Math.PI / 2; const knob = new THREE.Mesh(new THREE.SphereGeometry(.17, 32, 24), gold); knob.position.y = 1.52; const neck = new THREE.Mesh(new THREE.CylinderGeometry(.07, .13, .16, 24), gold); neck.position.y = 1.35; cl0.add(dome, rim, knob, neck); cl0.position.y = .17; sc.add(cl0);
  const k1 = spot(sc, 0xffe2c0, 190, 3, 7, 5, 0, .5, 0, .5); pt(sc, C.cyan, 45, -4, 2, -2); const inn = pt(sc, 0xffb050, 0, 0, .7, 0); const gl = new THREE.Sprite(softSprite(0xffb060, 1.4)); gl.position.y = .7; sc.add(gl);
  const fly = TT.concat(TT, TT).map((tx, i) => { const m = new THREE.Mesh(curl(.75, 1.2, .25), paper(tx)); m.castShadow = true; sc.add(m); const r = rng(i + 40); return { m, a: i * 2.4 + r(), v: .8 + r() * 1.9, up: 2.6 + r() * 3, z: 2 + r() * 5, sp: (r() - .5) * 9, d: i * .022 }; });
  const du = dust(260, [10, 8, 10], 0xffc080, .045, 5); du.position.y = 2; sc.add(du);
  s.update = t => {
    const flip = eio(seg(t, 4.42, 4.98)), open = back(seg(t, 5.5, 5.95), 1.2), u = t - 5.56; cl0.position.set(open * 1.5, .17 + open * 2.4, -open * .5); cl0.rotation.z = -.75 * open + .012 * Math.sin(t * 50) * seg(t, 5.1, 5.5) * (1 - seg(t, 5.5, 5.6));
    inn.intensity = .3 * (130 * eo(seg(t, 5.5, 5.8))); gl.scale.setScalar(.01 + 5.2 * eo(seg(t, 5.5, 5.8))); gl.material.opacity = .65 * seg(t, 5.5, 5.7);
    for (const f of fly) { const w = u - f.d; if (!hide(f.m, w > 0)) continue; const e = eo(w / 1.1, 2); f.m.position.set(Math.cos(f.a) * f.v * e, .4 + f.up * e - .9 * w * w, Math.sin(f.a) * f.v * .5 * e + f.z * w * w * 1.5); f.m.rotation.set(f.sp * w * .5, f.sp * w, f.sp * w * .3); f.m.scale.setScalar(cl(w * 7, 0, 1)); }
    const [dx, dy] = shake(t, 5.55, .12, .4), a = lerp(-.7, .15, eo(seg(t, 3.34, 6.5), 2)), R = lerp(8.6, 6.9, eio(seg(t, 3.34, 5.4))) + .3 * open;
    s.look(Math.sin(a) * R + dx, lerp(1.6, 2.2, flip) + dy, Math.cos(a) * R, 0, lerp(.9, 1.35, flip), 0, Math.PI * (1 - flip) + .05 * Math.sin(t * 2));
    const sp = Math.sin(Math.PI * seg(t, 4.42, 4.98)); return { whip: [.05 * sp + .0, t < 3.46 ? .45 * (1 - eo(seg(t, 3.34, 3.46))) : 0], zoom: .22 * sp + (t > 6.36 ? .6 * ei(seg(t, 6.36, 6.54)) : 0), flash: t > 5.52 ? .35 * Math.exp(-11 * (t - 5.52)) : 0, fcol: 0xffd9a0, ca: .0015 + .008 * sp };
  }; S.push(s);
}

// ---------- 3 · corridor of unpaid orders ----------

{
  const s = shot(6.54, 9.12, { bg: 0x0d3b3a, fog: [0x0d3b3a, 5, 24], fov: 64 }), sc = s.scene, r = rng(21), T = [];
  const rail = std(0xaab4c4, { metalness: 1, roughness: .25 });
  for (const [x, y] of [[-1.25, 1.9], [1.25, 1.9], [-2.1, .1], [2.1, .1], [0, 3.1]]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, 44, 10), rail); c.rotation.x = Math.PI / 2; c.position.set(x, y, -16); sc.add(c); for (let i = 0; i < 26; i++) { const g = new THREE.Mesh(curl(1, 1.6, .18), paper(TT[Math.floor(r() * 6)])); g.geometry.translate(0, -.8, 0); g.position.set(x, y, 2 - i * 1.45 - r() * .4); if (g.position.z < -15.2 && g.position.z > -20.7) continue; g.rotation.y = x < 0 ? .75 : x > 0 ? -.75 : (r() - .5) * .3; g.castShadow = true; sc.add(g); T.push({ g, p: r() * 6, z: g.position.z }); } }
  const hero = new THREE.Mesh(curl(2.25, 3.6, .2), paper(clean)); hero.castShadow = true; sc.add(hero); const hm = hero.material;
  const stamp = fitW(text3('UNPAID', { size: 1, depth: .16, mat: std(C.red, { emissive: C.red, emissiveIntensity: .75 }), side: std(0x8b0f22) }), 2.35); sc.add(stamp);
  const lamp = spot(sc, 0xfff0d8, 34, 0, 3.6, 3, 0, 0, -5, .9), chase = pt(sc, C.orange, 22, 0, 1, -6), back1 = pt(sc, C.cyan, 30, 0, 3, -26);
  const dd = dust(300, [5, 5, 40], 0xffd0a0, .035, 9); dd.position.z = -14; sc.add(dd);
  s.update = t => {
    const go = eio(seg(t, 6.45, 7.86)), z = lerp(3, -15, go), arr = back(seg(t, 7.55, 7.86), 1.3), sl = seg(t, 7.84, 7.97), hit = t >= 7.97, u = t - 7.97, [dx, dy] = shake(t, 7.97, .16, .4);
    for (const q of T) { const near = Math.exp(-Math.pow((q.z - z + 1) * .5, 2)); q.g.rotation.x = .1 * Math.sin(t * 3 + q.p) + .75 * near * go * (1 - go) * 4 * .5; }
    const hz = -20.1; hero.visible = t > 7.5; hero.position.set(0, lerp(5, .75, arr), hz); hero.rotation.set(hit ? -.16 * Math.exp(-6 * u) * Math.cos(u * 18) : 0, .28 * (1 - arr) + .1 * Math.sin((t - 7.8) * 1.6), .06 * Math.sin(t * 2.2)); 
    stamp.visible = t > 7.84; stamp.position.set(0, .05, hz + lerp(3.4, .3, ei(sl, 2))); stamp.rotation.set(0, .1 * Math.sin((t - 7.8) * 1.6), .16); stamp.scale.setScalar(stamp.userData.k * lerp(1.9, 1, ei(sl)));
    lamp.position.z = z + 2.5; lamp.target.position.set(0, .3, z - 5); chase.position.z = z - 5; chase.intensity = 6.6 * (1 - seg(t, 7.2, 7.5)); dd.rotation.z = t * .05;
    s.look(.35 * Math.sin(go * 9) * (1 - go) + dx, lerp(.6, .55, go) + dy, z + .25 * (hit ? -eo(u / 1.1) * 2.2 : 0), 0, lerp(.7, .5, go), z - 6, lerp(-.35, 0, go) + .22 * Math.sin(go * 6) * (1 - go));
    return { zoom: .32 * Math.sin(Math.PI * go) * +(t < 7.86) + (hit ? .1 * Math.exp(-9 * u) : 0) + (t < 6.66 ? .5 * (1 - seg(t, 6.54, 6.66)) : 0), ca: .002 + (hit ? .01 * Math.exp(-8 * u) : 0), flash: hit ? .22 * Math.exp(-14 * u) : 0, fcol: C.red };
  }; S.push(s);
}

// ---------- 4 · PAID, and the memory disintegrates ----------

{
  const s = shot(9.12, 10.9, { bg: 0x0fa3bf, fog: [0x0fa3bf, 10, 30] }), sc = s.scene, tw = 2.9, th = 4.65, nx = 26, ny = 42, r = rng(5), Q = [];
  const pos = new Float32Array(nx * ny * 18), uv = new Float32Array(nx * ny * 12), g = new THREE.BufferGeometry(); let o = 0; const cx = [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]];
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { cx.forEach(([a, b], k) => { uv[o * 12 + k * 2] = (i + a) / nx; uv[o * 12 + k * 2 + 1] = (j + b) / ny; }); const x = (i + .5) / nx - .5, y = (j + .5) / ny - .5; Q.push({ x: x * tw, y: y * th, d: Math.hypot(x * 1.1, y * 1.3 + .22) * .42 + r() * .1, v: V((r() - .3) * 5 + x * 5, 1 + r() * 5, (r() - .35) * 8), w: V(r() * 12 - 6, r() * 12 - 6, r() * 12 - 6) }); o++; }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(nx * ny * 18).map((_, i) => i % 3 === 2 ? 1 : 0), 3));
  const m0 = paper(TT[1]), tk = new THREE.Mesh(g, m0); tk.frustumCulled = false; sc.add(tk); const m1 = new THREE.MeshStandardMaterial({ map: ticketTex(12, ['PAID', '#0a9db8']), color: 0xd6d0c4, roughness: .9, side: THREE.DoubleSide, envMapIntensity: .5, emissive: 0x35d6ff, emissiveIntensity: 0 });
  const st0 = new THREE.Group(), blk = new THREE.Mesh(new RoundedBoxGeometry(2.6, 1.05, .5, 4, .08), std(0x10202c, { roughness: .3, metalness: .5 })), hdl = new THREE.Mesh(new THREE.CylinderGeometry(.28, .4, 1.3, 40), std(C.cyan, { roughness: .2 })), kn = new THREE.Mesh(new THREE.SphereGeometry(.46, 40, 30), std(C.cyan, { roughness: .2 })); hdl.rotation.x = Math.PI / 2; hdl.position.z = .85; kn.position.z = 1.6; for (const q of [blk, hdl, kn]) q.castShadow = true; st0.add(blk, hdl, kn); sc.add(st0);
  const lt = spot(sc, 0xffffff, 110, -3, 4, 8, 0, 0, 0, .45); pt(sc, C.cyan, 50, 4, -1, 3); const fl = pt(sc, C.cyan, 0, 0, -1, 2); const A = V(), E = new THREE.Euler(), M = new THREE.Matrix4(); const du = dust(200, [8, 9, 8], 0x90e8ff, .04, 3); sc.add(du); const hw = tw / nx / 2, hh = th / ny / 2;
  s.update = t => {
    const hit = t >= 9.5, u = t - 9.5, go = t - 10.04, dn = t < 9.5 ? ei(seg(t, 9.24, 9.5), 2.2) : 1 - eo(seg(t, 9.62, 9.9), 2); tk.material = hit ? m1 : m0; m1.emissiveIntensity = Math.max(0, .5 * Math.exp(-7 * u)) + .0; st0.visible = t < 9.92; const aw = t > 9.5 ? 1 - dn : 0; st0.position.set(lerp(1.5, 0, dn) + aw * 6, lerp(.4, -1.45, dn) + aw * 3, lerp(5.4, .28, dn) - aw * 1.5); st0.rotation.set(-.35 * (1 - dn), .3 * (1 - dn), .13);
    Q.forEach((q, i) => { const w = Math.max(0, go - q.d), k = w * 1.05, sc1 = 1 - ei(cl(w / .75), 2); E.set(q.w.x * w, q.w.y * w, q.w.z * w); M.makeRotationFromEuler(E); const X = q.x + q.v.x * k * k * 1.6, Y = q.y + q.v.y * k * k * 1.6, Z = q.v.z * k * k * 1.6; for (let c = 0; c < 6; c++) { A.set((cx[c][0] * 2 - 1) * hw * sc1, (cx[c][1] * 2 - 1) * hh * sc1, 0).applyMatrix4(M); const b = i * 18 + c * 3; pos[b] = X + A.x; pos[b + 1] = Y + A.y; pos[b + 2] = Z + A.z; } }); g.attributes.position.needsUpdate = true;
    tk.rotation.x = hit ? -.07 * Math.exp(-7 * u) * Math.cos(20 * u) : 0; fl.intensity = .3 * (hit ? 90 * Math.exp(-6 * u) : 0); lt.intensity = .62 * lerp(110, 60, seg(t, 10.1, 10.8));
    const [dx, dy] = shake(t, 9.5, .26, .45); s.look(lerp(-1.4, .6, eio(seg(t, 9.12, 10.9))) + dx, .3 + dy, lerp(8.6, 7.3, eo(seg(t, 9.1, 10.9))), dx, -.1, 0, .06 - .08 * seg(t, 9.1, 10.8));
    return { ca: .0015 + (hit ? .011 * Math.exp(-8 * u) : 0), flash: hit ? .3 * Math.exp(-14 * u) : 0, fcol: C.cyan, whip: [t < 9.24 ? .35 * (1 - seg(t, 9.12, 9.24)) : 0, t > 10.78 ? -.5 * ei(seg(t, 10.78, 10.9)) : 0] };
  }; S.push(s);
}

// ---------- 5 · twice as often ----------

{
  const s = shot(10.9, 15.34, { bg: 0x3a1fa8, fog: [0x3a1fa8, 11, 34] }), sc = s.scene; floor(sc, 0x3a1fa8, .5).material.metalness = 0; sc.add(new THREE.HemisphereLight(0xb8a8ff, 0x3a1fa8, .9));
  const bg = new RoundedBoxGeometry(1.25, .24, 1.25, 3, .05), N1 = 10, N2 = 19, mk = (n, mat) => { const m = new THREE.InstancedMesh(bg, mat, n); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; sc.add(m); return m; };
  const A = mk(N1, std(0x8793a8, { roughness: .4 })), B = mk(N2, std(C.yellow, { roughness: .3, emissive: 0xff8a1c, emissiveIntensity: .35 })), O = new THREE.Object3D(), step = .27;
  const la = fitW(text3('FINISHED', { size: 1, depth: .2, mat: std(0xc4cddd) }), 1.35), lb = fitW(text3('UNFINISHED', { size: 1, depth: .2, mat: std(C.yellow, { emissive: C.orange, emissiveIntensity: .5 }) }), 1.65); la.position.set(-.95, .13, 1.15); lb.position.set(.95, .13, 1.15); la.rotation.x = lb.rotation.x = -.35; sc.add(la, lb);
  const x2 = fitW(text3('×1.9', { size: 1, depth: .35, mat: std(C.white, { emissive: 0xffffff, emissiveIntensity: .25 }), side: std(C.orange, { emissive: C.orange, emissiveIntensity: .5 }) }), 2.3); sc.add(x2);
  spot(sc, 0xfff4e4, 330, -4, 11, 7, 0, 2, 0, .45); pt(sc, C.cyan, 60, -4, 2, -3); const hot = pt(sc, C.orange, 0, 1.2, 5, 2.5); const br = burst(110, { size: .09, speed: 6, mat: glow(C.yellow, 1.6), origin: [.95, 5.3, 0], area: [1, .1, 1], seed: 8, grav: 7 }); sc.add(br); const du = dust(260, [10, 10, 10], 0xffe0a0, .04, 6); du.position.y = 4; sc.add(du);
  const put = (m, n, x, t0, dt, t) => { let c = 0; for (let i = 0; i < n; i++) { const u = t - (t0 + i * dt), k = cl(u / .2); O.position.set(x + (1 - eo(k)) * (i % 2 ? .7 : -.7), .12 + i * step + 5 * (1 - eo(k, 2.2)) + (k >= 1 ? .05 * Math.exp(-14 * (u - .2)) : 0), 0); O.rotation.set(0, (1 - eo(k)) * 2 + Math.sin(i * 2.3) * .07, (1 - k) * .4); O.scale.setScalar(u < 0 ? 0 : 1); O.updateMatrix(); m.setMatrixAt(i, O.matrix); if (u > .1) c = i + 1; } m.instanceMatrix.needsUpdate = true; return c; };
  s.update = t => {
    put(A, N1, -.95, 11.0, .06, t); const c = put(B, N2, .95, 11.7, .105, t), top = .3 + c * step, p = back(seg(t, 13.92, 14.2), 2.4); la.scale.setScalar(la.userData.k * back(seg(t, 11.1, 11.35))); lb.scale.setScalar(lb.userData.k * back(seg(t, 11.84, 12.1)));
    x2.scale.setScalar(Math.max(.0001, x2.userData.k * p)); x2.position.set(-.75, 4.25 + .06 * Math.sin(t * 3), .75); x2.rotation.set(0, .3 * Math.sin((t - 13.9) * 1.7) + (1 - p) * 2, .03); hot.intensity = .3 * (60 * seg(t, 13.8, 14)); br.set(t - 13.92); const [dx, dy] = shake(t, 13.94, .13, .35);
    const f = eio(seg(t, 11.7, 13.8)), a = lerp(-.75, .35, eio(seg(t, 10.9, 15.3))), R = lerp(6.3, 10.6, f) - .7 * seg(t, 14.2, 15.3), ty = lerp(.35, 1.75, f); s.look(Math.sin(a) * R + dx, lerp(1, 3.3, f) + dy, Math.cos(a) * R, 0, ty, 0, lerp(.1, 0, f));
    return { whip: [0, t < 11.02 ? -.45 * (1 - seg(t, 10.9, 11.02)) : 0], zoom: t > 15.2 ? .5 * ei(seg(t, 15.2, 15.34)) : 0, ca: .0015 + (t > 13.92 ? .007 * Math.exp(-7 * (t - 13.92)) : 0) };
  }; S.push(s);
}

// ---------- 6 · the brain and the open loop ----------

const ringMat = glow(C.cyan, 2.4), sparkMat = new THREE.LineBasicMaterial({ color: new THREE.Color(0xffffff).multiplyScalar(3), transparent: true, blending: THREE.AdditiveBlending });
{
  const s = shot(15.34, 17.56, { bg: 0x2a0b3f, fog: [0x2a0b3f, 9, 28] }), sc = s.scene, brain = new THREE.Group();
  const fold = (x, y, z) => { const a = Math.sin(x * 5.2 + 1.9 * Math.sin(y * 3.1 + z * 2.2)) + Math.sin(y * 6.1 + 2.1 * Math.sin(z * 3.4 + x * 2.6)) + Math.sin(z * 5.6 + 1.8 * Math.sin(x * 3.7 - y * 2.4)); return Math.pow(cl(Math.abs(a) / 1.25), .5); };
  const bm = std(0xff8f9c, { roughness: .32, vertexColors: true });
  const lobe = (sx, sy, sz, dep, fq = 1) => { const g = new THREE.SphereGeometry(1, 170, 120), p = g.attributes.position, co = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), f = fold(x * fq + sx, y * fq, z * fq), r = 1 - dep + dep * f; p.setXYZ(i, x * sx * r, (y < -.35 ? lerp(y, -.35, .55) : y) * sy * r, z * sz * r); const q = lerp(.22, 1, f); co[i * 3] = q; co[i * 3 + 1] = q * lerp(.35, 1, f); co[i * 3 + 2] = q * lerp(.5, 1, f); } g.setAttribute('color', new THREE.BufferAttribute(co, 3)); g.computeVertexNormals(); const m = new THREE.Mesh(g, bm); m.castShadow = m.receiveShadow = true; return m; };
  const L = lobe(.62, .92, 1.18, .13), R = lobe(.62, .92, 1.18, .13); L.position.x = -.5; R.position.x = .5; R.scale.x = -1; R.material = bm.clone(); R.material.side = L.material.side = THREE.DoubleSide; const cb = lobe(.72, .4, .5, .1, 2); cb.position.set(0, -.62, -.75); const stem = new THREE.Mesh(new THREE.CylinderGeometry(.17, .12, .8, 24), std(0xe8808c)); stem.position.set(0, -.9, -.4); stem.rotation.x = .25; brain.add(L, R, cb, stem); sc.add(brain);
  const ring = new THREE.Group(); ring.add(new THREE.Mesh(arcGeo(1.95, .06, .24, TAU - .24), ringMat)); const ends = [.24, -.24].map(a => { const e = new THREE.Mesh(new THREE.SphereGeometry(.13, 24, 18), glow(C.red, 2.6)); e.position.set(Math.cos(a) * 1.95, Math.sin(a) * 1.95, 0); ring.add(e); return e; }); sc.add(ring);
  const bolts = [0, 1, 2].map(() => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(36), 3)); const l = new THREE.Line(g, sparkMat); l.frustumCulled = false; ring.add(l); return l; }); const sg = new THREE.Sprite(softSprite(C.red, 1.5)); sg.position.set(1.95, 0, 0); ring.add(sg);
  spot(sc, 0xffe6ea, 150, -2, 5, 6, 0, 0, 0, .5); pt(sc, C.cyan, 70, 3.4, 1, -2.4); pt(sc, 0x8a4dff, 60, -3.6, -1, -1.5); const rd = pt(sc, C.red, 0, 0, -1, 3.2); const du = dust(260, [9, 9, 9], 0xd0a0ff, .04, 12); sc.add(du);
  s.update = t => {
    const an = seg(t, 16.05, 16.25), beat = 1 + .035 * Math.sin(t * 11) + an * .05 * Math.sin(t * 34); brain.scale.setScalar(beat); brain.rotation.set(.18 + an * .04 * Math.sin(t * 61), lerp(-1.1, .55, eio(seg(t, 15.34, 17.5))), an * .05 * Math.sin(t * 53)); rd.intensity = .3 * (an * (45 + 35 * Math.sin(t * 24)));
    ring.rotation.set(.35 * Math.sin(t * 1.7), .3 * Math.sin(t * 1.3 + 1), -1.2 + 2.2 * eio(seg(t, 15.34, 16.5)) + .05 * an * Math.sin(t * 40)); const f = Math.floor(t * 30); bolts.forEach((b, i) => { const r = rng(f * 7 + i * 131), p = b.geometry.attributes.position; b.visible = t > 16.3 && r() > .25; for (let k = 0; k < 12; k++) { const a = lerp(-.24, .24, k / 11), e = k % 11 ? 1 : 0; p.setXYZ(k, Math.cos(a) * 1.95 + e * (r() - .5) * .34, Math.sin(a) * 1.95 + e * (r() - .5) * .1, e * (r() - .5) * .3); } p.needsUpdate = true; }); sg.scale.setScalar(t > 16.3 ? 1.3 + .7 * Math.sin(t * 47) : .7);
    const z = lerp(9.6, 8.1, eo(seg(t, 15.34, 16.2))) - 1.1 * eio(seg(t, 16.3, 17.5)); s.look(.4 * Math.sin(t), .25, z, 0, .0, 0, .05 * Math.sin(t * 1.5));
    return { zoom: (t < 15.46 ? .5 * (1 - seg(t, 15.34, 15.46)) : 0) + an * .025 * (1 + Math.sin(t * 50)) + (t > 17.42 ? -.5 * ei(seg(t, 17.42, 17.56)) : 0), ca: .0015 + an * .004 };
  }; S.push(s);
}

// ---------- 7 · start BADLY, two minutes ----------

{
  const s = shot(17.56, 20.12, { bg: 0xff6a2b, fog: [0xff6a2b, 11, 30], envK: .9 }), sc = s.scene; const fl = floor(sc, 0xff6a2b, .75); fl.material.metalness = 0;
  const ink = std(0x0a0d16, { roughness: .35 }), bad = letters3('BADLY', { size: 1, depth: .45, mat: std(0xfff6ea, { roughness: .4 }), side: ink }); fitW(bad, 3.7); sc.add(bad); const tilt = [-.35, .28, -.18, .5, -.42], hop = [.0, .1, .03, .16, .07];
  const digs = ['2:00', '1:59', '1:58'].map(x => { const d = fitW(text3(x, { size: 1, depth: .4, mat: std(0xfff6ea, { roughness: .35 }), side: ink }), 2.35); sc.add(d); return d; });
  const dial = new THREE.Group(), bk = new THREE.Mesh(new THREE.CylinderGeometry(1.95, 1.95, .35, 96), std(0x10131f, { roughness: .3, metalness: .3 })); bk.rotation.x = Math.PI / 2; bk.position.z = -.35; bk.castShadow = true; dial.add(bk); for (let i = 0; i < 60; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(i % 5 ? .025 : .055, i % 5 ? .1 : .2, .05), glow(0xfff0dd, i % 5 ? .5 : 1)); const a = i / 60 * TAU; b.position.set(Math.sin(a) * 1.72, Math.cos(a) * 1.72, -.15); b.rotation.z = -a; dial.add(b); } const crown = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .4, 32), ink); crown.position.set(0, 2.15, -.35); dial.add(crown); sc.add(dial);
  const arc = new THREE.Mesh(new THREE.TorusGeometry(1.95, .09, 16, 120), glow(C.cyan, 1.9)); arc.position.z = -.2; dial.add(arc); const AR = arc.geometry.index.count;
  spot(sc, 0xffffff, 260, -4, 9, 7, 0, 1, 0, .5); pt(sc, 0xffffff, 40, 4, 3, 5); const db = burst(80, { size: .1, speed: 6, mat: ink, origin: [0, .3, 0], area: [3, .2, .5], floor: 0, seed: 17 }); sc.add(db);
  s.update = t => {
    const out1 = ei(seg(t, 18.88, 19.2), 1.5); bad.letters.forEach((m, i) => { const t0 = 17.56 + i * .085, u = t - t0, k = cl(u / .24), b = k >= 1 ? Math.abs(Math.sin((u - .24) * 9)) * .55 * Math.exp(-4.5 * (u - .24)) : 0; m.visible = u > 0 && out1 < 1; m.position.set(m.userData.x + out1 * (i - 2) * 3, m.size.y * .55 + hop[i] + 5 * (1 - ei(k, 2)) + b + out1 * 3, out1 * 9); m.rotation.set(out1 * 3, (1 - k) * 3, tilt[i] * eo(k) + .14 * Math.sin(u * 13) * Math.exp(-3 * u) + out1 * 3); });
    const p = back(seg(t, 18.94, 19.25), 1.6), idx = t < 19.45 ? 0 : t < 19.8 ? 1 : 2; dial.scale.setScalar(Math.max(.0001, p)); dial.position.set(0, 2.05, 0); dial.rotation.set(0, (1 - p) * 2.4 + .16 * Math.sin((t - 19) * 2.4), 0); digs.forEach((d, i) => { d.visible = i === idx && t > 18.94; const tk = i ? seg(t, [0, 19.45, 19.8][i], [1, 19.45, 19.8][i] + .12) : 1; d.scale.setScalar(Math.max(.0001, d.userData.k * p * lerp(1.14, 1, eo(tk)))); d.position.set(0, 2.05, .1); d.rotation.y = dial.rotation.y; }); arc.geometry.setDrawRange(0, Math.floor(AR * eo(seg(t, 19.02, 19.95), 1.6) / 6) * 6); arc.rotation.z = Math.PI / 2; db.set(t - 18.94);
    const [dx, dy] = shake(t, 18.98, .2, .4), a = lerp(.45, -.12, eio(seg(t, 17.56, 19.1))); s.look(Math.sin(a) * 9 + dx, lerp(1.1, 1.9, seg(t, 18.8, 19.2)) + dy, Math.cos(a) * lerp(9.6, 8.6, seg(t, 17.56, 20.1)), 0, lerp(1.35, 1.75, eio(seg(t, 18.8, 19.2))), 0, lerp(-.12, .02, eio(seg(t, 17.56, 19))));
    return { zoom: (t < 17.7 ? -.5 * (1 - seg(t, 17.56, 17.7)) : 0) + (t > 19 && t < 19.4 ? .12 * Math.exp(-9 * (t - 19)) : 0), whip: [t > 19.98 ? .6 * ei(seg(t, 19.98, 20.12)) : 0, 0], vig: .3, bloom: .15 };
  }; S.push(s);
}

// ---------- 8 · the app ----------

{
  const s = shot(20.12, 26.88, { bg: 0x0d3f73, fog: [0x0d3f73, 11, 34], envK: 1.1 }), sc = s.scene, phone = new THREE.Group(), pw = 2.2, ph = 4.7;
  const rr = (w, h, r) => { const p = new THREE.Shape(), x = -w / 2, y = -h / 2; p.moveTo(x + r, y); p.lineTo(x + w - r, y); p.quadraticCurveTo(x + w, y, x + w, y + r); p.lineTo(x + w, y + h - r); p.quadraticCurveTo(x + w, y + h, x + w - r, y + h); p.lineTo(x + r, y + h); p.quadraticCurveTo(x, y + h, x, y + h - r); p.lineTo(x, y + r); p.quadraticCurveTo(x, y, x + r, y); return p; };
  const bodyG = new THREE.ExtrudeGeometry(rr(pw, ph, .32), { depth: .16, bevelEnabled: true, bevelSize: .035, bevelThickness: .035, bevelSegments: 5, curveSegments: 20 }); bodyG.translate(0, 0, -.2); const bd = new THREE.Mesh(bodyG, new THREE.MeshStandardMaterial({ color: 0x5b6472, metalness: 1, roughness: .22 })); bd.castShadow = true; phone.add(bd);
  const sw = pw - .1, sh = ph - .1, sg = new THREE.ShapeGeometry(rr(sw, sh, .28), 20), up = sg.attributes.position, uv = sg.attributes.uv, vis = (780 / (sw / sh)) / 1978; const setScroll = k => { for (let i = 0; i < up.count; i++) { uv.setXY(i, up.getX(i) / sw + .5, 1 - k - vis * (.5 - up.getY(i) / sh)); } uv.needsUpdate = true; }; const scr = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ map: strip, toneMapped: false })); scr.position.z = .002; phone.add(scr); const gls = new THREE.Mesh(sg.clone(), new THREE.MeshStandardMaterial({ color: 0x000000, metalness: .9, roughness: .06, transparent: true, opacity: .13 })); gls.position.z = .008; phone.add(gls); const isl = new THREE.Mesh(new THREE.ShapeGeometry(rr(.5, .12, .06), 12), new THREE.MeshBasicMaterial({ color: 0 })); isl.position.set(0, ph / 2 - .16, .01); phone.add(isl); sc.add(phone);
  const goals = ['GET FIT', 'READ MORE', 'SAVE MONEY', 'FOCUS', 'WAKE UP EARLY', 'BUILD IT'].map((g, i) => { const m = fitW(text3(g, { size: 1, depth: .3, mat: std(i % 2 ? C.white : 0x9fb4d4, { roughness: .4 }) }), [1.7, 1.9, 2, 1.5, 2.2, 1.6][i]); sc.add(m); return { m, p: [[-1.1, 2.7, .6], [1, 1.9, 1.4], [-1, .6, 1.9], [1.1, -.2, 1.2], [-.6, -1.4, 1.6], [.9, 3.3, .2]][i], r: (i * 1.7) % 1 - .5 }; });
  const MS = [['2 min of writing', 'Mind   Easy', '+10 XP'], ['10 push-ups', 'Body   Easy', '+10 XP'], ['25 min of focus', 'Business   Medium', '+20 XP']], cardTex = (m, on) => canvasTex(1000, 230, (g, w, h) => { g.fillStyle = '#0b1626'; g.fillRect(0, 0, w, h); g.strokeStyle = '#27405e'; g.lineWidth = 5; g.strokeRect(2, 2, w - 4, h - 4); g.fillStyle = on ? '#ff6a2b' : '#35d6ff'; g.fillRect(0, 0, 14, h); g.beginPath(); const x = 48, y = 55, q = 120; g.moveTo(x, y); g.lineTo(x + q - 26, y); g.lineTo(x + q, y + 26); g.lineTo(x + q, y + q); g.lineTo(x + 26, y + q); g.lineTo(x, y + q - 26); g.closePath(); if (on) { g.fillStyle = '#ff6a2b'; g.fill(); g.strokeStyle = '#0b1626'; g.lineWidth = 15; g.beginPath(); g.moveTo(x + 32, y + 62); g.lineTo(x + 53, y + 83); g.lineTo(x + 91, y + 41); g.stroke(); } else { g.strokeStyle = '#40597a'; g.lineWidth = 6; g.stroke(); } g.fillStyle = on ? '#93a3ba' : '#fff'; g.font = '58px XBold'; g.fillText(m[0], 205, 108); g.fillStyle = '#7f93ae'; g.font = '38px Semi'; g.fillText(m[1], 205, 168); g.fillStyle = '#ff6a2b'; g.font = '50px Mono'; g.textAlign = 'right'; g.fillText(m[2], w - 36, 134); });
  const cards = MS.map((m, i) => { const g = new THREE.Group(), a = cardTex(m, 0), b = cardTex(m, 1), f = new THREE.Mesh(new THREE.PlaneGeometry(3.05, .7), new THREE.MeshBasicMaterial({ map: a, toneMapped: false })); f.position.z = .066; const bx = new THREE.Mesh(new THREE.BoxGeometry(3.07, .72, .13), std(0x16314d, { metalness: .6, roughness: .3, emissive: C.cyan, emissiveIntensity: .12 })); bx.castShadow = true; g.add(bx, f); sc.add(g); const xp = fitW(text3(m[2], { size: 1, depth: .3, mat: std(C.orange, { emissive: C.orange, emissiveIntensity: .7 }) }), 1.25); sc.add(xp); return { g, f, a, b, xp, bu: (() => { const q = burst(46, { size: .07, speed: 4.2, mat: glow(C.orange, 1.7), seed: 30 + i, origin: [-1.2, 0, 0], area: [.3, .3, .1], grav: 6 }); sc.add(q); return q; })() }; });
  const lvT = fitW(text3('LEVEL', { size: 1, depth: .25, mat: std(C.cyan, { emissive: C.cyan, emissiveIntensity: .5 }) }), 1.5), l7 = text3('07', { size: 1.5, depth: .3, mat: std(C.orange, { emissive: C.orange, emissiveIntensity: .45 }) }), l8 = text3('08', { size: 1.5, depth: .3, mat: std(C.orange, { emissive: C.orange, emissiveIntensity: .6 }) }); const lv = new THREE.Group(); lv.add(l7, l8, lvT); lvT.position.y = 1.02; sc.add(lv); const lb = burst(130, { size: .09, speed: 7, mat: glow(C.yellow, 1.7), seed: 50, grav: 6, origin: [0, 0, .3] }); sc.add(lb);
  const loop = new THREE.Mesh(arcGeo(2.75, .055, 0, TAU * .86), ringMat), lg = new THREE.Group(), hd = new THREE.Mesh(new THREE.SphereGeometry(.15, 24, 18), glow(0xffffff, 2.6)); hd.position.set(2.75, 0, 0); lg.add(loop, hd); sc.add(lg);
  floor(sc, 0x0d3f73, .6, -3.1).material.metalness = 0; spot(sc, 0xffffff, 230, -4, 8, 8, 0, 0, 0, .45); pt(sc, C.cyan, 80, -4, 1, -2.5); pt(sc, C.orange, 80, 4, -1, -2); const du = dust(260, [10, 10, 10], 0x90d8ff, .04, 14); sc.add(du);
  s.update = t => {
    const inn = eo(seg(t, 20.12, 20.75)), suck = t => ei(seg(t, 21.3, 21.85), 2), bump = seg(t, 21.8, 21.9) * Math.exp(-6 * Math.max(0, t - 21.85)), side = eio(seg(t, 22, 22.45)), lvK = seg(t, 23.9, 24.1), bk1 = eio(seg(t, 24.62, 24.95));
    const y0 = lerp(-6, 0, inn) + .07 * Math.sin(t * 1.8); phone.position.set(0, y0 + .25 * side - .25 * bk1, -1.2 * side + 1.2 * bk1); phone.rotation.set(.04 * Math.sin(t * 1.4) - .12 * side + .12 * bk1, lerp(3.6, -.22, inn) + .28 * Math.sin((t - 20.7) * 1.1) - .25 * side + .3 * bk1, 0); phone.scale.setScalar(1 + .09 * bump); setScroll(lerp(.0, 1 - vis, eio(seg(t, 21.95, 22.6)) * (1 - bk1)));
    goals.forEach((q, i) => { const e = back(seg(t, 20.2 + i * .09, 20.55 + i * .09), 1.4), k = suck(t - i * .035); q.m.visible = e > 0 && k < 1; q.m.position.set(q.p[0] * (1 - k) * lerp(2.4, 1, e), q.p[1] * (1 - k) + .1 * Math.sin(t * 3 + i), lerp(q.p[2], .1, k)); q.m.rotation.set(.3 * q.r + k * 4 * q.r, .5 * q.r + k * 6, q.r * .5 + .06 * Math.sin(t * 2 + i)); q.m.scale.setScalar(Math.max(.0001, q.m.userData.k * e * (1 - k * .92))); });
    cards.forEach((c, i) => { const p = back(seg(t, 22.0 + i * .13, 22.36 + i * .13), 1.3), t1 = 23.2 + i * .17, on = t >= t1, u = t - t1, aw = ei(seg(t, 24.5 + i * .04, 24.8 + i * .04), 2), y = 1.0 - i * .92; c.g.visible = p > 0 && aw < 1; c.g.position.set(lerp(0, 0, p) + aw * 5 * (i % 2 ? 1 : -1), lerp(-.6, y, p) + .035 * Math.sin(t * 2.5 + i), lerp(-1, 1.15, p)); c.g.rotation.set(lerp(1.3, 0, p), -.1 + .1 * Math.sin(t * 1.3 + i) + aw * 2, on ? .04 * Math.sin(u * 26) * Math.exp(-7 * u) : 0); c.g.scale.setScalar(Math.max(.0001, lerp(.15, 1.0, p) * (on ? 1 + .09 * Math.exp(-9 * u) : 1))); c.f.material.map = on ? c.b : c.a; c.bu.position.copy(c.g.position); c.bu.set(u); const xk = back(seg(t, t1, t1 + .2), 2); c.xp.visible = on && u < .95; c.xp.position.set([.75, -.7, .75][i], y + .25 + 1.1 * eo(u / .9, 2), 1.9); c.xp.rotation.set(0, .4 * Math.sin(u * 5), .08); c.xp.scale.setScalar(Math.max(.0001, c.xp.userData.k * xk * (1 - ei(seg(u, .6, .95))))); });
    lv.visible = t > 23.86 && t < 24.9; const lk = back(lvK, 2), fp = eio(seg(t, 24.08, 24.3)); lv.position.set(0, 2.45, 1.3); lv.scale.setScalar(Math.max(.0001, .8 * lk * (1 - ei(seg(t, 24.62, 24.88))))); l7.rotation.x = fp * 1.57; l8.rotation.x = (fp - 1) * 1.57; l7.visible = fp < .5; l8.visible = fp >= .5; lb.position.copy(lv.position); lb.set(t - 24.2);
    const lp = eo(seg(t, 24.8, 25.35)); lg.visible = t > 24.78; lg.scale.setScalar(Math.max(.001, lerp(2.4, 1, lp) - .22 * back(seg(t, 25.68, 26), 2))); lg.rotation.set(1.2 + .15 * Math.sin(t * 1.5), .35 * Math.sin(t * 1.1), -(t - 24.8) * 4.2); lg.position.y = -.1;
    const pull = eio(seg(t, 25.62, 26.3)), [dx, dy] = shake(t, 24.2, .13, .35), ov = eio(seg(t, 20.12, 24.6)); s.look(lerp(-1.4, .9, ov) * (1 - bk1) + dx, lerp(.2, .9, ov) * (1 - bk1) + dy + .5 * bk1, lerp(8.8, 8.2, inn) + .5 * side + 1.4 * bk1 * (1 - pull) - 2.8 * pull, 0, .55 * side * (1 - bk1), 0, lerp(.1, -.04, ov));
    return { whip: [t < 20.26 ? .5 * (1 - seg(t, 20.12, 20.26)) : 0, 0], zoom: .16 * Math.sin(Math.PI * seg(t, 25.62, 26.2)) + .1 * bump + (t > 26.74 ? .6 * ei(seg(t, 26.74, 26.88)) : 0), ca: .0015 + (t > 24.2 ? .007 * Math.exp(-8 * (t - 24.2)) : 0), bloom: .4 };
  }; S.push(s);
}

// ---------- 9a · open the loop ----------

{
  const s = shot(26.88, 28.04, { bg: 0x030a12, fog: [0x030a12, 12, 50], fov: 58 }), sc = s.scene, rings = []; const HM = [C.cyan, 0x5a7dff, C.orange, C.yellow, C.cyan, 0x5a7dff, C.orange, C.yellow];
  for (let i = 0; i < 8; i++) { const g = new THREE.Group(), m = new THREE.Mesh(arcGeo(1.7, .085, 0, TAU, 200), glow(HM[i], 2)); m.userData.n = m.geometry.index.count; g.add(m); g.position.z = -i * 3.6; g.rotation.z = i * .7; sc.add(g); rings.push({ g, m }); } const du = dust(500, [8, 8, 40], 0xa0e8ff, .05, 2); du.position.z = -14; sc.add(du); const bu = burst(120, { size: .07, speed: 6, mat: glow(0xffffff, 1.8), seed: 71, grav: 2, origin: [1.7, 0, 0] }); sc.add(bu); const core = new THREE.Sprite(softSprite(0xffffff, 1.6)); core.position.z = -34; core.scale.setScalar(16); sc.add(core);
  s.update = t => { rings.forEach(({ g, m }, i) => { const o = eo(seg(t, 26.94 + i * .05, 27.3 + i * .06)); m.geometry.setDrawRange(0, Math.floor(m.userData.n * (1 - .3 * o) / 6) * 6); g.rotation.z = i * .7 + (t - 26.9) * (i % 2 ? 1.6 : -1.6); }); bu.set(t - 26.94); const f = ei(seg(t, 27.1, 28.04), 2); s.look(.25 * Math.sin(t * 5) * f, 0, lerp(7.4, -25, f), 0, 0, -40, f * 1.1); return { zoom: .5 * f + (t < 27 ? .5 * (1 - seg(t, 26.88, 27)) : 0), flash: t > 27.84 ? ei(seg(t, 27.84, 28.04)) : 0, ca: .003 + .008 * f }; }; S.push(s);
}
// ---------- 9b · the waiting hall ----------

{
  const s = shot(28.04, 30.24, { bg: 0x9fb0b4, fog: [0x9fb0b4, 7, 34], envK: .55, fov: 44 }), sc = s.scene; const fl = floor(sc, 0x7f9094, .3); fl.material.metalness = .2; const cm = std(0x4d6a70, { roughness: .6 }), lm = std(0xdfe6e8, { metalness: .9, roughness: .3 }); const parts = [[new RoundedBoxGeometry(.78, .09, .74, 2, .03), cm, 0, .62, 0, 0], [new RoundedBoxGeometry(.78, .82, .08, 2, .03), cm, 0, 1.1, -.38, -.14], ...[[-.33, .3], [.33, .3], [-.33, -.3], [.33, -.3]].map(([x, z]) => [new THREE.CylinderGeometry(.025, .025, .6, 8), lm, x, .3, z, 0])], n = 44; const O = new THREE.Object3D(), M2 = new THREE.Matrix4(); parts.forEach(([g, m, x, y, z, rx]) => { const im = new THREE.InstancedMesh(g, m, n); im.frustumCulled = false; im.castShadow = im.receiveShadow = true; O.position.set(x, y, z); O.rotation.set(rx, 0, 0); O.updateMatrix(); const loc = O.matrix.clone(); for (let i = 0; i < n; i++) { const sd = i % 2 ? 1 : -1; M2.makeRotationY(-sd * Math.PI / 2 + .0); M2.setPosition(sd * 1.75, 0, 2.6 - Math.floor(i / 2) * 1.25); im.setMatrixAt(i, M2.clone().multiply(loc)); } sc.add(im); });
  for (let i = 0; i < 10; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(2.4, .5), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.5, 1.6, 1.6) })); p.rotation.x = Math.PI / 2; p.position.set(0, 4.7, 1 - i * 3.6); sc.add(p); }
  const board = k => canvasTex(1100, 480, (g, w, h) => { g.fillStyle = '#0c0f12'; g.fillRect(0, 0, w, h); g.font = '44px Mono'; g.fillStyle = '#8fa3a8'; g.fillText('ARRIVALS', 44, 70); [['THE MOOD', 'DELAYED'], ['MOTIVATION', 'DELAYED'], ['PERFECT TIME', 'CANCELLED']].forEach((r, i) => { g.fillStyle = '#171c21'; g.fillRect(36, 104 + i * 118, w - 72, 100); g.textAlign = 'left'; g.font = '62px Mono'; g.fillStyle = '#ffd35c'; g.fillText(r[0], 58, 176 + i * 118); g.textAlign = 'right'; g.fillStyle = k || i ? '#ff4056' : '#40242a'; g.fillText(r[1], w - 58, 176 + i * 118); g.textAlign = 'left'; }); }), b1 = board(1), b0 = board(0); const bg = new THREE.Group(), bx = new THREE.Mesh(new RoundedBoxGeometry(3.5, 1.62, .22, 3, .04), std(0x1a2024, { roughness: .4, metalness: .5 })), bf = new THREE.Mesh(new THREE.PlaneGeometry(3.36, 1.47), new THREE.MeshBasicMaterial({ map: b1, toneMapped: false })); bf.position.z = .115; for (const x of [-1.2, 1.2]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 2, 8), lm); c.position.set(x, 1.7, 0); bg.add(c); } bg.add(bx, bf); bg.position.set(0, 3, -2.6); sc.add(bg); spot(sc, 0xffffff, 150, 0, 7, 5, 0, 0, -3, .8); sc.add(new THREE.HemisphereLight(0xe8f4f6, 0x50666c, 1.3));
  s.update = t => { const k = seg(t, 28.04, 30.24), dz = eo(k, 1.6); s.cam.fov = lerp(62, 36, dz); s.cam.updateProjectionMatrix(); s.look(.12 * Math.sin(t), 1.75, lerp(3.4, 7.2, dz), 0, 2.05, -4, .015 * Math.sin(t * 1.2)); bg.rotation.x = .05 * Math.sin(t * 1.4); bf.material.map = Math.floor(t * 4) % 2 && t > 28.6 ? b0 : b1; return { flash: t < 28.4 ? 1 - eo(seg(t, 28.04, 28.4)) : 0, dark: t > 30.08 ? ei(seg(t, 30.08, 30.24)) : 0, vig: .5, bloom: .12, grain: .05 }; }; S.push(s);
}

// ---------- 10 · the loop closes: MARK II ----------

{
  const s = shot(30.24, DUR + 1, { bg: 0x0a2342, fog: [0x0a2342, 11, 34], envK: .9 }), sc = s.scene, hex = []; const RR = 1.55, P = i => V(Math.sin(i * TAU / 6) * RR, Math.cos(i * TAU / 6) * RR, 0), cy = std(C.cyan, { emissive: C.cyan, emissiveIntensity: 1.1, roughness: .3 }); const logo = new THREE.Group(); logo.position.y = 1.15; sc.add(logo);
  for (let i = 0; i < 6; i++) { const a = P(i), b = P(i + 1), m = new THREE.Mesh(new THREE.CylinderGeometry(.085, .085, a.distanceTo(b), 6), cy), j = new THREE.Mesh(new THREE.SphereGeometry(.088, 12, 10), cy), g = new THREE.Group(); const mid = a.clone().add(b).multiplyScalar(.5), d = b.clone().sub(a); m.rotation.z = Math.atan2(d.y, d.x) - Math.PI / 2; j.position.copy(a).sub(mid); g.add(m, j); g.userData.p = mid; logo.add(g); hex.push(g); }
  const bars = [-1, 1].map(x => { const b = new THREE.Mesh(new RoundedBoxGeometry(.36, 1.35, .4, 3, .04), std(C.orange, { emissive: C.orange, emissiveIntensity: .65, roughness: .3 })); b.userData.x = x * .34; b.castShadow = true; logo.add(b); return b; }); const nm = letters3('MARK II', { size: 1, depth: .3, mat: std(C.white, { roughness: .25, emissive: 0xffffff, emissiveIntensity: .12 }), side: std(0x1b7f9c, { emissive: C.cyan, emissiveIntensity: .35 }) }); fitW(nm, 3.3); nm.position.y = -1.35; sc.add(nm); floor(sc, 0x0a2342, .5, -2.05);
  spot(sc, 0xffffff, 190, -3, 6, 8, 0, 0, 0, .5); const o1 = pt(sc, C.orange, 0, 0, 1.1, 2.2); pt(sc, C.cyan, 60, 0, 2, -3); const bu = burst(190, { size: .08, speed: 8, mat: glow(C.orange, 1.7), seed: 91, grav: 5, origin: [0, 1.15, 0], life: 2, floor: -2.05 }), bu2 = burst(120, { size: .06, speed: 7, mat: glow(C.cyan, 1.8), seed: 92, grav: 3, origin: [0, 1.15, 0], life: 2 }); sc.add(bu, bu2); const wm = new THREE.MeshBasicMaterial({ color: 0x9feaff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }), wv = new THREE.Mesh(new THREE.RingGeometry(.95, 1, 96), wm); wv.position.set(0, 1.15, -.2); sc.add(wv); const du = dust(300, [10, 10, 10], 0xa0e0ff, .045, 19); sc.add(du);
  const T = 31.7; s.update = t => {
    hex.forEach((g, i) => { const k = eio(seg(t, 30.3 + i * .16, 30.75 + i * .165)), p = g.userData.p, a = i * 1.9; g.position.set(lerp(Math.cos(a) * 5, p.x, k), lerp(Math.sin(a) * 6, p.y, k), lerp(4, 0, k)); g.rotation.set((1 - k) * 5, (1 - k) * 4, (1 - k) * 3); }); const u = t - T; bars.forEach((b, i) => { const q = t - (i ? 32.02 : T), k = ei(seg(t, (i ? 32.02 : T) - .16, i ? 32.02 : T), 2); b.visible = k > 0; b.position.set(b.userData.x, 0, lerp(7, 0, k)); b.scale.setScalar(q > 0 ? 1 + .18 * Math.exp(-10 * q) : 1); }); nm.letters.forEach((m, i) => { const t0 = i < 4 ? T + i * .05 : 32.0 + (i - 4) * .05, k = back(seg(t, t0, t0 + .28), 1.8); m.visible = k > 0; m.position.y = -1.2 * (1 - k); m.rotation.x = -1.5 * (1 - k); }); o1.intensity = .3 * (u > 0 ? 30 + 60 * Math.exp(-4 * u) : 0); bu.set(u); bu2.set(t - 32.02); wv.visible = u > 0 && u < .7; wv.scale.setScalar(1 + 7 * eo(u / .7)); wm.opacity = .9 * (1 - cl(u / .7));
    logo.rotation.set(0, lerp(-.7, 0, eio(seg(t, 30.24, 31.7))) + .2 * Math.sin(Math.max(0, u) * 1.5), 0); nm.rotation.y = .12 * Math.sin(Math.max(0, u) * 1.5); const [dx, dy] = shake(t, T, .28, .5), [ex, ey] = shake(t, 32.02, .2, .4); s.look(dx + ex, .3 + dy + ey, lerp(11, 9.2, eio(seg(t, 30.24, 31.6))) + .5 * Math.max(0, Math.exp(-6 * u) * +(u > 0)) - .5 * seg(t, 32, DUR), 0, .15, 0, 0);
    const f = u > 0 ? Math.exp(-13 * u) : 0; return { dark: t < 30.36 ? 1 - seg(t, 30.24, 30.36) : 0, flash: .4 * f, fcol: 0xffd0b0, ca: .0015 + .011 * (f + (t > 32.02 ? Math.exp(-13 * (t - 32.02)) : 0)), zoom: .13 * f };
  }; S.push(s);
}

// ---------- overlay ----------

const cap = captions(words, { max: 3, y: .755, size: 100, colors: { finish: '#ff2e4d', opposite: '#35d6ff', unpaid: '#ff2e4d', paid: '#35d6ff', hates: '#ff2e4d', badly: '#35d6ff', two: '#35d6ff', minutes: '#35d6ff', start: '#ffc93c', xp: '#ff6a2b', levels: '#ff6a2b', missions: '#35d6ff', mark: '#35d6ff', ii: '#ff6a2b', loop: '#35d6ff', loops: '#35d6ff' } });
window.duration = DUR;
window.frame = async (t, q) => {
  const s = S.find(s => t >= s.a && t < s.b) || S[S.length - 1], f = s.update(t) || {}, u = st.fx; u.ca.value = f.ca ?? .0015; u.zoom.value = f.zoom || 0; u.whip.value.set(...(f.whip || [0, 0])); u.flash.value = cl(f.flash || 0); u.fcol.value.set(f.fcol ?? 0xffffff); u.dark.value = f.dark || 0; u.vig.value = f.vig ?? .5; u.grain.value = f.grain ?? .03; u.seed.value = (t * 7.13) % 1; st.bloom.strength = f.bloom ?? .38;
  st.render(s.scene, s.cam); out.drawImage(document.getElementById('gl'), 0, 0); out.save(); out.scale(W / 1080, W / 1080); if (t < 31.6) cap(out, 1080, 1920, t);

  if (t > 12.7 && t < 15.3) { out.globalAlpha = seg(t, 12.7, 12.95); out.font = '32px Mono'; out.textAlign = 'center'; out.fillStyle = '#c7d2e6'; out.fillText('Zeigarnik, 1927', 540, 1556); }
  out.restore(); return document.getElementById('out').toDataURL('image/jpeg', q).split(',')[1];
};

window.ready = true;
