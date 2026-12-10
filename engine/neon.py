# MARK II neon engine: frame composer, primitives, stick figures, captions
import math, sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
GY = 1420                      # ground line
CX = W // 2
import os as _os
ASSETS = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'assets')
FD = _os.path.join(ASSETS, 'fonts') + '/'
F_BLACK = FD + 'Inter-Black.otf'
F_SEMI = FD + 'Inter-SemiBold.otf'
F_BOLD = FD + 'Inter-ExtraBold.otf'
MONO = FD + 'DejaVuSansMono-Bold.ttf'
MONTS = FD + 'Montserrat.ttf'

YEL = (255, 214, 64)
CYA = (53, 214, 255)
ORA = (255, 107, 44)
RED = (255, 59, 80)
GRY = (150, 160, 176)
WHT = (245, 247, 250)
GRN = (92, 255, 160)

_fc = {}
def font(p, s):
    k = (p, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, int(s))
    return _fc[k]

def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x):
    x = cl(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def mix(c1, c2, k): return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))
def dim(c, k): return tuple(int(v * k) for v in c)

# ---------- static background ----------
def make_bg():
    rng = np.random.default_rng(7)
    y = np.linspace(0, 1, H)[:, None]
    base = np.zeros((H, W, 3), np.float32)
    base[:] = np.array([3, 5, 10], np.float32)
    base += (np.array([6, 9, 18], np.float32) * (1 - y))[:, :, None].reshape(H, 1, 3) * 1.0
    im = Image.new('RGB', (W // 2, H // 2), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(22):
        x, yy = rng.uniform(0, W // 2), rng.uniform(80, H // 2 - 80)
        r = rng.uniform(14, 46)
        c = YEL if rng.random() < .6 else (90, 100, 120)
        a = rng.uniform(.08, .22)
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=dim(c, a))
    im = im.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    base += np.asarray(im, np.float32)
    # vignette
    yy, xx = np.mgrid[0:H, 0:W]
    v = ((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .52) / (H * .62)) ** 2
    base *= np.clip(1.15 - v * .6, .35, 1)[:, :, None]
    return base
BG = make_bg()

def make_cone():
    im = Image.new('L', (W // 2, H // 2), 0)
    d = ImageDraw.Draw(im)
    top, bot = 330 // 2, (GY + 40) // 2
    d.polygon([(CX // 2 - 26, top), (CX // 2 + 26, top), (CX // 2 + 190, bot), (CX // 2 - 190, bot)], fill=255)
    d.ellipse((CX // 2 - 210, bot - 30, CX // 2 + 210, bot + 30), fill=255)
    im = im.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR)
    a = np.asarray(im, np.float32) / 255.0
    yy = np.linspace(0, 1, H)[:, None]
    return a * (0.35 + 0.65 * yy)
CONE = make_cone()

def make_floor():
    yy = np.arange(H)[:, None].astype(np.float32)
    xx = np.arange(W)[None, :].astype(np.float32)
    g = np.exp(-((yy - GY) / 70.0) ** 2) * np.exp(-((xx - CX) / 520.0) ** 2)
    below = np.clip((yy - GY) / 420.0, 0, 1)
    pool = np.exp(-((xx - CX) / 330.0) ** 2) * np.exp(-((yy - GY - 10) / 60.0) ** 2)
    return g.astype(np.float32), pool.astype(np.float32), below.astype(np.float32)
FLOOR, POOL, BELOW = make_floor()

# ---------- frame composer ----------
class Frame:
    def __init__(self):
        self.L = Image.new('RGBA', (W, H), (0, 0, 0, 0))   # neon layer (glows)
        self.T = Image.new('RGBA', (W, H), (0, 0, 0, 0))   # flat layer (no glow)
        self.dl = ImageDraw.Draw(self.L)
        self.dt = ImageDraw.Draw(self.T)
        self.cone = None; self.cone_k = 0
        self.floor_c = YEL; self.floor_k = 0.55
        self.tint = None; self.tint_k = 0
        self.fade = 1.0
    def render(self):
        out = BG.copy()
        if self.tint is not None and self.tint_k > 0:
            out += np.array(self.tint, np.float32)[None, None, :] * .10 * self.tint_k
        if self.cone is not None and self.cone_k > 0:
            out += CONE[:, :, None] * np.array(self.cone, np.float32)[None, None, :] * .42 * self.cone_k
            out += POOL[:, :, None] * np.array(self.cone, np.float32)[None, None, :] * .5 * self.cone_k
        fc = np.array(self.floor_c, np.float32)[None, None, :]
        out += FLOOR[:, :, None] * fc * .35 * self.floor_k
        out[GY:GY + 3] = out[GY:GY + 3] * .4 + fc[0] * .55 * self.floor_k
        out *= (1 - BELOW[:, :, None] * .55)
        Lr = self.L.resize((W // 4, H // 4), Image.BILINEAR)
        g1 = np.asarray(Lr.filter(ImageFilter.GaussianBlur(4)), np.float32)
        g2 = np.asarray(Lr.filter(ImageFilter.GaussianBlur(12)), np.float32)
        g = (g1 * 1.25 + g2 * 1.1)
        ga = g[:, :, 3:4] / 255.0
        glow = np.asarray(Image.fromarray(np.clip(g[:, :, :3] * ga / np.maximum(ga, 1e-3) , 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)
        gaf = np.asarray(Image.fromarray(np.clip(ga[:, :, 0] * 255, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)[:, :, None] / 255.0
        out += glow * gaf * 0.95
        for lay in (self.L, self.T):
            a = np.asarray(lay, np.float32)
            al = a[:, :, 3:4] / 255.0
            out = out * (1 - al) + a[:, :, :3] * al
        out *= self.fade
        return np.clip(out, 0, 255).astype(np.uint8)

# ---------- primitives ----------
def line(d, pts, col, w=11, a=255):
    d.line(pts, fill=col + (a,), width=int(w), joint='curve')
    for p in (pts[0], pts[-1]):
        r = w / 2; d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col + (a,))

def text_c(d, xy, s, f, col, a=255, anchor='mm'):
    d.text(xy, s, font=f, fill=col + (int(a),), anchor=anchor)

def rrect(d, box, r, col, w=6, a=255, fill=None):
    d.rounded_rectangle(box, r, outline=col + (int(a),), width=int(w), fill=fill)

# stick figure: local coords, origin = feet center on ground, y up negative
def pose_stand(arms='down', walk=None, s=1.0):
    P = {}
    P['head'] = (0, -330); P['neck'] = (0, -292); P['hip'] = (0, -150)
    if walk is None:
        P['lk'] = (-16, -75); P['lf'] = (-30, 0); P['rk'] = (16, -75); P['rf'] = (30, 0)
    else:
        ph = walk
        sw = math.sin(ph) * 40
        P['lk'] = (sw * .6 + 6, -78); P['lf'] = (sw, -max(0, math.sin(ph + 1.6)) * 22)
        P['rk'] = (-sw * .6 + 6, -78); P['rf'] = (-sw, -max(0, math.sin(ph + 1.6 + math.pi)) * 22)
    if arms == 'down':
        P['le'] = (-22, -215); P['lh'] = (-30, -140); P['re'] = (22, -215); P['rh'] = (30, -140)
    elif arms == 'up':
        P['le'] = (-40, -330); P['lh'] = (-62, -395); P['re'] = (40, -330); P['rh'] = (62, -395)
    elif arms == 'walk':
        sw = math.sin(walk) * 30
        P['le'] = (-sw * .5, -215); P['lh'] = (-sw, -145); P['re'] = (sw * .5, -215); P['rh'] = (sw, -145)
    elif arms == 'point':
        P['le'] = (-22, -215); P['lh'] = (-30, -140); P['re'] = (55, -265); P['rh'] = (110, -275)
    elif arms == 'phone':
        P['le'] = (-26, -205); P['lh'] = (-6, -245); P['re'] = (26, -205); P['rh'] = (6, -245)
    return P

def pose_sit():
    return {'head': (0, -330 + 60), 'neck': (0, -292 + 60), 'hip': (0, -150 + 50),
            'lk': (70, -105), 'lf': (78, 0), 'rk': (80, -100), 'rf': (92, 0),
            'le': (20, -170), 'lh': (60, -150), 're': (28, -165), 'rh': (70, -145)}

def draw_fig(d, P, x, y, col, s=1.0, rot=0.0, w=12, a=255, head_r=30, fillhead=True):
    cr, sr = math.cos(rot), math.sin(rot)
    def T(p):
        px, py = p[0] * s, p[1] * s
        return (x + px * cr - py * sr, y + px * sr + py * cr)
    q = {k: T(v) for k, v in P.items()}
    for chain in (('neck', 'hip'), ('hip', 'lk', 'lf'), ('hip', 'rk', 'rf'), ('neck', 'le', 'lh'), ('neck', 're', 'rh')):
        line(d, [q[c] for c in chain], col, w * s, a)
    hx, hy = q['head']; r = head_r * s
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=(col + (a,)) if fillhead else None, outline=col + (a,), width=int(w * s))
    return q

def bed(d, x, y, col=(200, 210, 225), a=255):
    # x = left (headboard), y = ground
    line(d, [(x, y), (x, y - 190)], col, 9, a)
    line(d, [(x, y - 80), (x + 420, y - 80)], col, 9, a)
    line(d, [(x, y - 118), (x + 420, y - 118), (x + 420, y)], col, 9, a)
    line(d, [(x + 420, y - 80), (x + 420, y)], col, 9, a)

def sofa(d, x, y, col=(200, 210, 225), a=255):
    rrect(d, (x - 190, y - 230, x + 190, y - 150), 22, col, 8, a)
    rrect(d, (x - 210, y - 160, x + 210, y - 80), 18, col, 8, a)
    line(d, [(x - 170, y - 80), (x - 170, y)], col, 8, a)
    line(d, [(x + 170, y - 80), (x + 170, y)], col, 8, a)

def bubble(d, cx, cy, rw, rh, col, k=1.0, a=255, tail=None):
    if k <= 0: return
    rw2, rh2 = rw * k, rh * k
    d.ellipse((cx - rw2, cy - rh2, cx + rw2, cy + rh2), outline=col + (a,), width=7, fill=dim(col, .12) + (int(a * .5),))
    if tail:
        for i, (tx, ty, tr) in enumerate(tail):
            if k > .3 + i * .15:
                d.ellipse((tx - tr, ty - tr, tx + tr, ty + tr), outline=col + (a,), width=5)

def icon_dumbbell(d, x, y, col, s=1.0, a=255):
    line(d, [(x - 60 * s, y), (x + 60 * s, y)], col, 9 * s, a)
    for sx in (-1, 1):
        rrect(d, (x + sx * 60 * s - 12 * s, y - 34 * s, x + sx * 60 * s + 12 * s, y + 34 * s), 6, col, 7 * s, a)
        rrect(d, (x + sx * 84 * s - 8 * s, y - 22 * s, x + sx * 84 * s + 8 * s, y + 22 * s), 5, col, 6 * s, a)

def icon_chart(d, x, y, col, s=1.0, a=255):
    pts = [(x - 70 * s, y + 40 * s), (x - 25 * s, y), (x + 10 * s, y + 18 * s), (x + 70 * s, y - 45 * s)]
    line(d, pts, col, 9 * s, a)
    line(d, [(x + 38 * s, y - 48 * s), (x + 72 * s, y - 47 * s), (x + 70 * s, y - 14 * s)], col, 9 * s, a)

def icon_trophy(d, x, y, col, s=1.0, a=255):
    d.arc((x - 42 * s, y - 70 * s, x + 42 * s, y + 20 * s), 0, 180, fill=col + (a,), width=int(8 * s))
    line(d, [(x - 42 * s, y - 25 * s), (x - 42 * s, y - 50 * s), (x + 42 * s, y - 50 * s), (x + 42 * s, y - 25 * s)], col, 8 * s, a)
    line(d, [(x, y + 20 * s), (x, y + 45 * s)], col, 8 * s, a)
    line(d, [(x - 30 * s, y + 50 * s), (x + 30 * s, y + 50 * s)], col, 8 * s, a)

def badge(d, cx, cy, s, col, k=1.0, a=255, fs=34):
    if k <= 0: return
    f = font(F_BLACK, fs * (0.85 + .15 * k))
    bw = d.textlength(s, font=f) + 46
    d.rounded_rectangle((cx - bw / 2, cy - fs * .9, cx + bw / 2, cy + fs * .9), 14, outline=col + (int(a * k),), width=5, fill=dim(col, .15) + (int(170 * k),))
    text_c(d, (cx, cy + 1), s, f, col, a * k)

# ---------- captions ----------
def caption(fr, t, events):
    """events: list of (t0, pre, big, post, bigcol) — latest started one shows."""
    ev = None
    for e in events:
        if t >= e[0]: ev = e
    if ev is None: return
    t0, pre, big, post, bc = ev
    u = t - t0
    y = 300
    if pre:
        a = eo(u / .12)
        text_c(fr.dt, (CX, y), pre, font(F_SEMI, 54), WHT, 255 * a)
        y += 50
    if big:
        ub = u - (0.12 if pre else 0)
        if ub > 0:
            k = eo(ub / .16)
            size = 150
            f = font(F_BLACK, size)
            tw = fr.dl.textlength(big, font=f)
            if tw > 940: size = int(size * 940 / tw)
            amp = .28 if tw < 720 else .06
            sc = 1 + amp - amp * back(ub / .22)
            f = font(F_BLACK, size * sc)
            text_c(fr.dl, (CX, y + size * .62), big, f, bc, 120 * k)
            text_c(fr.dt, (CX, y + size * .62), big, f, mix(bc, WHT, .35) if bc != WHT else WHT, 255 * k)
            y += size * 1.15
    if post:
        up = u - .3
        if up > 0:
            text_c(fr.dt, (CX, y + 30), post, font(F_SEMI, 50), (200, 206, 216), 255 * eo(up / .15))


APP_STRIP = Image.open(_os.path.join(ASSETS, 'app_strip.png')).convert('RGB')
