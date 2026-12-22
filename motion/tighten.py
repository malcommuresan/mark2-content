"""Shorten the SILENCES of a voice take (sighs, laughs and breaths between words are kept).
usage: tighten.py voice.mp3 words.json out.wav out.words.json [gap=.26] [keep=word-index:gap,...]"""
import sys, json, subprocess, numpy as np
src, wj, out, oj = sys.argv[1:5]; gap = float(sys.argv[5]) if len(sys.argv) > 5 else .26
keep = dict((int(a), float(b)) for a, b in (x.split(':') for x in sys.argv[6].split(','))) if len(sys.argv) > 6 else {}
W = json.load(open(wj)); SR = 44100
pcm = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout, np.int16).reshape(-1,2).astype(np.float32)/32768
H = SR//100; n = len(pcm)//H; rms = np.sqrt((pcm[:n*H].mean(1).reshape(n,H)**2).mean(1)+1e-12); quiet = 20*np.log10(rms) < 20*np.log10(np.percentile(rms,90)) - 24
cuts = []
for i in range(1, len(W)):   # look a little inside the neighbouring words: recognisers place the borders loosely
    a, b = int((W[i-1]['e']-.18)*100), int((W[i]['s']+.12)*100); best = (0, 0); s = None
    for q in range(max(0,a), min(n,b)+1):
        if q < min(n,b) and quiet[q]: s = q if s is None else s
        else:
            if s is not None and q-s > best[1]-best[0]: best = (s, q)
            s = None
    k = keep.get(i, gap); d = (best[1]-best[0])/100 - k
    if d > .05: p = best[0]/100 + k*.5; cuts.append((p, p+d))
F = 220; parts, p = [], 0.
for a, b in cuts + [(len(pcm)/SR, None)]:
    x = pcm[int(p*SR):int(a*SR)].copy(); r = np.linspace(0,1,F)[:,None]
    if len(x) > 2*F: x[:F] *= r; x[-F:] *= r[::-1]
    parts.append(x); p = b
y = np.concatenate(parts); subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i','-',out],input=(np.clip(y,-1,1)*32767).astype('<i2').tobytes(),check=True)
mp = lambda t: t - sum(max(0, min(t,b)-a) for a, b in cuts)
json.dump([{'w':w['w'],'s':round(mp(w['s']),3),'e':round(mp(w['e']),3)} for w in W], open(oj,'w')); print('duration', round(len(y)/SR,2), 'cut', round(sum(b-a for a,b in cuts),2))
