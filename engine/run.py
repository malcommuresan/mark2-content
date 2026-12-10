"""Render one MARK II video from a job file.

python engine/run.py jobs/<id>.json --audio voice.mp3 --words words.json --out out/<id>.mp4

The job file holds the script split into lines; each line names a scene preset and its caption.
words.json = [{"w": "word", "s": start_sec, "e": end_sec}, ...] from speech recognition, used to
place every line and every big caption exactly where the voice says it.
"""
import sys, os, json, re, math, argparse, subprocess, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import neon
from neon import Frame, caption, font, text_c, line, cl, eo, eio, back, mix, W, H, CX, F_BLACK, F_SEMI, WHT, RED, CYA, YEL, ORA
import scenes

FPS = 30
COLORS = {'white': WHT, 'red': RED, 'cyan': CYA, 'yellow': YEL, 'orange': ORA}

def norm(w):
    return re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'"))

def tokens(text):
    text = re.sub(r'\[[^\]]*\]', ' ', text)  # drop audio tags like [angry]
    return [t for t in (norm(x) for x in text.split()) if t]

def align(lines, words, audio_end):
    """Give every script token a time by matching the script against the recognised words."""
    script = []
    for li, L in enumerate(lines):
        for tok in tokens(L['text']):
            script.append((li, tok))
    rec = [norm(w['w']) for w in words]
    sm = difflib.SequenceMatcher(None, [t for _, t in script], rec, autojunk=False)
    times = [None] * len(script)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            times[a + k] = (words[b + k]['s'], words[b + k]['e'])
    # fill gaps by interpolation
    known = [i for i, t in enumerate(times) if t]
    if not known:
        raise SystemExit('alignment failed: no word matched')
    for i in range(len(times)):
        if times[i] is None:
            prev = max([k for k in known if k < i], default=None); nxt = min([k for k in known if k > i], default=None)
            if prev is None: times[i] = (times[nxt][0], times[nxt][0])
            elif nxt is None: times[i] = (times[prev][1], times[prev][1])
            else:
                f = (i - prev) / (nxt - prev); s = times[prev][1] + (times[nxt][0] - times[prev][1]) * f
                times[i] = (s, s)
    out = []
    for li, L in enumerate(lines):
        idx = [i for i, (l, _) in enumerate(script) if l == li]
        out.append({'start': times[idx[0]][0], 'end': times[idx[-1]][1], 'tok': [(script[i][1], times[i][0]) for i in idx]})
    return out

def word_time(span, word, fallback):
    if not word: return fallback
    want = tokens(word)
    if not want: return fallback
    toks = span['tok']
    for i in range(len(toks)):
        if toks[i][0] == want[0]: return toks[i][1]
    close = difflib.get_close_matches(want[0], [t for t, _ in toks], 1, .6)
    if close:
        for t, s in toks:
            if t == close[0]: return s
    return fallback

# ---------- black screen subtitles ----------
_MF = {}
def mfont(sz):
    if sz not in _MF:
        f = ImageFont.truetype(neon.MONTS, sz)
        try: f.set_variation_by_axes([800])
        except Exception: pass
        _MF[sz] = f
    return _MF[sz]

def textscreen(t, page_spans, hot):
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    nchar = sum(len(tx) for _, tx in page_spans)
    sz = 92 if nchar < 90 else (80 if nchar < 140 else 70)
    f = mfont(sz); x0, maxw, y = 72, 900, 250; lh = int(sz * 1.12); x = x0
    for si, (span, text) in enumerate(page_spans):
        if si > 0: x = x0; y += lh  # each sentence on a new line
        raw = [w for w in re.sub(r'\[[^\]]*\]', ' ', text).split()]
        for wi, word in enumerate(raw):
            t0 = span['tok'][min(wi, len(span['tok']) - 1)][1] if span['tok'] else span['start']
            ww = d.textlength(word, font=f)
            if x > x0 and x + ww > x0 + maxw: x = x0; y += lh
            if t >= t0:
                col = RED if norm(word) in hot else WHT
                a = min(1.0, (t - t0) / .06)
                d.text((x, y), word, font=f, fill=tuple(int(v * a) for v in col))
            x += ww + d.textlength(' ', font=f)
    return np.asarray(im)

# ---------- strike caption (STUDY -> SCROLL) ----------
def strike_caption(fr, u, w1, t2, w2, post=None):
    f1 = font(F_BLACK, 140); k1 = eo(u / .14); sc = 1.25 - .25 * back(u / .22)
    struck = u >= t2; y1 = 360; f = font(F_BLACK, 140 * sc)
    text_c(fr.dt, (CX, y1), w1, f, (150, 156, 168) if struck else WHT, 255 * k1)
    if not struck: text_c(fr.dl, (CX, y1), w1, f, WHT, 90 * k1)
    else:
        u2 = u - t2; tw = fr.dt.textlength(w1, font=f1); sx = CX - tw / 2 - 10
        line(fr.dl, [(sx, y1 + 4), (sx + (tw + 20) * eo(u2 / .15), y1 + 4)], RED, 12)
        size = 160; tw2 = fr.dt.textlength(w2, font=font(F_BLACK, size))
        if tw2 > 940: size = int(size * 940 / tw2)
        f2 = font(F_BLACK, size * (1.3 - .3 * back(u2 / .22)))
        text_c(fr.dl, (CX, y1 + 165), w2, f2, RED, 150 * eo(u2 / .12))
        text_c(fr.dt, (CX, y1 + 165), w2, f2, (255, 120, 135), 255 * eo(u2 / .12))
        if post and u2 > .4: text_c(fr.dt, (CX, y1 + 285), post, font(F_SEMI, 52), (210, 214, 222), 255 * eo((u2 - .4) / .15))

def build(job, words, audio_end):
    lines = job['lines']
    spans = align(lines, words, audio_end)
    # scene boundaries: each line starts at its first word (first line at 0), ends at next line start
    segs = []
    for i, L in enumerate(lines):
        s = 0.0 if i == 0 else spans[i]['start'] - .12
        e = (spans[i + 1]['start'] - .12) if i + 1 < len(lines) else audio_end + float(job.get('tail', 1.4))
        segs.append([s, e])
    # merge lines that continue the previous scene
    plan = []
    for i, L in enumerate(lines):
        if L.get('continue') and plan:
            plan[-1]['end'] = segs[i][1]; plan[-1]['lines'].append(i)
        else:
            plan.append({'start': segs[i][0], 'end': segs[i][1], 'lines': [i]})
    return spans, plan

def render_frame(t, job, spans, plan, total, captions=True):
    lines = job['lines']
    for pi, P in enumerate(plan):
        if P['start'] <= t < P['end'] or pi == len(plan) - 1:
            break
    L0 = lines[P['lines'][0]]
    if L0.get('scene') == 'black':
        # black subtitle screen: pages = consecutive black lines (a line with new_page starts a fresh page)
        page = []
        for li in P['lines']:
            if lines[li].get('new_page') and spans[li]['start'] - .1 <= t: page = []
            if spans[li]['start'] - .15 <= t or not page: page.append((spans[li], lines[li]['text']))
        hot = set(norm(w) for li in P['lines'] for w in lines[li].get('hot', []))
        return textscreen(t, page, hot)
    u = t - P['start']; d = P['end'] - P['start']
    params = dict(L0.get('params', {}))
    if L0.get('scene') in scenes.RAW:
        for key in list(params):
            if key.endswith('_word'):
                params[key[:-5]] = word_time(spans[P['lines'][0]], params[key], P['start'] + d * .5) - P['start']
        words = []
        for li in P['lines']:
            raw = re.sub(r'\[[^\]]*\]', ' ', lines[li]['text']).split()
            toks = spans[li]['tok']
            for wi, w in enumerate(raw):
                words.append((toks[min(wi, len(toks) - 1)][1] - P['start'] if toks else 0, w))
        img = scenes.RAW[L0['scene']](u, d, params, words, captions)
        if t > total - .6: img = (img * max(0, (total - t) / .6)).astype(np.uint8)
        return img
    fr = Frame()
    # times given as a word ("at_word") become seconds into the scene
    for key in list(params):
        if key.endswith('_word'):
            params[key[:-5]] = word_time(spans[P['lines'][-1]] if key == 'at_word' and len(P['lines']) > 1 else spans[P['lines'][0]], params[key], P['start'] + d * .5) - P['start']
    scenes.PRESETS[L0['scene']](fr, u, d, params)
    # captions of every line in this scene
    events = []
    for li in P['lines']:
        c = lines[li].get('caption') or {}
        ls = max(0.0, spans[li]['start'] - P['start'])
        if c.get('strike'):
            if not captions: continue
            t2 = word_time(spans[li], c.get('strike_at') or c['strike'][1], spans[li]['start'] + 1) - P['start']
            if u >= ls: strike_caption(fr, u - ls, c['strike'][0], t2 - ls, c['strike'][1], c.get('post'))
            continue
        col = COLORS.get(c.get('color', 'white'), WHT)
        bt = word_time(spans[li], c.get('big_at') or c.get('big'), spans[li]['start']) - P['start']
        if c.get('pre') and bt - ls > .25:
            events.append((ls, c.get('pre'), None, None, col))
        events.append((max(ls, bt - (.12 if c.get('pre') else 0)), c.get('pre'), c.get('big'), c.get('post'), col))
    if events and captions: caption(fr, u, events)
    if pi > 0 and u < .1: fr.fade *= .55 + .45 * (u / .1)
    if t > total - .6: fr.fade *= max(0, (total - t) / .6)
    return fr.render()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('job'); ap.add_argument('--audio', required=True); ap.add_argument('--words', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--cover'); ap.add_argument('--stills', nargs='*', type=float)
    a = ap.parse_args()
    job = json.load(open(a.job)); words = json.load(open(a.words))
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.audio], capture_output=True, text=True).stdout.strip())
    spans, plan = build(job, words, dur)
    total = plan[-1]['end']
    print('scenes:', [(round(p['start'], 2), round(p['end'], 2), job['lines'][p['lines'][0]]['scene']) for p in plan], flush=True)
    if a.stills is not None:
        for t in a.stills:
            Image.fromarray(render_frame(t, job, spans, plan, total)).save(f'/tmp/still_{t:.2f}.jpg', quality=88)
        return
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    tmp = a.out + '.video.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    n = int(round(total * FPS))
    for i in range(n):
        p.stdin.write(render_frame(i / FPS, job, spans, plan, total).tobytes())
        if i % 150 == 0: print(f'frame {i}/{n}', flush=True)
    p.stdin.close()
    if p.wait() != 0: raise SystemExit('encode failed')
    music = job.get('music')
    if music and os.path.exists(music):
        # background bed: looped, pre-levelled well under the voice, ducked while the voice speaks
        off = float(job.get('music_offset', 0)); g = float(job.get('music_gain_db', 0))
        fo = max(total - 1.5, 0)
        fc = (f'[1:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={total},loudnorm=I=-16:TP=-2:LRA=11,asplit=2[v1][v2];'
              f'[2:a]aresample=44100,aformat=channel_layouts=stereo,atrim=duration={total},asetpts=PTS-STARTPTS,'
              f'loudnorm=I=-25:TP=-6:LRA=11,volume={g}dB,afade=t=in:d=0.3,afade=t=out:st={fo}:d=1.5[m0];'
              f'[m0][v1]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=300[m];'
              f'[v2][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', a.audio, '-stream_loop', '-1', '-ss', f'{off}', '-i', music,
               '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{total}', a.out]
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', a.audio, '-filter_complex',
               f'[1:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={total},loudnorm=I=-14:TP=-1.5:LRA=11[a]',
               '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{total}', a.out]
    subprocess.run(cmd, check=True); os.remove(tmp)
    if a.cover:
        make_cover(job, spans, plan, total, a.cover)
    print('done', a.out, round(total, 2), flush=True)

def make_cover(job, spans, plan, total, path):
    # background: the first non-black scene, a moment after its big caption
    t = None
    for P in plan:
        if job['lines'][P['lines'][0]].get('scene') != 'black':
            t = min(P['end'] - .05, P['start'] + 1.2); break
    bg = Image.fromarray(render_frame(t or 1.0, job, spans, plan, total, captions=False)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for yy in range(0, 1000, 4):
        d.rectangle((0, yy, W, yy + 4), fill=(0, 0, 0, int(170 * min(1, (1000 - yy) / 350))))
    title = job.get('cover', {}).get('title', ['', '', ''])
    f1 = ImageFont.truetype(neon.F_BLACK, 130); y = 330
    for i, row in enumerate(title):
        if not row: continue
        col = YEL if i == len(title) - 1 else WHT
        size = 130 if i != len(title) - 1 else 170
        fs = ImageFont.truetype(neon.F_BLACK, size)
        while d.textlength(row, font=fs) > 980: size -= 6; fs = ImageFont.truetype(neon.F_BLACK, size)
        d.text((W / 2, y), row, font=fs, fill=col, anchor='mm', stroke_width=12, stroke_fill=(0, 0, 0)); y += size * 1.05
    bg.alpha_composite(ov); bg.convert('RGB').save(path, quality=92)

if __name__ == '__main__':
    main()
