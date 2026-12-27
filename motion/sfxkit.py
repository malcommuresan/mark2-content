"""Ready-made cues on top of sfxlib (all synthesised). usage: k = Kit(__file__, sys.argv); k.p(time, sound, gain, pan); k.save()"""
import json, os
from sfxlib import *
def step(k=1.): t=T(.15); return (lp(noise(.15),1700)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6)*k
def grass(): t=T(.14); return (noise(.14)-lp(noise(.14),1800))*np.exp(-t*30)*.6+np.sin(2*np.pi*80*t)*np.exp(-t*36)*.6
def thud(f=70,d=.45): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*11)*1.1+lp(noise(d),900)*np.exp(-t*24)*1.3
def stone(d=.5): t=T(d); return lp(noise(d),1500)*np.exp(-t*12)*1.5+clank(180,d)[:len(t)]*.35+np.sin(2*np.pi*62*t)*np.exp(-t*14)
def links(d=.4,n=9): x=np.zeros(int(SR*d)+4000); [x.__setitem__(slice(a,a+len(q)),x[a:a+len(q)]+q) for a,q in ((int(SR*d*R.random()),ding(1500+2300*R.random(),.09,46)*(.3+.6*R.random())) for _ in range(n))]; return x
def crash(d=1.6,n=60,f=5200): 
    x=lp(noise(d),f)*np.exp(-T(d)*5)*1.2+lp(noise(d),500)*np.exp(-T(d)*9)
    for _ in range(n): a=int(SR*(d-.35)*R.random()**2.1); q=ding(1500+3800*R.random(),.26,14+22*R.random())*(.3+.6*R.random()); q=q[:len(x)-a]; x[a:a+len(q)]+=q*.6
    return x*.62
def rumble(d,f=160): t=T(d); return lp(noise(d),f)*3*(.7+.3*np.sin(2*np.pi*9*t))*np.minimum(1,np.minimum(t/.2,(d-t)/.3))
def ha(f=230,d=.13): t=T(d); return lp(np.sign(np.sin(2*np.pi*f*t*(1-.25*t/d))),1500)*np.sin(np.pi*t/d)*.6+lp(noise(d),1800)*np.sin(np.pi*t/d)*.4
def hinge(d=1.): t=T(d); f=210+120*np.sin(2*np.pi*1.1*t)+260*(t/d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2300)*np.sin(np.pi*t/d)**.7*(.6+.4*np.sin(2*np.pi*27*t))*.42
def squeak(d=.12,f=1900): t=T(d); return np.sin(2*np.pi*(f*t+2600*t*t))*np.sin(np.pi*t/d)*.5
def siren(d,r=1.05): t=T(d); f=620+340*np.sin(2*np.pi*r*t-1.2); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2600)*np.minimum(1,np.minimum(t/.05,(d-t)/.5))*.5
def slip(d=.32,a=500,b=1500): t=T(d); return np.sin(2*np.pi*(a*t+b*t*t))*np.sin(np.pi*t/d)*.7
def fall(d=.9,a=1300,b=300): t=T(d); return np.sin(2*np.pi*(a*t-(a-b)*t*t/(2*d)))*np.sin(np.pi*t/d)**.5*.45
def heart(): t=T(.32); return np.sin(2*np.pi*56*t)*(np.exp(-t*22)+.8*np.exp(-np.abs(t-.16)*34)*(t>.12))
def breath(d=.45): t=T(d); return (lp(noise(d),1700)-lp(noise(d),500))*np.sin(np.pi*t/d)**2
def gasp(d=.4): t=T(d); return (lp(noise(d),2600)-lp(noise(d),700))*np.sin(np.pi*(t/d)**.6)**2
def coin(f=2300): t=T(.35); return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t))*np.exp(-t*15)*.5
def cheer(d=1.6): t=T(d); x=(lp(noise(d),2400)-lp(noise(d),600))*np.sin(np.pi*(t/d)**.5)**1.2; return x*(1+.4*np.sin(2*np.pi*11*t))
def wind(d,a=700,b=180): t=T(d); return (lp(noise(d),a)-lp(noise(d),b))*(.6+.4*np.sin(2*np.pi*.23*t))
def scratch(d=.22): t=T(d); return (noise(d)-lp(noise(d),3400))*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*46*t))*.7
def chord(fs,d=2.2,k=2.): return sum(ding(f,d,k) for f in fs)
class Kit:
    def __init__(s, file, argv): s.H=os.path.dirname(os.path.abspath(file)); s.out=argv[1]; s.D=float(argv[2]); s.w=[x['s'] for x in json.load(open(s.H+'/words.json'))]; s.m=Mix(s.D); s.p=s.m.put
    def W(s,i,o=0.): return s.w[i]+o
    def bed(s,x,g,parts=None):   # a background sound, only during the given (start, end) parts
        t=T(s.D)[:len(x)]; a=np.ones(len(x))
        if parts: a=np.zeros(len(x)); [np.maximum(a,np.clip((t-q)/.3,0,1)*np.clip((r-t)/.3,0,1),out=a) for q,r in parts]
        s.p(0,x[:len(a)]*a,g)
    def steps(s,a,b,per,g=.35,f=step): [s.p(a+i*per,f(),g,(-1)**i*.12) for i in range(int(max(0,(b-a)/per)))]
    def whip(s,t,g=.5,d=.6,hi=2800): s.p(t,whoosh(d,hi),g)
    def hit(s,t,k=1.): s.p(t,boom(1.1,46),.8*k); s.p(t,thud(),.5*k)
    def laugh(s,a,b,g=.32): [s.p(a+i*.11+.03*R.random(),ha([230,310,190][i%3]*(1+.1*R.random())),g,[-.5,.5,.1][i%3]) for i in range(int((b-a)/.11))]
    def sparkle(s,t,fs=(523,659,784,1046),g=.09,gap=.06): [s.p(t+i*gap,ding(f,2.,2.),g) for i,f in enumerate(fs)]
    def card(s,t,i=0): s.p(t,clank(760,.3),.35); s.p(t+.02,ding(1318+150*i,.6,7),.17)
    def level(s,t): s.p(t,boom(.9,54),.6); [s.p(t+i*.06,ding(q,1.,4),.12) for i,q in enumerate((1046,1318,1568,2093))]
    def mark2(s,q): 
        s.p(q-.8,riser(.8),.26); s.p(q,boom(1.6,42),.8); [s.p(q+i*.04,ding(f,2.4,1.8),.07) for i,f in enumerate((523,784,1046,1568))]
        [s.p(q+.05+.05*i+.03*R.random(),lp(noise(.05),3200)*np.exp(-T(.05)*90),.35*(1-i/34),R.random()-.5) for i in range(30)]
    def save(s): s.m.save(s.out)
