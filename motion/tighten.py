"""Shorten the silences of a voice take. usage: tighten.py voice.mp3 words.json out.wav out.words.json [gap=.26] [keep=word-index:gap,...]"""
import sys, json, subprocess
src, wj, out, oj = sys.argv[1:5]; gap = float(sys.argv[5]) if len(sys.argv) > 5 else .26
keep = dict((int(a), float(b)) for a, b in (x.split(':') for x in sys.argv[6].split(','))) if len(sys.argv) > 6 else {}
W = json.load(open(wj)); cuts, shift, new = [], 0., []
for i, w in enumerate(W):
    if i:
        g = w['s'] - W[i-1]['e']; k = keep.get(i, gap)
        if g > k + .06: a = W[i-1]['e'] + k * .62; b = w['s'] - k * .38; cuts.append((a, b)); shift += b - a
    new.append({'w': w['w'], 's': round(w['s'] - shift, 3), 'e': round(w['e'] - shift, 3)})
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
seg, p = [], 0.
for a, b in cuts: seg.append((p, a)); p = b
seg.append((p, dur))
f = ''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={max(0,b-a-.012):.3f}:d=0.012[s{i}];' for i,(a,b) in enumerate(seg)) + ''.join(f'[s{i}]' for i in range(len(seg))) + f'concat=n={len(seg)}:v=0:a=1[a]'
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',f,'-map','[a]','-ar','44100','-ac','2',out],check=True); json.dump(new, open(oj,'w')); print('duration', round(dur - shift, 2))
