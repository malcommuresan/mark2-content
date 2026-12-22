"""Synthesised sound effects (no samples, no licences)."""
import wave, numpy as np
SR = 44100; R = np.random.default_rng(3); T = lambda d: np.arange(int(SR*d))/SR
class Mix:
    def __init__(s, dur): s.m = np.zeros((int(SR*dur), 2))
    def put(s, t, x, g=1., pan=0.):
        i = int(max(0, t)*SR); x = x[:max(0, len(s.m)-i)]; s.m[i:i+len(x), 0] += x*g*(1-max(0, pan)); s.m[i:i+len(x), 1] += x*g*(1+min(0, pan))
    def save(s, p): w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.tanh(s.m*.9)*32000).astype('<i2').tobytes()); w.close()
def lp(x, f):
    a = 1-np.exp(-2*np.pi*np.broadcast_to(f, x.shape)/SR); y = np.empty_like(x); s = 0.
    for i in range(len(x)): s += a[i]*(x[i]-s); y[i] = s
    return y
noise = lambda d: R.normal(size=int(SR*d))
def boom(d=1.1, f=48): t = T(d); return np.sin(2*np.pi*(f*t+120*(1-np.exp(-t*28))/28))*np.exp(-t*4.2)+.5*lp(noise(d), 900)*np.exp(-t*26)
def whoosh(d=.5, hi=4200): t = T(d); e = np.sin(np.pi*(t/d)**1.5)**2; n = noise(d); return (lp(n, 300+hi*e)-lp(n, 250))*e
def ding(f=1568, d=1.2, k=4): t = T(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k*(1+.5*i)) for i, (m, a) in enumerate([(1, 1), (2.76, .45), (5.4, .2)]))
def clank(f=620, d=.35): t = T(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m, a, k in [(1, .8, 16), (2.32, .6, 24), (3.9, .4, 34), (6.1, .3, 48)])+.4*noise(d)*np.exp(-t*150)
def tick(f=900): t = T(.06); return np.sin(2*np.pi*f*t)*np.exp(-t*90)+.3*noise(.06)[:len(t)]*np.exp(-t*220)
def pop(f=500): t = T(.12); return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*34)
def fire(d): t = T(d); c = (R.random(len(t)) > .9994)*R.normal(size=len(t))*14; return lp(noise(d), 700)*.9+lp(c, 5000)*1.5
def thunder(d=2.4): t = T(d); return lp(noise(d), 260+1500*np.exp(-t*7))*np.exp(-t*1.7)*(1+.6*np.sin(t*23))*3
def cricket(d=.32, f=4300): t = T(d); return np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*27*t) > 0)*np.sin(np.pi*t/d)
def riser(d): t = T(d); return (lp(noise(d), 200+3500*(t/d)**3)+.25*np.sin(2*np.pi*(90*t+160*t**2/d)))*(t/d)**2.5
