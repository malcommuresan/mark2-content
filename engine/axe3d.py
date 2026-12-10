# 3D hook: an axe thrown at a wooden target in a blue grid room, ending stuck in the bullseye.
# Raw scene: axe3d(u, d, p, words, captions) -> HxWx3 uint8.
#   p['hit']  : seconds (scene time) when the axe lands (e.g. hit_word: "target")
#   p['hot']  : words drawn in red capitals (e.g. ["axe", "stuck"])
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from neon import font, cl, eo, eio, W, H, RED, WHT
import neon

SS = 2
WOOD = (176, 122, 66); WOODD = (98, 64, 34); RED_T = (206, 34, 48); WHITE_T = (236, 232, 224); YEL_T = (250, 206, 40)
TX, TY, TZ, TR, TTH = 0.15, 1.45, 4.6, 0.5, 0.13
XW, ZB = 3.2, 6.4

def norm(v): return v / np.linalg.norm(v)

class Cam:
    def __init__(s, pos, tgt, fov=55):
        s.C = np.array(pos, float); s.f = norm(np.array(tgt, float) - s.C)
        s.r = norm(np.cross(s.f, np.array([0, 1., 0]))); s.u = np.cross(s.r, s.f)
        s.F = (H / 2) / math.tan(math.radians(fov) / 2)
    def proj(s, P):
        d = np.asarray(P, float) - s.C; z = d @ s.f
        if z < 0.05: return None
        return (W / 2 + s.F * (d @ s.r) / z, H / 2 - s.F * (d @ s.u) / z, z)

# ---------- room (rendered at half resolution) ----------
HW, HH = W // 2, H // 2
_yy, _xx = np.mgrid[0:HH, 0:HW].astype(np.float32)
def room(cam):
    F = cam.F / 2
    dx = (_xx - HW / 2) / F; dy = -(_yy - HH / 2) / F
    D = cam.f[None, None, :] + dx[..., None] * cam.r[None, None, :] + dy[..., None] * cam.u[None, None, :]
    D = D / np.linalg.norm(D, axis=2, keepdims=True)
    C = cam.C
    big = np.float32(1e9)
    with np.errstate(divide='ignore', invalid='ignore'):
        tf = np.where(D[..., 1] < -1e-6, -C[1] / D[..., 1], big)
        tb = np.where(D[..., 2] > 1e-6, (ZB - C[2]) / D[..., 2], big)
        tl = np.where(D[..., 0] < -1e-6, (-XW - C[0]) / D[..., 0], big)
        tr = np.where(D[..., 0] > 1e-6, (XW - C[0]) / D[..., 0], big)
    T = np.minimum(np.minimum(tf, tb), np.minimum(tl, tr))
    P = C[None, None, :] + D * T[..., None]
    isf = T == tf; isb = (T == tb) & ~isf
    a = np.where(isf, P[..., 0], np.where(isb, P[..., 0], P[..., 2]))
    b = np.where(isf, P[..., 2], P[..., 1])
    g = 0.5
    foot = T / F * 1.3
    wv = np.maximum(0.012, foot)
    fa = np.abs(a / g - np.round(a / g)) * g; fb = np.abs(b / g - np.round(b / g)) * g
    ln = np.maximum(np.clip(1 - fa / wv, 0, 1), np.clip(1 - fb / wv, 0, 1))
    # light: bright pool around the target, darker far away
    lp = np.array([TX, 2.6, TZ - 1.0])
    dist = np.linalg.norm(P - lp[None, None, :], axis=2)
    lit = 0.55 + 0.75 * np.exp(-(dist / 4.2) ** 2)
    shade = np.where(isf, 1.0, np.where(isb, 0.9, 0.78))
    base = np.array([24, 96, 222], np.float32)
    col = base[None, None, :] * (lit * shade)[..., None]
    col = col * (1 - ln[..., None] * .82) + np.array([238, 244, 255], np.float32) * (ln * (0.6 + 0.4 * lit / 1.3))[..., None]
    # soft corner occlusion
    ao = np.ones_like(T)
    ao *= np.where(isf, 1 - 0.35 * np.exp(-np.minimum(np.abs(P[..., 0] - XW), np.abs(P[..., 0] + XW)) / .5) - 0.35 * np.exp(-np.abs(P[..., 2] - ZB) / .5), 1)
    ao *= np.where(~isf, 1 - 0.4 * np.exp(-P[..., 1] / .4), 1)
    col *= ao[..., None]
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    return im

# ---------- thrower (3D stick figure, seen from behind) ----------
def hand_pos(t, R):
    """right hand position; R = release time"""
    w0 = R - .75
    rest = np.array([.22, 1.25, .05]); up = np.array([.14, 2.02, -.16]); rel = np.array([.16, 1.78, .34]); fol = np.array([.2, 1.15, .45])
    if t < w0: return up
    if t < R - .2: return rest + (up - rest) * eio((t - w0) / (R - .2 - w0))
    if t < R: return up + (rel - up) * eio((t - (R - .2)) / .2)
    return rel + (fol - rel) * eo((t - R) / .35)

def thrower(t, R):
    hip = np.array([0, .95, 0.]); neck = np.array([0, 1.5, 0.]); head = np.array([0, 1.69, 0.])
    rh = hand_pos(t, R); rs = np.array([.17, 1.47, 0.])
    re = rs + (rh - rs) * .5 + np.array([.1, 0, -.05])
    ls = np.array([-.17, 1.47, 0.]); lh = np.array([-.26, 1.1, .12]) if t < R else np.array([-.24, 1.25, -.1])
    le = (ls + lh) / 2 + np.array([-.08, 0, 0])
    legs = [[hip, np.array([-.1, .5, .02]), np.array([-.16, 0, .05])], [hip, np.array([.1, .5, -.05]), np.array([.16, 0, -.12])]]
    return [[neck, hip], [rs, ls], [neck, rs], [neck, ls], [rs, re, rh], [ls, le, lh]] + legs, head

# ---------- axe ----------
HIT_A = .35
HEAD = [(-.055, .032), (.025, .03), (.09, .07), (.15, .095), (.165, .05), (.17, 0), (.165, -.05), (.15, -.095), (.09, -.07), (.025, -.03), (-.055, -.032)]
def axe_frame(phi):
    eu = np.array([0, -math.sin(phi), math.cos(phi)]); ev = np.array([0, math.cos(phi), math.sin(phi)])
    return eu, ev
def axe_state(t, R, Hh):
    """returns head-centre position and spin angle"""
    phi_hit = HIT_A
    eu_h, ev_h = axe_frame(phi_hit)
    edge = np.array([TX, TY - .02, TZ - TTH / 2 + .045])
    c_hit = edge - eu_h * .145
    phi_rel = -.35
    if t < R:
        w0 = R - .75
        k = cl((t - w0) / .55)
        phi = -2.1 + (phi_rel + .25 - (-2.1)) * eio(k) if t < R - .2 else -1.7 + (phi_rel + 1.7) * eio((t - (R - .2)) / .2)
        if t < w0: phi = -2.1
        eu, ev = axe_frame(phi)
        return hand_pos(t, R) + ev * .40, phi, False
    if t < Hh:
        s = (t - R) / (Hh - R)
        eu0, ev0 = axe_frame(phi_rel)
        c0 = hand_pos(R, R) + ev0 * .40
        c = c0 + (c_hit - c0) * s + np.array([0, .32 * math.sin(math.pi * s), 0])
        phi = phi_rel + (phi_hit + 2 * math.pi - phi_rel) * s
        return c, phi, False
    wob = .06 * math.exp(-(t - Hh) * 7) * math.sin((t - Hh) * 40)
    return c_hit, phi_hit + wob, True

def draw_axe(d, cam, c, phi, a=255, embed=False):
    eu, ev = axe_frame(phi)
    P = lambda u, v, x=0.0: c + eu * u + ev * v + np.array([x, 0, 0])
    p0, p1 = cam.proj(P(0, -.02)), cam.proj(P(-.0, -.46))
    if p0 and p1:
        wpx = max(3, cam.F * .034 / ((p0[2] + p1[2]) / 2))
        d.line([(p0[0] * SS, p0[1] * SS), (p1[0] * SS, p1[1] * SS)], fill=(60, 38, 20, a), width=int((wpx + 3) * SS))
        d.line([(p0[0] * SS, p0[1] * SS), (p1[0] * SS, p1[1] * SS)], fill=(186, 132, 74, a), width=int(wpx * SS))
        q = cam.proj(P(-.02, -.44));
        if q: d.ellipse(((q[0] - wpx * .6) * SS, (q[1] - wpx * .6) * SS, (q[0] + wpx * .6) * SS, (q[1] + wpx * .6) * SS), fill=(60, 38, 20, a))
    poly = HEAD
    if embed:   # hide the part of the blade that is inside the wood
        fz = TZ - TTH / 2
        ul = (fz - c[2]) / eu[2] if abs(eu[2]) > 1e-6 else 9
        out = []
        for i in range(len(poly)):
            A, B = poly[i], poly[(i + 1) % len(poly)]
            ina, inb = A[0] <= ul, B[0] <= ul
            if ina: out.append(A)
            if ina != inb:
                k = (ul - A[0]) / (B[0] - A[0]); out.append((ul, A[1] + (B[1] - A[1]) * k))
        poly = out
    for off, fillc in ((.024, (38, 42, 50)), (0, (116, 122, 134))):
        pts = [cam.proj(P(u, v, off)) for u, v in poly]
        if len(pts) > 2 and all(pts):
            d.polygon([(q[0] * SS, q[1] * SS) for q in pts], fill=fillc + (a,), outline=(18, 20, 26, a))
    if not embed:
        e = [cam.proj(P(u, v)) for u, v in HEAD[3:8]]
        if all(e): d.line([(q[0] * SS, q[1] * SS) for q in e], fill=(232, 238, 248, a), width=int(3 * SS))
    else:
        pass

def disc(cam, z, r, n=72):
    pts = []
    for i in range(n):
        an = 2 * math.pi * i / n
        q = cam.proj((TX + r * math.cos(an), TY + r * math.sin(an), z))
        if not q: return None
        pts.append((q[0] * SS, q[1] * SS))
    return pts

def draw_target(d, cam, hit_k):
    for a, b in (((TX - .33, TY - .36, TZ + .02), (TX - .62, 0, TZ + .2)), ((TX + .33, TY - .36, TZ + .02), (TX + .62, 0, TZ + .2)),
                 ((TX, TY - .2, TZ + .08), (TX, 0, TZ + .75))):
        p, q = cam.proj(a), cam.proj(b)
        if p and q:
            wpx = cam.F * .05 / ((p[2] + q[2]) / 2)
            d.line([(p[0] * SS, p[1] * SS), (q[0] * SS, q[1] * SS)], fill=WOODD + (255,), width=int(wpx * SS))
    back = disc(cam, TZ + TTH / 2, TR)
    if back: d.polygon(back, fill=WOODD + (255,))
    for i in range(1, 6):   # side band
        ring = disc(cam, TZ + TTH / 2 - TTH * i / 6, TR)
        if ring: d.polygon(ring, fill=(118, 80, 44, 255) if i % 2 else (132, 90, 50, 255))
    fz = TZ - TTH / 2
    for r, c in ((1.0, WOOD), (.9, WHITE_T), (.74, RED_T), (.58, WHITE_T), (.42, RED_T), (.26, WHITE_T), (.14, YEL_T)):
        ring = disc(cam, fz, TR * r)
        if ring: d.polygon(ring, fill=c + (255,))
    # wood grain rings on the outer band
    for r in (.93, .965):
        ring = disc(cam, fz - .001, TR * r)
        if ring: d.line(ring + [ring[0]], fill=(140, 96, 52, 255), width=2 * SS)
    if hit_k > 0:   # cracks around the impact
        cx, cy = TX, TY - .02
        for an, ln in ((.4, .2), (1.9, .16), (2.9, .22), (4.3, .18), (5.4, .15)):
            p = cam.proj((cx + .03 * math.cos(an), cy + .03 * math.sin(an), fz - .002))
            q = cam.proj((cx + ln * hit_k * math.cos(an), cy + ln * hit_k * math.sin(an), fz - .002))
            if p and q: d.line([(p[0] * SS, p[1] * SS), (q[0] * SS, q[1] * SS)], fill=(30, 18, 10, 230), width=2 * SS)

def cam_at(t, R, Hh):
    cut1 = R + .1
    if t < cut1:
        k = t / max(cut1, .1)
        return Cam((-1.5 + .15 * k, 1.8, -4.3 + .6 * k), (TX + .3, 1.2, TZ - 1.2), 50), 0
    if t < Hh:
        c, _, _ = axe_state(t, R, Hh)
        s = (t - cut1) / max(Hh - cut1, .1)
        pos = np.array([-.95, 1.6 + .05 * s, c[2] - .55])
        return Cam(pos, (TX, c[1] - .08, c[2] + .25), 55), 0
    s = t - Hh
    sh = .02 * math.exp(-s * 9)
    pos = np.array([-.78 + .1 * eio(s / 2.5) + math.sin(s * 70) * sh, 1.6 - .03 * eio(s / 2.5) + math.cos(s * 55) * sh, TZ - 1.25 + .3 * eio(s / 2.5)])
    return Cam(pos, (TX - .05, TY - .02, TZ), 50), s

def _caption(im, u, words, hot):
    cur = None
    for t0, w in words:
        if u >= t0: cur = (t0, w)
    if not cur: return
    t0, w = cur
    k = u - t0
    is_hot = neon_norm(w) in hot
    txt = w.upper() if is_hot else w
    sc = 1 + .18 * (1 - eo(k / .12))
    f = _mf(int(104 * sc))
    d = ImageDraw.Draw(im)
    d.text((W / 2 + 4, 1236 + 6), txt, font=f, fill=(0, 0, 0), anchor='mm', stroke_width=12, stroke_fill=(0, 0, 0))
    d.text((W / 2, 1236), txt, font=f, fill=(255, 52, 72) if is_hot else WHT, anchor='mm', stroke_width=5, stroke_fill=(10, 12, 18))

_MF = {}
def _mf(sz):
    if sz not in _MF:
        from PIL import ImageFont
        f = ImageFont.truetype(neon.MONTS, sz)
        try: f.set_variation_by_axes([800])
        except Exception: pass
        _MF[sz] = f
    return _MF[sz]
import re
def neon_norm(w): return re.sub(r"[^a-z0-9']", '', w.lower())

def axe3d(u, d, p, words, captions=True):
    Hh = float(p.get('hit', 1.6)); R = Hh - .55
    hot = set(neon_norm(w) for w in p.get('hot', []))
    cam, s_after = cam_at(u, R, Hh)
    base = room(cam).convert('RGBA')
    lay = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    # floor shadow of the target
    sh = [cam.proj((TX + .7 * math.cos(a), 0, TZ + .35 + .35 * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 40)]
    if all(sh): dd.polygon([(q[0] * SS, q[1] * SS) for q in sh], fill=(0, 10, 40, 70))
    stuck = u >= Hh
    draw_target(dd, cam, eo((u - Hh) / .25) if stuck else 0)
    # thrower
    segs, head = thrower(u, R)
    for seg in segs:
        pts = [cam.proj(x) for x in seg]
        if all(pts):
            wpx = cam.F * .032 / pts[0][2]
            dd.line([(q[0] * SS, q[1] * SS) for q in pts], fill=(255, 214, 64, 255), width=max(2, int(wpx * SS)), joint='curve')
    hq = cam.proj(head)
    if hq:
        r = cam.F * .1 / hq[2]
        dd.ellipse(((hq[0] - r) * SS, (hq[1] - r) * SS, (hq[0] + r) * SS, (hq[1] + r) * SS), fill=(255, 214, 64, 255))
    # axe (+ motion trail while flying)
    c, phi, emb = axe_state(u, R, Hh)
    if R <= u < Hh:
        for k, al in ((.06, 50), (.03, 90)):
            c2, phi2, _ = axe_state(u - k, R, Hh)
            draw_axe(dd, cam, c2, phi2, al)
    draw_axe(dd, cam, c, phi, 255, emb)
    lay = lay.resize((W, H), Image.BOX)
    base.alpha_composite(lay)
    im = base.convert('RGB')
    arr = np.asarray(im, np.float32)
    # vignette + impact flash
    arr *= VIG[..., None]
    if 0 <= u - Hh < .18: arr = arr + 70 * (1 - (u - Hh) / .18)
    if u > d - .25: arr *= max(0, (d - u) / .25)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    if captions: _caption(im, u, words, hot)
    return np.asarray(im)

_vy, _vx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.12 - (((_vx - W / 2) / (W * .8)) ** 2 + ((_vy - H * .5) / (H * .75)) ** 2) * .55, .45, 1).astype(np.float32)
del _vy, _vx
