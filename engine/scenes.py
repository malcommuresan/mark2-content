# Scene presets for MARK II neon videos.
# Every preset: fn(fr, u, d, p) with u = seconds since the scene started, d = scene duration,
# p = params dict from the job file. Presets draw on fr.dl (glowing layer) / fr.T (flat layer).
import math
from PIL import Image, ImageDraw
from neon import (draw_fig, pose_stand, pose_sit, sofa, bed, bubble, badge, rrect, line, text_c,
                  icon_dumbbell, icon_chart, icon_trophy, font, cl, eo, eio, back, mix, dim,
                  W, H, CX, GY, F_BLACK, F_SEMI, F_BOLD, MONO, YEL, CYA, ORA, RED, GRY, WHT, GRN)
import neon

MOODS = {'bad': RED, 'good': CYA, 'neutral': YEL, 'gold': YEL, 'orange': ORA}

def mood(fr, p, default='neutral', k=1.0):
    c = MOODS.get(p.get('mood', default), YEL)
    fr.floor_c = c
    if p.get('mood', default) == 'bad':
        fr.tint = RED; fr.tint_k = .5 * k
    return c

# ---------- small helpers ----------
def pose_slump():
    P = pose_stand('down')
    P['head'] = (30, -300); P['neck'] = (14, -272)
    P['le'] = (-10, -200); P['lh'] = (-12, -132); P['re'] = (30, -200); P['rh'] = (34, -132)
    return P

def desk(d, x, col=(205, 212, 225), book_on=1.0):
    line(d, [(x - 120, GY - 190), (x + 120, GY - 190)], col, 9)
    line(d, [(x - 100, GY - 190), (x - 100, GY)], col, 8)
    line(d, [(x + 100, GY - 190), (x + 100, GY)], col, 8)
    bc = mix((110, 118, 132), WHT, book_on)
    d.polygon([(x - 80, GY - 200), (x - 6, GY - 210), (x - 6, GY - 260), (x - 76, GY - 250)], outline=bc + (255,), fill=dim(bc, .25) + (230,))
    d.polygon([(x + 80, GY - 200), (x + 6, GY - 210), (x + 6, GY - 260), (x + 76, GY - 250)], outline=bc + (255,), fill=dim(bc, .25) + (230,))

def phone_glow(d, x, y, k=1.0, col=RED):
    rrect(d, (x - 22, y - 38, x + 22, y + 38), 8, col, 6, int(255 * k), fill=dim(col, .5) + (int(220 * k),))

def checkered(d, x, y, w=220):
    n = 11; cw = w / n
    for r in range(2):
        for i in range(n):
            c = WHT if (i + r) % 2 == 0 else (30, 34, 44)
            d.rectangle((x + i * cw, y + r * cw, x + (i + 1) * cw, y + (r + 1) * cw), fill=c + (255,))
    text_c(d, (x + w / 2, y - 40), 'START', font(F_BLACK, 40), WHT)

def calendar_card(d, x, y, word, k=1.0, col=RED, num=None):
    if k <= 0: return
    s = .6 + .4 * back(k)
    w, h = 300 * s, 330 * s
    a = int(255 * cl(k * 2))
    rrect(d, (x - w / 2, y - h / 2, x + w / 2, y + h / 2), 24 * s, WHT, 6, a, fill=(16, 18, 24, a))
    d.rectangle((x - w / 2 + 5, y - h / 2 + 5, x + w / 2 - 5, y - h / 2 + 80 * s), fill=col + (a,))
    text_c(d, (x, y - h / 2 + 42 * s), word, font(F_BLACK, int(46 * s)), WHT, a)
    if num is not None:
        text_c(d, (x, y + 50 * s), str(num), font(F_BLACK, int(130 * s)), WHT, a)

def domino2d(d, px, h, ang, col=WHT, a=255):
    t = .2 * h
    c, s = math.cos(ang), math.sin(ang)
    def P(lx, ly): return (px + lx * c + ly * s, GY - (-lx * s + ly * c))
    pts = [P(-t, 0), P(0, 0), P(0, h), P(-t, h)]
    d.polygon(pts, fill=dim(col, .14) + (int(a * .9),), outline=col + (a,))
    d.line(pts + [pts[0]], fill=col + (a,), width=max(3, int(h * .025)), joint='curve')
    d.line([P(-t * .85, h * .5), P(-t * .15, h * .5)], fill=col + (a,), width=max(2, int(h * .02)))
    r = max(2, h * .028)
    for (uu, v) in ((.5, .22), (.5, .34), (.5, .66), (.5, .78)):
        q = P(-t * uu, h * v); d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=col + (a,))

def chain(n, h0, x0, k=1.35, gap=.62):
    hs = [h0 * k ** i for i in range(n)]; xs = [x0]
    for i in range(n - 1): xs.append(xs[-1] + gap * hs[i])
    return hs, xs

def draw_chain(d, hs, xs, w, col_fallen=CYA, col_idle=(160, 168, 182)):
    for i in range(len(hs)):
        p = w - i
        if i < len(hs) - 1:
            dd = xs[i + 1] - .2 * hs[i + 1] - xs[i]; tc = math.asin(min(1, dd / hs[i]))
        else:
            tc = math.radians(84)
        if p <= 0: a = 0.0
        elif p < 1: a = tc * p ** 2
        else: a = tc + (math.radians(80) - tc) * eio((p - 1) / 1.2) if i < len(hs) - 1 else tc
        domino2d(d, xs[i], hs[i], a, col_fallen if p > 0 else col_idle)

def xp_bar(d, xp, y=GY + 80, alpha=255):
    bx0, bx1 = CX - 280, CX + 280
    for i in range(14):
        sx = bx0 + i * (bx1 - bx0) / 14
        d.polygon([(sx + 8, y), (sx + 38, y), (sx + 30, y + 22), (sx, y + 22)], fill=(ORA if i < xp * 14 else (40, 48, 62)) + (alpha,))
    text_c(d, (CX, y + 64), f'{int(xp * 310)} / 310 XP', font(MONO, 30), (190, 200, 214), alpha)

# ---------- presets ----------
def spotlight(fr, u, d, p):
    c = mood(fr, p)
    fr.cone = c if p.get('mood') != 'neutral' else YEL; fr.cone_k = eo(u / .4)
    dd = fr.dl
    if p.get('crowd', False):
        for i, dx in enumerate((-330, -200, 200, 330)):
            a = int(255 * (1 - eio((u - d * .55) / .8)) * .75)
            if a > 0:
                draw_fig(dd, pose_stand('up' if (int(u * 3 + i) % 2 == 0 and u < d * .4) else 'down'), CX + dx, GY, GRY, s=.88,
                         rot=math.sin(u * 7 + i) * .04, w=10, a=a, fillhead=False)
    draw_fig(dd, pose_stand(p.get('pose', 'down')), CX, GY, YEL)
    if p.get('badge'):
        badge(dd, CX, GY + 75, p['badge'], c, eo((u - d * .5) / .2), fs=34)

def neon_sign(fr, u, d, p):
    """A word glowing as a neon sign above the figure (e.g. LAZY)."""
    c = mood(fr, p, 'bad')
    fr.cone = c; fr.cone_k = 1
    dd = fr.dl
    draw_fig(dd, pose_stand(p.get('pose', 'down')), CX, GY, YEL)
    k = eo((u - p.get('at', 0)) / .15)
    if k > 0:
        flick = 1 if (int(u * 18) % 7) else .55
        txt = p.get('text', 'LAZY')
        f = font(F_BLACK, 170 if len(txt) <= 6 else int(170 * 6 / len(txt)) + 20)
        text_c(dd, (CX, 820), txt, f, c, 255 * k * flick)
        rrect(dd, (CX - 330, 700, CX + 330, 940), 30, c, 6, int(200 * k * flick))

def dreamer(fr, u, d, p):
    """Lying in bed with a thought bubble of goals; optional red badge at the end."""
    kb_bad = eo((u - d * .55) / .2) if p.get('badge') else 0
    fr.tint = RED; fr.tint_k = kb_bad * .7; fr.floor_c = mix(YEL, RED, kb_bad)
    dd = fr.dl; bx = CX - 210
    bed(dd, bx, GY)
    draw_fig(dd, pose_stand('down'), bx + 360, GY - 136, YEL, s=.82, rot=-math.pi / 2, w=13)
    rrect(dd, (bx + 77, GY - 280, bx + 113, GY - 220), 6, CYA, 5, 220)
    kb = back((u - .15) / .45)
    bubble(dd, CX + 80, 870, 290, 180, YEL, kb, 255, tail=[(CX - 80, 1080, 14), (CX - 120, 1140, 10), (CX - 150, 1185, 7)])
    if kb > .5:
        for i, (fn, dx) in enumerate(((icon_dumbbell, -150), (icon_chart, 10), (icon_trophy, 170))):
            ki = eo((u - .45 - i * .22) / .18)
            if ki > 0: fn(dd, CX + 80 + dx, 870, YEL, s=.95 * (.6 + .4 * back((u - .45 - i * .22) / .3)), a=int(255 * ki))
    if kb_bad > 0: badge(dd, CX, GY + 75, p['badge'], RED, kb_bad, fs=40)

def couch_promise(fr, u, d, p):
    fr.floor_c = GRY; fr.floor_k = .45
    dd = fr.dl
    sofa(dd, CX, GY)
    draw_fig(dd, pose_sit(), CX - 40, GY - 70, YEL, s=.95)
    k = back((u - .2) / .3)
    if k > 0:
        f = font(F_BOLD, 40); s = p.get('bubble', "I'LL START MONDAY...")
        bw = dd.textlength(s, font=f) + 70; cx, cy = CX + 40, 960
        dd.rounded_rectangle((cx - bw / 2 * k, cy - 50 * k, cx + bw / 2 * k, cy + 50 * k), 50, outline=WHT + (255,), width=6, fill=(20, 24, 32, 230))
        dd.polygon([(cx - 60, cy + 46 * k), (cx - 20, cy + 46 * k), (cx - 70, cy + 90 * k)], fill=WHT + (255,))
        if k > .9: text_c(dd, (cx, cy + 2), s, f, WHT)

def calendar_flip(fr, u, d, p):
    fr.tint = RED; fr.tint_k = .5; fr.floor_c = RED; fr.floor_k = .4
    dd = fr.dl
    n = int(cl((u - .1) / .16, 0, 12)); word = p.get('word', 'MONDAY')
    for i in range(min(n, 12)):
        ox, oy = (i % 4 - 1.5) * 18, -i * 6
        x0, y0 = CX - 170 + ox, 900 + oy
        top = i == n - 1
        rrect(dd, (x0, y0, x0 + 340, y0 + 380), 26, WHT if top else GRY, 7, 255 if top else 120, fill=(14, 16, 22, 240))
        if top:
            dd.rectangle((x0 + 6, y0 + 6, x0 + 334, y0 + 96), fill=RED + (255,))
            text_c(dd, (x0 + 170, y0 + 52), word, font(F_BLACK, 50 if len(word) < 8 else 40), WHT)
            text_c(dd, (x0 + 170, y0 + 240), str(1 + i * 7), font(F_BLACK, 150), WHT)
    if n > 0: badge(dd, CX, GY + 70, f'x{n * 4}', RED, eo((u - .1) / .2), fs=40)

def screen_time(fr, u, d, p):
    shake = math.sin(u * 90) * 9 if u < .4 else 0
    fr.tint = RED; fr.tint_k = .8; fr.floor_c = RED
    dd = fr.dl; x0, y0 = CX - 190 + shake, 700
    rrect(dd, (x0, y0, x0 + 380, y0 + 720), 52, WHT, 9, 255, fill=(8, 10, 16, 255))
    text_c(dd, (CX + shake, y0 + 90), p.get('label', 'SCREEN TIME'), font(MONO, 34), (200, 206, 216))
    total = int(p.get('minutes', 372)); mins = int(cl(u / 1.4) * total)
    text_c(dd, (CX + shake, y0 + 200), f'{mins // 60}H {mins % 60:02d}', font(F_BLACK, 104), RED)
    for i, h in enumerate([.35, .55, .4, .8, .65, .95, 1.0]):
        bh = 300 * h * eo((u - .1 - i * .1) / .35); bx = x0 + 52 + i * 42
        dd.rounded_rectangle((bx, y0 + 640 - bh, bx + 26, y0 + 640), 8, fill=RED + (255,))

def standing_still(fr, u, d, p):
    fr.floor_c = GRY; fr.floor_k = .4; fr.cone = (170, 180, 195); fr.cone_k = .7
    dd = fr.dl
    day = int(1 + cl(u / max(.5, d * .8)) * (int(p.get('to', 365)) - 1))
    for i in range(3): draw_fig(dd, pose_stand('down'), CX + (i - 1) * 6, GY, GRY, a=60, fillhead=False)
    draw_fig(dd, pose_stand('phone'), CX, GY, YEL)
    rrect(dd, (CX - 14, GY - 275, CX + 14, GY - 230), 5, CYA, 4)
    badge(dd, CX, GY + 75, f"{p.get('counter', 'DAY')} {day}", GRY, 1, fs=36)

def flame_dies(fr, u, d, p):
    fr.floor_c = ORA; fr.floor_k = .5
    dd = fr.dl; cx, cy = CX, 1080
    life = 1 - eio((u - d * .35) / (d * .5))
    fl = (math.sin(u * 31) * .08 + math.sin(u * 17) * .06 + 1) * life
    if life > .02:
        def tear(r, h):
            return [(cx + r * math.sin(a) * abs(math.sin(a / 2)) ** 1.3, cy - h * math.cos(a) * .5 + h * .5)
                    for a in (n / 59 * 2 * math.pi for n in range(60))]
        t1 = tear(120 * life, 300 * fl); t2 = tear(55 * life, 150 * fl)
        dd.polygon(t1, fill=dim(ORA, .18) + (210,)); dd.line(t1 + [t1[0]], fill=ORA + (255,), width=8)
        dd.line(t2 + [t2[0]], fill=YEL + (255,), width=6)
    else:
        for i in range(4):
            zt = (u * 1.2 + i * .25) % 1
            dd.ellipse((cx - 10 + zt * 30, cy - zt * 200 - 10, cx + 10 + zt * 30, cy - zt * 200 + 10), outline=GRY + (int(200 * (1 - zt)),), width=4)
    draw_fig(dd, pose_stand('down'), CX - 260, GY, YEL, s=.9)

def system_blocks(fr, u, d, p):
    fr.floor_c = CYA; fr.floor_k = .5
    dd = fr.dl
    for i in range(9):
        r, c = divmod(i, 3)
        tx, ty = CX - 190 + c * 130, 860 + r * 130
        k = back((u - .05 - i * .07) / .3)
        sx, sy = CX + (c - 1) * 600, 1500 + r * 200
        x = sx + (tx - sx) * k; y = sy + (ty - sy) * k
        rrect(dd, (x, y, x + 110, y + 110), 16, CYA, 7, int(255 * cl(k * 3)), fill=dim(CYA, .14) + (200,))
    if u > .7: draw_fig(dd, pose_stand('point'), CX - 330, GY, YEL, s=.85)

def game_hud(fr, u, d, p):
    fr.floor_c = CYA; fr.cone = CYA; fr.cone_k = eo(u / .4) * .8
    dd = fr.dl; k = eo((u - d * .35) / .35)
    if k > 0:
        x0, y0, x1, y1 = CX - 300, 820, CX + 300, GY + 30; L = 60 * k
        for (cx, cy, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            line(dd, [(cx, cy + sy * L), (cx, cy), (cx + sx * L, cy)], CYA, 8, int(255 * k))
        text_c(dd, (x0 + 10, y0 - 40), 'LVL 01', font(MONO, 40), CYA, 255 * k, anchor='lm')
        text_c(dd, (x1 - 10, y0 - 40), 'PLAYER 1', font(MONO, 30), (190, 200, 214), 255 * k, anchor='rm')
        xp_bar(dd, 0.0, GY + 110, int(255 * k))
    bounce = abs(math.sin(u * 6)) * 14 * k
    draw_fig(dd, pose_stand('up' if k > .5 else 'down'), CX, GY - bounce, YEL)

def _cards(dd, u, items, t0, checks):
    for i, (name, xp) in enumerate(items[:3]):
        k = eo((u - t0 - i * .12) / .25)
        if k <= 0: continue
        y = 780 + i * 170; x = CX - 400 + (1 - k) * 500
        on = u > checks[i]
        rrect(dd, (x, y, x + 800, y + 140), 18, CYA, 5, int(255 * k), fill=(10, 18, 30, int(235 * k)))
        dd.rectangle((x + 4, y + 4, x + 14, y + 136), fill=[ORA, CYA, YEL][i] + (int(255 * k),))
        bx, by = x + 50, y + 35
        rrect(dd, (bx, by, bx + 70, by + 70), 10, ORA if on else (90, 100, 120), 6, int(255 * k), fill=(ORA + (255,)) if on else None)
        if on: line(dd, [(bx + 16, by + 36), (bx + 30, by + 52), (bx + 56, by + 20)], (10, 10, 14), 9)
        f = font(F_BOLD, 48 if len(name) < 16 else 40)
        text_c(dd, (x + 150, y + 70), name, f, (130, 140, 156) if on else WHT, 255 * k, anchor='lm')
        text_c(dd, (x + 770, y + 70), xp, font(MONO, 34), ORA, 255 * k, anchor='rm')

DEFAULT_MISSIONS = [['WORKOUT 30 MIN', '+20 XP'], ['READ 20 PAGES', '+10 XP'], ['2H DEEP WORK', '+40 XP']]
def missions(fr, u, d, p):
    fr.floor_c = CYA
    items = p.get('items', DEFAULT_MISSIONS)
    n = len(items[:3]); step = d / (n + .5)
    _cards(fr.dl, u, items, .1, [.6 + i * step * .8 for i in range(n)] if p.get('check', True) else [99] * 3)

def xp_gain(fr, u, d, p):
    fr.floor_c = ORA
    dd = fr.dl
    _cards(dd, u, p.get('items', DEFAULT_MISSIONS), -9, [-1, -1, .15])
    z = (u - .15) / 1.0
    if 0 < z < 1:
        sc = .7 + .3 * back(z / .25)
        text_c(dd, (CX, 1385 - z * 40), p.get('amount', '+40 XP'), font(F_BLACK, int(92 * sc)), ORA, 255 * (1 - cl((z - .6) / .4)))
    xp_bar(dd, .18 + .62 * eo((u - .2) / .9))

def level_up(fr, u, d, p):
    at = p.get('at', min(.25, d * .3))
    lk = eo((u - at) / .15)
    fr.floor_c = YEL; fr.cone = YEL; fr.cone_k = .5 + .5 * lk
    dd = fr.dl
    lvl = p.get('from', '07') if lk < .5 else p.get('to', '08')
    sc = 1 + .25 * (1 - eo((u - at) / .3)) * (lk > 0)
    text_c(dd, (CX, 760), 'LEVEL', font(MONO, 48), CYA)
    text_c(dd, (CX, 890), lvl, font(F_BLACK, int(170 * sc)), ORA)
    e = eo((u - at) / .5); al = int(255 * (1 - cl((u - at - .15) / .6)))
    if lk > 0 and al > 0:
        for i in range(16):
            a = i / 16 * 2 * math.pi; r1, r2 = 130 + 150 * e, 150 + 190 * e
            line(dd, [(CX + math.cos(a) * r1, 890 + math.sin(a) * r1), (CX + math.cos(a) * r2, 890 + math.sin(a) * r2)], YEL, 6, al)
    bounce = abs(math.sin(u * 7)) * 30 * lk
    draw_fig(dd, pose_stand('up' if lk > .5 else 'down'), CX, GY - bounce, YEL)

def stairs(fr, u, d, p):
    lk = eo((u - d * .55) / .2)
    fr.floor_c = mix(CYA, YEL, lk); fr.cone = YEL; fr.cone_k = lk
    dd = fr.dl; n = 6; sw, sh = 110, 70; x0 = CX - 330
    for i in range(n):
        line(dd, [(x0 + i * sw, GY - i * sh), (x0 + i * sw, GY - (i + 1) * sh), (x0 + (i + 1) * sw, GY - (i + 1) * sh)], YEL if i < 5 else ORA, 7, 230)
    pr = cl(u / max(.6, d * .75)); step = pr * n
    xi = x0 - 40 + pr * (n * sw)
    yi = GY - min(n, math.floor(step) + (eio(step % 1) if step < n else 0)) * sh
    draw_fig(dd, pose_stand('walk' if pr < 1 else 'up', walk=u * 9 if pr < 1 else None), xi, yi, YEL, s=.8)
    text_c(dd, (CX - 220, 820), 'LEVEL', font(MONO, 44), CYA)
    text_c(dd, (CX - 220, 930), p.get('from', '07') if lk < .5 else p.get('to', '08'), font(F_BLACK, 150), ORA)

def goal_list(fr, u, d, p):
    items = p.get('items', ['GET SHREDDED', 'MAKE $10K / MONTH', 'WAKE UP AT 5AM', 'READ 50 BOOKS', 'LEARN 3 LANGUAGES', 'START A BUSINESS', 'QUIT SUGAR', 'MEDITATE DAILY'])
    keep = p.get('keep')  # index kept, others fade out
    k = cl(u / max(.5, d * .9))
    if keep is None:
        fr.tint = RED; fr.tint_k = .2 + .5 * k; fr.floor_c = mix(YEL, RED, k)
    else:
        fr.floor_c = CYA
    dd = fr.dl
    step = min(.23, (d * .8) / max(1, len(items)))
    for i, g in enumerate(items[:8]):
        ki = 1.0 if keep is not None else eo((u - .1 - i * step) / .18)
        if ki <= 0: continue
        a = 1.0
        if keep is not None and i != keep:
            a = 1 - cl((u - d * .3 - abs(i - 2) * .06) / .3)
            if a <= 0: continue
        y = 700 + i * 82; x = CX - 330 + (1 - ki) * 60
        col = RED if keep is None else (CYA if i == keep else (150, 156, 168))
        rrect(dd, (x, y, x + 660, y + 66), 12, col, 4, int(255 * ki * a), fill=(12, 14, 22, int(220 * ki * a)))
        rrect(dd, (x + 16, y + 15, x + 52, y + 51), 6, col, 4, int(255 * ki * a))
        name = p.get('keep_as', g) if (keep is not None and i == keep and u > d * .5) else g
        text_c(dd, (x + 76, y + 34), name, font(F_BOLD, 34), WHT, 255 * ki * a, anchor='lm')
    if keep is None:
        draw_fig(dd, pose_stand('up' if (u % .5) < .25 and k > .6 else 'down'), CX + 360 + math.sin(u * 50) * 4 * k, GY, YEL, s=.55)

def domino_hesitate(fr, u, d, p):
    fr.tint = RED; fr.tint_k = .45; fr.floor_c = RED; fr.cone = (190, 196, 210); fr.cone_k = .3
    dd = fr.dl; hs, xs = chain(7, 46, CX - 200)
    draw_chain(dd, hs, xs, -1)
    reach = (math.sin(u * 5) * .5 + .5) * (u < d * .7)
    P = pose_stand('down'); P['re'] = (30, -200); P['rh'] = (55 + 25 * reach, -120 + 30 * reach)
    draw_fig(dd, P, xs[0] - 150, GY, YEL, s=.9)
    if p.get('badge'): badge(dd, xs[0] - 150, GY + 75, p['badge'], RED, eo((u - d * .5) / .2), fs=34)

def domino_push(fr, u, d, p):
    fr.floor_c = CYA; fr.cone = CYA; fr.cone_k = .45
    dd = fr.dl; hs, xs = chain(8, 44, CX - 260, k=1.33)
    at = p.get('at', d * .5)
    draw_chain(dd, hs, xs, -1 if u < at else (u - at) / .17)
    push = eo((u - at + .25) / .25) * (1 - eo((u - at - .2) / .3))
    P = pose_stand('down'); P['re'] = (34, -190); P['rh'] = (60 + 40 * push, -110 + 40 * push)
    draw_fig(dd, P, xs[0] - 150, GY, YEL, s=.9)

def domino_cascade(fr, u, d, p):
    fr.floor_c = YEL; fr.cone = YEL; fr.cone_k = .4
    dd = fr.dl; hs, xs = chain(9, 34, 80, k=1.42, gap=.6)
    at = p.get('at', .2); w = (u - at) / .16 if u < at + 8 * .16 else 8 + (u - at - 8 * .16) / .5
    draw_chain(dd, hs, xs, w, col_fallen=YEL)
    slam = u - at - 1.7
    if 0 < slam < .35: fr.tint = YEL; fr.tint_k = 1.2 * (1 - slam / .35)

# ring (bullet comes back)
RC = (CX + 150, GY - 270); RR = 250
A_IN, A_OUT = math.radians(196), math.radians(164)
def _ring_pt(a): return (RC[0] + RR * math.cos(a), RC[1] + RR * math.sin(a))
def _draw_ring(dd, col=WHT, broken=0.0):
    a0, a1 = A_IN, A_OUT + 2 * math.pi
    if broken <= 0:
        pts = [_ring_pt(a0 + (a1 - a0) * i / 120) for i in range(121)]
        dd.line(pts, fill=col + (255,), width=26, joint='curve'); dd.line(pts, fill=(12, 14, 20, 255), width=12, joint='curve')
        line(dd, [(RC[0], RC[1] + RR + 12), (RC[0], GY)], (160, 170, 186), 8)
        line(dd, [(RC[0] - 60, GY), (RC[0] + 60, GY)], (160, 170, 186), 8)
    else:
        for sg in range(8):
            s0 = a0 + (a1 - a0) * sg / 8; s1 = s0 + (a1 - a0) / 8 * .9; mid = (s0 + s1) / 2
            ox = math.cos(mid) * 260 * broken + (sg - 4) * 20 * broken; oy = math.sin(mid) * 160 * broken + 900 * broken * broken
            pts = [(q[0] + ox, q[1] + oy) for q in (_ring_pt(s0 + (s1 - s0) * i / 12) for i in range(13))]
            dd.line(pts, fill=col + (int(255 * (1 - broken)),), width=26, joint='curve')
FX = CX - 300
def _shooter(dd, hit_k=0.0, x=FX):
    P = pose_stand('down'); P['re'] = (60, -250); P['rh'] = (125, -268)
    draw_fig(dd, P, x - 14 * hit_k, GY, mix(YEL, RED, hit_k))

def ring_shot(fr, u, d, p):
    fr.tint = RED; fr.tint_k = .45; fr.floor_c = RED
    dd = fr.dl; n = int(p.get('bullets', 1)); lap = min(2.6, max(1.0, d * .6))
    _draw_ring(dd)
    hit = 0.0
    for j in range(n):
        t0 = .2 + j * (lap * .45 if n > 1 else 0); k = (u - t0) / lap
        if 0 <= k <= 1:
            q = _ring_pt(A_IN + (A_OUT + 2 * math.pi - A_IN) * k)
            dd.ellipse((q[0] - 15, q[1] - 15, q[0] + 15, q[1] + 15), fill=ORA + (255,))
        elif 1 < k < 1 + .3 / lap:
            hit = max(hit, 1 - (k - 1) * lap / .3)
    _shooter(dd, hit)
    if p.get('label'): badge(dd, FX, GY - 470, p['label'], CYA, eo((u - d * .5) / .2), fs=32)
    fr.tint_k += hit * .8

def ring_break(fr, u, d, p):
    br = eio((u - .3) / .9)
    fr.floor_c = mix(RED, CYA, br); fr.cone = CYA; fr.cone_k = br * .8; fr.tint = RED; fr.tint_k = (1 - br) * .5
    dd = fr.dl
    _draw_ring(dd, mix(WHT, CYA, br), broken=br if u > .3 else 0)
    draw_fig(dd, pose_stand('down' if br < .5 else 'up'), FX + 260 * eio((u - .6) / .8), GY, YEL)

def strike_objects(fr, u, d, p):
    """Left object = what you should do, right = what you do (swap at p['at'] seconds)."""
    at = p.get('at', d * .5); k = eo((u - at) / .15)
    fr.cone = mix(YEL, RED, k); fr.cone_k = .85; fr.floor_c = mix(YEL, RED, k); fr.tint = RED; fr.tint_k = k * .5
    dd = fr.dl; good = p.get('good', 'desk'); bad = p.get('bad', 'phone')
    if good == 'desk': desk(dd, CX + 150, book_on=1 - k * .7)
    elif good == 'gym':
        line(dd, [(CX - 330, GY - 120), (CX - 130, GY - 120)], (190, 198, 212), 8)
        line(dd, [(CX - 310, GY - 120), (CX - 310, GY)], (190, 198, 212), 8); line(dd, [(CX - 150, GY - 120), (CX - 150, GY)], (190, 198, 212), 8)
        icon_dumbbell(dd, CX - 230, GY - 150, mix(WHT, (110, 118, 132), k), .75)
    elif good == 'start': checkered(dd, CX + 120, GY + 4)
    if bad == 'sofa': sofa(dd, CX + 250, GY)
    if k <= 0:
        if good == 'start': draw_fig(dd, pose_stand('walk', walk=u * 10), CX - 260 + u * 60, GY, YEL)
        else: draw_fig(dd, pose_stand('down'), CX - 90 if good == 'desk' else CX + 10, GY, YEL)
    else:
        if bad == 'phone':
            draw_fig(dd, pose_stand('phone'), CX - 90, GY, YEL); phone_glow(dd, CX - 90, GY - 262, k)
        elif bad == 'sofa':
            draw_fig(dd, pose_sit(), CX + 210, GY - 70 - (1 - eo((u - at) / .25)) * 40, YEL, s=.95)
        else:
            draw_fig(dd, pose_slump(), CX - 200, GY, YEL)
            calendar_card(dd, CX + 230, GY - 420, p.get('word', 'MON'), eo((u - at - .4) / .3))

def day_streak(fr, u, d, p):
    fr.floor_c = YEL; fr.cone = YEL; fr.cone_k = .35
    dd = fr.dl; hs, xs = chain(9, 40, CX - 330, k=1.3)
    draw_chain(dd, hs, xs, u / .3, col_fallen=YEL)
    day = 1 + int(cl(u / max(.5, d * .85)) * int(p.get('days', 6)))
    badge(dd, CX, 780, f'DAY {day}', CYA, 1, fs=44)
    text_c(dd, (CX, 860), f'STREAK x{day}', font(MONO, 34), ORA)

def phone_app(fr, u, d, p):
    fr.floor_c = CYA; fr.floor_k = .7
    k = eo((u - .05) / .6); pw, ph = 600, 1180
    x0 = CX - pw // 2; y0 = int(640 + (1 - k) * 900)
    S = neon.APP_STRIP; scale = (pw - 36) / S.size[0]; vis_h = ph - 36
    off = int(cl((u - .6) / max(1.5, d - .8)) * (S.size[1] * scale - vis_h))
    sh = int(vis_h / scale); oy = int(off / scale)
    crop = S.crop((0, oy, S.size[0], min(S.size[1], oy + sh))).resize((pw - 36, vis_h), Image.LANCZOS)
    m = Image.new('L', crop.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, crop.size[0], crop.size[1]), 40, fill=255)
    if y0 < H:
        fr.T.paste(crop, (x0 + 18, y0 + 18), m)
        rrect(fr.dl, (x0, y0, x0 + pw, y0 + ph), 60, CYA, 9, 255)
        line(fr.dl, [(CX - 50, y0 + 40), (CX + 50, y0 + 40)], (30, 34, 44), 14)

def text_badge(fr, u, d, p):
    c = mood(fr, p)
    fr.cone = c; fr.cone_k = .6
    draw_fig(fr.dl, pose_stand(p.get('pose', 'down')), CX, GY, YEL)
    if p.get('text'): badge(fr.dl, CX, GY + 75, p['text'], c, eo((u - .2) / .2), fs=36)


# ---------- axe / target series ----------
def axe2d(d, x, y, ang, s=1.0, a=255, head_only=False):
    """axe with the blade edge at (x, y); ang = direction the blade points (radians, screen coords)."""
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    # handle runs from the head backwards/down: perpendicular to the blade direction
    if not head_only:
        line(d, [P(-40, 0), P(-40, 175)], (214, 160, 98), 13 * s, a)
    head = [P(-62, -12), P(-30, -12), P(-12, -30), P(0, -34), P(4, 0), P(0, 34), P(-12, 30), P(-30, 12), P(-62, 12)]
    d.polygon(head, fill=(70, 76, 88, a), outline=(225, 232, 244, a))
    line(d, [P(0, -34), P(4, 0), P(0, 34)], (245, 248, 255), 5 * s, a)

def target2d(d, x, y, r, a=255, legs=True):
    if legs:
        for dx, ex in ((-.55, -.95), (.55, .95)):
            line(d, [(x + dx * r, y + .55 * r), (x + ex * r, GY)], (150, 104, 60), 12, a)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(18, 12, 8, a), outline=(214, 160, 98, a), width=10)
    for k, c in ((.84, WHT), (.66, RED), (.48, WHT), (.30, RED), (.13, YEL)):
        rr = r * k
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=c + (a,), width=9 if c != YEL else 0, fill=(c + (a,)) if c == YEL else None)

AXE_SPOTS = [(-.06, .02, 2.55), (.1, -.07, 2.7), (.02, .12, 2.45), (-.12, -.1, 2.8), (.14, .1, 2.5)]
def axe_target(fr, u, d, p):
    """Stick figure throwing axes at a target: `hits` axes already stuck, `throw` adds one landing at `at`."""
    mood(fr, p, 'neutral')
    dd = fr.dl
    fx, tx, ty, tr = CX - 300, CX + 220, GY - 330, 150
    target2d(dd, tx, ty, tr)
    hits = int(p.get('hits', 0)); at = p.get('at', .45)
    throw = p.get('throw', True)
    n = hits + (1 if throw and u >= at else 0)
    for i in range(min(n, len(AXE_SPOTS))):
        ox, oy, ang = AXE_SPOTS[i]
        jolt = 0
        if throw and i == n - 1 and u >= at: jolt = math.sin((u - at) * 45) * 10 * math.exp(-(u - at) * 7)
        axe2d(dd, tx + ox * tr, ty + oy * tr, .35 + (ang - 2.6) * .5 + jolt * .02, 1.0)
    # thrower
    t0 = at - .4
    if throw and t0 <= u < at:
        k = (u - t0) / .4
        sx, sy = fx + 60, GY - 380
        ex, ey = tx - tr * .1, ty
        x = sx + (ex - sx) * k; y = sy + (ey - sy) * k - 160 * math.sin(math.pi * k)
        axe2d(dd, x, y, k * 2 * math.pi * 1.25 + .35, .95)
        draw_fig(dd, pose_stand('point'), fx, GY, YEL)
    elif throw and u < t0:
        P = pose_stand('up'); P['re'] = (30, -330); P['rh'] = (10, -400)
        draw_fig(dd, P, fx, GY, YEL)
        axe2d(dd, fx + 10, GY - 430, -.6, .9)
    else:
        draw_fig(dd, pose_stand('point' if throw else 'down'), fx, GY, YEL)
    if n > 0 and throw and 0 <= u - at < .15:
        k = 1 - (u - at) / .15
        for i in range(10):
            a = i / 10 * 2 * math.pi
            line(dd, [(tx + math.cos(a) * 40, ty + math.sin(a) * 40), (tx + math.cos(a) * (60 + 90 * (1 - k)), ty + math.sin(a) * (60 + 90 * (1 - k)))], YEL, 6, int(255 * k))

def stump(fr, u, d, p):
    """An axe in a stump; every impact drives the blade deeper (impacts at `at` + every .45 s)."""
    fr.tint = RED; fr.tint_k = .45; fr.floor_c = RED; fr.floor_k = .5
    dd = fr.dl
    x0, x1, top = CX - 190, CX + 190, GY - 330
    at = p.get('at', .3); hits = int(p.get('hits', 3))
    k = 0.0; jolt = 0
    for i in range(hits):
        ti = at + i * .45
        if u >= ti:
            k += eo((u - ti) / .08) / hits
            if u - ti < .2: jolt = math.sin((u - ti) * 60) * 8 * (1 - (u - ti) / .2)
    depth = 20 + 80 * k
    # stump body
    dd.rectangle((x0, top, x1, GY), fill=(48, 30, 16, 255))
    line(dd, [(x0, top), (x0, GY)], (214, 160, 98), 9); line(dd, [(x1, top), (x1, GY)], (214, 160, 98), 9)
    for i in range(1, 5):
        xx = x0 + (x1 - x0) * i / 5
        line(dd, [(xx, top + 40), (xx + (8 if i % 2 else -6), GY - 10)], (120, 80, 44), 4, 200)
    dd.ellipse((x0, top - 55, x1, top + 55), fill=(170, 118, 66, 255), outline=(230, 176, 110, 255), width=8)
    for rr in (.75, .5, .25):
        dd.ellipse((CX - 190 * rr, top - 55 * rr, CX + 190 * rr, top + 55 * rr), outline=(120, 80, 44, 255), width=4)
    # cracks grow with depth
    for i, (ang, ln) in enumerate(((-.2, 1.0), (3.4, .8), (1.3, .6))):
        L = 40 + 120 * k * ln
        line(dd, [(CX, top), (CX + math.cos(ang) * L, top + math.sin(ang) * L * .3 + (60 * k if i == 2 else 0))], (30, 16, 8), 5, 255)
    # axe: blade pointing down into the wood, handle sticking out to the left
    axe2d(dd, CX + jolt, top + depth, math.pi / 2, 1.25, head_only=False)
    if jolt:
        for i in range(8):
            a = math.pi + i / 7 * math.pi
            line(dd, [(CX + math.cos(a) * 60, top + math.sin(a) * 30), (CX + math.cos(a) * 140, top + math.sin(a) * 80)], RED, 6, 200)

def crowd_pct(fr, u, d, p):
    """A 10x10 crowd; at `at` everyone but `pct` % fades out."""
    fr.floor_k = 0
    dd = fr.dl
    pct = int(p.get('pct', 19)); at = p.get('at', d * .6)
    import random
    rnd = random.Random(19); keep = set(rnd.sample(range(100), pct))
    k = eo((u - at) / .5)
    for i in range(100):
        r, c = divmod(i, 10)
        x = CX - 4.5 * 92 + c * 92; y = 780 + r * 100
        ap = eo((u - (r * .04 + c * .01)) / .25)
        if ap <= 0: continue
        if i in keep:
            col = YEL; a = 255 * ap
        else:
            col = mix(WHT, (70, 74, 84), k); a = 255 * ap * (1 - .65 * k)
        draw_fig(dd, pose_stand('up' if (i in keep and k > .5) else 'down'), x, y + 80 - (abs(math.sin(u * 6 + i)) * 10 * k if i in keep else 0), col, s=.22, w=10, a=int(a), head_r=34)
    src = p.get('source')
    if src: text_c(fr.dt, (CX, 1830), src, font(MONO, 24), (150, 156, 168), 255 * eo((u - at) / .4))

def year_targets(fr, u, d, p):
    """One target per year, each with the axe stuck in the very same spot."""
    fr.floor_k = .3
    dd = fr.dl
    years = p.get('years', ['2023', '2024', '2025', '2026'])
    pos = [(CX - 190, 880), (CX + 190, 880), (CX - 190, 1260), (CX + 190, 1260)]
    for i, yr in enumerate(years[:4]):
        a = eo((u - .15 - i * .28) / .2)
        if a <= 0: continue
        x, y = pos[i]; sc = 1 + .2 * (1 - eo((u - .15 - i * .28) / .25))
        target2d(dd, x, y, 120 * sc, int(255 * a), legs=False)
        axe2d(dd, x + 6, y + 4, .35, .7 * sc, int(255 * a))
        text_c(dd, (x, y + 175), yr, font(F_BLACK, 56), WHT if i < 3 else RED, 255 * a)

PRESETS = {f.__name__: f for f in [spotlight, neon_sign, dreamer, couch_promise, calendar_flip, screen_time, standing_still,
                                   flame_dies, system_blocks, game_hud, missions, xp_gain, level_up, stairs, goal_list,
                                   domino_hesitate, domino_push, domino_cascade, ring_shot, ring_break, strike_objects,
                                   day_streak, phone_app, text_badge, axe_target, stump, crowd_pct, year_targets]}

from axe3d import axe3d
RAW = {'axe3d': axe3d}
