// Stick-figure animation toolbox (MARK II charter: neon yellow figure, dark navy, light cones, big glowing captions).
// 2D canvas, pure function of time. World: x to the right, y DOWN, ground at y = 0, so climbing goes to negative y.
export const W = 1080, H = 1920, TAU = Math.PI * 2;
export const C = { yel: '#ffd640', cya: '#35d6ff', ora: '#ff6b2c', red: '#ff3b50', gry: '#96a0b0', wht: '#f5f7fa', bg: '#05080f', ink: '#070a12' };
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k, seg = (t, a, b) => cl((t - a) / (b - a));
export const eo = (k, p = 3) => 1 - Math.pow(1 - cl(k), p), ei = (k, p = 3) => Math.pow(cl(k), p), eio = k => { k = cl(k); return k * k * k * (k * (6 * k - 15) + 10); };
export const back = (k, s = 1.7) => { k = cl(k); return k <= 0 ? 0 : 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); };
export const hash = (i, j = 0) => { const s = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return s - Math.floor(s); };
export const noise = (x, s = 0) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i, s), hash(i + 1, s), u) * 2 - 1; };
export const mixc = (a, b, k) => { const p = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)), x = p(a), y = p(b); return '#' + x.map((v, i) => Math.round(lerp(v, y[i], cl(k))).toString(16).padStart(2, '0')).join(''); };
export const rgba = (c, a) => { const p = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)); return `rgba(${p[0]},${p[1]},${p[2]},${a})`; };
export async function loadFonts() { for (const [n, f] of [['Black', 'Inter-Black.otf'], ['XBold', 'Inter-ExtraBold.otf'], ['Semi', 'Inter-SemiBold.otf'], ['Mono', 'DejaVuSansMono-Bold.ttf']]) { const x = new FontFace(n, `url(/assets/${f})`); await x.load(); document.fonts.add(x); } }
export const loadImg = u => new Promise((r, j) => { const i = new Image(); i.onload = () => r(i); i.onerror = j; i.src = u; });
export const mk = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; if (draw) draw(c.getContext('2d'), w, h); return c; };

// ---- stage: main canvas + quarter-size light canvas that is blurred and added back as glow ----
export class Stage {
  constructor(scale = 1) { this.k = scale; this.main = mk(W * scale, H * scale); this.g = this.main.getContext('2d'); this.lq = mk(W / 4, H / 4); this.l = this.lq.getContext('2d'); this.b1 = mk(W / 4, H / 4); this.b2 = mk(W / 8, H / 8); this.acc = mk(W * scale, H * scale); this.a = this.acc.getContext('2d'); }
  begin(cam) { for (const [c, s] of [[this.g, this.k], [this.l, .25]]) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none'; } this.g.fillStyle = C.bg; this.g.fillRect(0, 0, this.main.width, this.main.height); this.l.fillStyle = '#000'; this.l.fillRect(0, 0, W / 4, H / 4); this.world(cam); }
  world(cam) { this.cam = cam; for (const [c, s] of [[this.g, this.k], [this.l, .25]]) { c.setTransform(s, 0, 0, s, 0, 0); c.translate(W / 2, H / 2); c.rotate(cam.r || 0); c.scale(cam.z, cam.z); c.translate(-cam.x, -cam.y); } }
  screen() { for (const [c, s] of [[this.g, this.k], [this.l, .25]]) c.setTransform(s, 0, 0, s, 0, 0); }
  emit(fn, k = 1) { fn(this.g); this.l.save(); this.l.globalAlpha *= k; fn(this.l); this.l.restore(); }   // draw it AND make it glow
  block(fn) { this.l.save(); fn(this.l); this.l.restore(); }                                               // something dark in front of a glow
  glow(k = 1) { const a = this.b1.getContext('2d'), b = this.b2.getContext('2d'), g = this.g; a.globalCompositeOperation = b.globalCompositeOperation = 'copy'; a.filter = 'blur(3px)'; a.drawImage(this.lq, 0, 0); b.filter = 'blur(9px)'; b.drawImage(this.lq, 0, 0, W / 8, H / 8); g.setTransform(1, 0, 0, 1, 0, 0); g.save(); g.globalCompositeOperation = 'lighter'; g.imageSmoothingQuality = 'high'; g.globalAlpha = .55 * k; g.drawImage(this.b1, 0, 0, this.main.width, this.main.height); g.globalAlpha = .8 * k; g.drawImage(this.b2, 0, 0, this.main.width, this.main.height); g.restore(); }
  view() { const { x, y, z } = this.cam, w = W / z / 2 + 60, h = H / z / 2 + 60; return { l: x - w, r: x + w, t: y - h, b: y + h }; }
}

// ---- skeleton ----
export const L = { torso: 98, uarm: 60, farm: 58, thigh: 78, shin: 78, head: 36, w: 25 };
export function ik(ax, ay, bx, by, l1, l2, bend) { let dx = bx - ax, dy = by - ay, d = Math.hypot(dx, dy) || .001; const m = (l1 + l2) * .999; if (d > m) { dx *= m / d; dy *= m / d; bx = ax + dx; by = ay + dy; d = m; } const a = Math.acos(cl((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), t = Math.atan2(dy, dx) + a * bend; return [[ax, ay], [ax + Math.cos(t) * l1, ay + Math.sin(t) * l1], [bx, by]]; }
const poly = (c, p) => { c.beginPath(); p.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); };
// P: {hx,hy hip, lean (radians, + = forward), dir 1|-1, hands[2], feet[2], head:[dx,dy], tilt, eye:'open'|'flat'|'shut'|'wide'|'glad', mouth:0..1, elbow (number or [near, far]), knee}
// style: {col, glow, a, char 0..1}. index 0 = near limb, 1 = far limb. `props(c, joints, phase)` draws accessories, phase 'behind'|'front'
export function figure(S, P, { col = C.yel, glow = .5, a = 1, w = L.w, props } = {}) {
  const d = P.dir || 1, ln = P.lean || 0, sx = P.hx + Math.sin(ln) * L.torso * d, sy = P.hy - Math.cos(ln) * L.torso, nx = sx + Math.sin(ln * 1.3) * 14 * d, hx = nx + (P.head?.[0] || 0) * d + 4 * d, hy = sy - L.head * 1.12 + (P.head?.[1] || 0);
  const arm = i => ik(sx, sy + 10, ...P.hands[i], L.uarm, L.farm, (P.elbow?.[i] ?? P.elbow ?? 1) * d), leg = i => ik(P.hx, P.hy, ...P.feet[i], L.thigh, L.shin, -(P.knee ?? 1) * d);
  const J = { sh: [sx, sy], head: [hx, hy], hip: [P.hx, P.hy], arm: [arm(0), arm(1)], leg: [leg(0), leg(1)], d }, far = mixc(col, '#05080f', .42);
  const paint = c => {
    c.save(); c.globalAlpha *= a; c.lineCap = c.lineJoin = 'round';
    const limb = (p, k, wd = w) => { poly(c, p); c.strokeStyle = C.ink; c.lineWidth = wd + 9; c.stroke(); poly(c, p); c.strokeStyle = k; c.lineWidth = wd; c.stroke(); };
    props && props(c, J, 'behind'); limb(J.arm[1], far, w * .86); limb(J.leg[1], far, w * .94); limb([[P.hx, P.hy], [sx, sy + 4]], col, w * 1.22);
    c.beginPath(); c.arc(hx, hy, L.head, 0, TAU); c.fillStyle = col; c.strokeStyle = C.ink; c.lineWidth = 9; c.stroke(); c.fill();
    c.save(); c.translate(hx, hy); c.rotate((P.tilt || 0) * d); c.scale(d, 1); c.fillStyle = c.strokeStyle = C.ink; const e = P.eye || 'open', ex = 16, ey = -5; c.lineWidth = 6;
    if (e === 'open') { c.beginPath(); c.ellipse(ex, ey, 4.6, 7.5, 0, 0, TAU); c.fill(); } else if (e === 'wide') { c.beginPath(); c.arc(ex, ey - 2, 10, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 3.5; c.stroke(); c.fillStyle = C.ink; c.beginPath(); c.arc(ex + 3, ey - 2, 4, 0, TAU); c.fill(); } else if (e === 'flat') { c.beginPath(); c.moveTo(ex - 8, ey); c.lineTo(ex + 9, ey); c.stroke(); } else if (e === 'glad') { c.beginPath(); c.arc(ex, ey + 4, 8, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); } else { c.beginPath(); c.arc(ex, ey - 4, 8, .15 * Math.PI, .85 * Math.PI); c.stroke(); }
    if (e === 'angry') { c.beginPath(); c.moveTo(ex - 9, ey - 13); c.lineTo(ex + 11, ey - 7); c.stroke(); } const m = P.mouth || 0; if (m > .05) { c.fillStyle = '#3a0a10'; c.beginPath(); c.ellipse(19, 16, 5 + 5 * m, 3 + 11 * m, -.15, 0, TAU); c.fill(); } else if (m < 0) { c.lineWidth = 5; c.beginPath(); c.arc(15, 10, 9, .15 * Math.PI, .75 * Math.PI); c.stroke(); } c.restore();
    limb(J.leg[0], col); limb(J.arm[0], col, w * .92); props && props(c, J, 'front'); c.restore();
  };
  paint(S.g); S.l.save(); S.l.globalAlpha *= glow * a; paint(S.l); S.l.restore(); return J;
}
// climbing a peg pole in profile. h = height in pegs (float). Diagonal hand/foot pairs move together.
export const PEG = 58;
export function climb(h, px, { dir = 1, sway = 0, slip = 0, reach = 0 } = {}) {
  const lim = p => { const m = (h + p) / 2, i = Math.floor(m), v = eio((m - i - .5) * 2); return [2 * i - p + 2 * v, Math.sin(Math.PI * v)]; }, f = h - Math.floor(h), y = -(h * PEG), out = -dir;
  const hd = p => { const [q, o] = lim(p); return [px + out * (16 + o * 26), -(q + 5) * PEG]; }, ft = p => { const [q, o] = lim(1 - p); return [px + out * (20 + o * 34), Math.min(-10, -q * PEG)]; }, bob = Math.sin(f * Math.PI) * 5;
  const P = { hx: px + out * (84 + bob + sway * 26), hy: y - 96 + slip * 46, lean: .2 - sway * .22 - .06 * Math.sin(f * TAU), dir, hands: [hd(0), hd(1)], feet: [ft(0), ft(1)], head: [3, -reach * 3], tilt: -.28, elbow: 1, knee: 1 };
  if (slip) { P.feet[0] = [px + out * (62 + 18 * Math.sin(slip * 9)), y + 30 + slip * 50]; P.feet[1] = [px + out * (100 - 22 * Math.sin(slip * 8)), y + 44 + slip * 40]; } return P;
}
export function stand(x, dir = 1, { breathe = 0, y = 0 } = {}) { return { hx: x, hy: y - 150 + breathe * 3, lean: .03, dir, hands: [[x + 30 * dir, y - 134 + breathe * 3], [x - 30 * dir, y - 134 + breathe * 3]], feet: [[x + 20 * dir, y - 8], [x - 24 * dir, y - 8]], elbow: -1, knee: 1 }; }

// ---- effects ----
export function flame(S, x, y, s, t, seed = 0, k = 1) { // cartoon fire: flickering tongues in three nested colours, plus embers
  if (k <= 0) return; const N = 6, tongue = (c, i, m) => { const u = (i + .5) / N - .5, hh = s * (1.25 + .75 * noise(t * 7 + i * 3.1, seed) + .35 * noise(t * 15 + i, seed + 2)) * (1 - Math.abs(u) * 1.05) * k * m, w = s * .27 * k * (.35 + .65 * m), bx = x + u * s * 1.05, tx = bx + s * .22 * noise(t * 5 + i * 2, seed + 4); c.moveTo(bx - w, y); c.bezierCurveTo(bx - w * 1.25, y - hh * .42, tx - w * .2, y - hh * .62, tx, y - hh); c.bezierCurveTo(tx + w * .35, y - hh * .6, bx + w * 1.3, y - hh * .4, bx + w, y); c.quadraticCurveTo(bx, y + w * .7, bx - w, y); };
  for (const [col, m, e] of [['#e8361c', 1, .22], ['#ff7a1f', .76, .16], ['#ffc53a', .48, .14], ['#fff1b0', .24, .1]]) S.emit(c => { c.beginPath(); for (let i = 0; i < N; i++) tongue(c, i, m); c.fillStyle = col; c.fill(); }, e);
  S.emit(c => { for (let i = 0; i < 9; i++) { const u = (t * (.9 + hash(i, seed)) + hash(i, seed + 7)) % 1; c.fillStyle = '#ffb347'; c.globalAlpha *= 1; const r = 5 * (1 - u) * k; c.fillRect(x + (hash(i, seed + 8) - .5) * s * 1.3 + 22 * Math.sin(t * 6 + i), y - s * (.6 + 2.6 * u), r, r); } }, .5);
}
export function smoke(S, x, y, u, n = 14, s = 60, col = '#39404f', seed = 0) { if (u <= 0 || u >= 1) return; const g = S.g; g.save(); for (let i = 0; i < n; i++) { const a = hash(i, seed) * TAU, r = s * (.5 + hash(i, seed + 1)) * eo(u, 2); g.globalAlpha = .55 * (1 - u); g.fillStyle = col; g.beginPath(); g.arc(x + Math.cos(a) * s * 1.7 * eo(u, 3) * hash(i, seed + 2), y + Math.sin(a) * s * eo(u) * hash(i, seed + 4) - u * s * 1.4, r, 0, TAU); g.fill(); } g.restore(); }
export function sparks(S, x, y, u, { n = 18, sp = 420, col = C.yel, seed = 0, life = .6, g: gr = 900, size = 7 } = {}) { if (u <= 0 || u >= life) return; S.emit(c => { c.strokeStyle = col; c.lineCap = 'round'; for (let i = 0; i < n; i++) { const a = hash(i, seed) * TAU, v = sp * (.35 + hash(i, seed + 1)), X = q => x + Math.cos(a) * v * q, Y = q => y + Math.sin(a) * v * q + gr * q * q / 2, q = u, q0 = Math.max(0, u - .035); c.lineWidth = size * (1 - u / life); c.beginPath(); c.moveTo(X(q0), Y(q0)); c.lineTo(X(q), Y(q)); c.stroke(); } }); }
export const label = (S, txt, x, y, { col = C.wht, size = 30, k = 1, sub, strike = 0, glow = .5 } = {}) => { if (k <= 0) return; S.emit(c => { c.save(); c.translate(x, y); c.scale(lerp(.6, 1, back(k)), lerp(.6, 1, back(k))); c.globalAlpha *= cl(k * 2); c.font = `${size}px Mono`; c.letterSpacing = size * .16 + 'px'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = size * .28; c.lineJoin = 'round'; c.strokeStyle = 'rgba(5,8,15,.85)'; c.strokeText(txt, 0, 0); c.fillStyle = col; c.fillText(txt, 0, 0); const w = c.measureText(txt).width; if (sub) { c.font = `${size * .9}px Mono`; c.strokeText(sub, 0, -size * 1.35); c.fillStyle = C.red; c.fillText(sub, 0, -size * 1.35); } if (strike > 0) { c.strokeStyle = C.red; c.lineWidth = size * .16; c.beginPath(); c.moveTo(-w / 2 - 8, 0); c.lineTo(lerp(-w / 2 - 8, w / 2 + 8, strike), 0); c.stroke(); } c.restore(); }, glow); };
export const badge = (S, txt, x, y, { col = C.cya, size = 34, k = 1, fill = 'rgba(6,14,26,.92)' } = {}) => { if (k <= 0) return; S.emit(c => { c.save(); c.translate(x, y); const q = back(k); c.scale(q, q); c.font = `${size}px Mono`; c.letterSpacing = '2px'; const w = c.measureText(txt).width + size * 1.2, h = size * 1.8; c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, size * .35); c.fillStyle = fill; c.fill(); c.lineWidth = 5; c.strokeStyle = col; c.stroke(); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(txt, 0, size * .06); c.restore(); }, .5); };

// ---- charter captions: small white lead-in words, then one BIG glowing payoff, at the top of the screen ----
export function caption(S, t, list) {
  const c0 = list.findLast(c => t >= c.a); if (!c0 || t >= c0.b) return; const { pre = [], big, at, col = C.yel, post } = c0, out = 1 - seg(t, c0.b - .12, c0.b), y = c0.y || 250; S.screen();
  S.g.save(); S.g.globalAlpha = out; S.g.font = '52px Semi'; S.g.textBaseline = 'middle'; S.g.textAlign = 'left'; S.g.letterSpacing = '0px'; const sp = S.g.measureText(' ').width, lines = [[]]; let w = 0; for (const p of pre) { const q = S.g.measureText(p.t).width; if (w + q > 900) { lines.push([]); w = 0; } lines.at(-1).push({ ...p, w: q }); w += q + sp; }
  lines.forEach((ln, j) => { let x = W / 2 - (ln.reduce((a, b) => a + b.w + sp, -sp)) / 2; for (const p of ln) { const k = eo(seg(t, p.s - .05, p.s + .12)); S.g.globalAlpha = out * k; S.g.shadowColor = 'rgba(0,0,0,.9)'; S.g.shadowBlur = 18; S.g.fillStyle = '#f5f7fa'; S.g.fillText(p.t, x, y + j * 64 + (1 - k) * 16); x += p.w + sp; } }); S.g.restore();
  if (big && t >= at) { const u = t - at, k = back(seg(u, 0, .2), 2.4), by = y + (pre.length ? 64 * lines.length + 44 : 40); S.emit(c => { c.save(); c.globalAlpha *= out; c.translate(W / 2, by); c.font = '132px Black'; c.letterSpacing = '-3px'; const m = Math.min(1, 960 / c.measureText(big).width) * lerp(1.18, 1, k); c.scale(m, m); c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 20; c.lineJoin = 'round'; c.strokeStyle = 'rgba(4,7,13,.8)'; c.strokeText(big, 0, 0); c.fillStyle = col; c.fillText(big, 0, 0); c.restore(); }, .5 + .9 * Math.exp(-7 * u)); if (post) { S.g.save(); S.g.globalAlpha = out * seg(u, .15, .35); S.g.font = '40px Semi'; S.g.textAlign = 'center'; S.g.fillStyle = '#b9c6da'; S.g.fillText(post, W / 2, by + 110); S.g.restore(); } }
}
// match the script to the recognised words -> per line [{t, s, e}]
export function timing(lines, words, dur) { const n = w => w.toLowerCase().replace(/[^a-z0-9']/g, ''), num = { 3: 'three', 4: 'four', 5: 'five', 2: 'two', 1: 'one' }, rec = words.map(w => ({ k: num[n(w.w)] || n(w.w), s: w.s, e: w.e })), all = []; lines.forEach((l, i) => l.split(/\s+/).forEach(t => all.push({ t, i, k: n(t) }))); let j = 0; for (const a of all) { for (let q = j; q < Math.min(rec.length, j + 5); q++) if (rec[q].k === a.k) { a.s = rec[q].s; a.e = rec[q].e; j = q + 1; break; } } all.forEach((a, i) => { if (a.s !== undefined) return; let p = i - 1, q = i + 1; while (q < all.length && all[q].s === undefined) q++; const s0 = p >= 0 ? all[p].e : 0, s1 = q < all.length ? all[q].s : dur; a.s = s0 + (s1 - s0) * .15; a.e = s0 + (s1 - s0) * .85 / (q - p - 1 || 1); a.guess = true; }); return lines.map((_, i) => all.filter(a => a.i === i)); }
