"""Synthesised sound effects locked to the picture. usage: sfx.py out.wav"""
import sys, wave, numpy as np
SR=44100; D=33.87; N=int(SR*D); mix=np.zeros((N,2)); R=np.random.default_rng(3)
def put(t,x,g=1.,pan=0.):
    i=int(t*SR); x=x[:max(0,N-i)]; mix[i:i+len(x),0]+=x*g*(1-max(0,pan)); mix[i:i+len(x),1]+=x*g*(1+min(0,pan))
T=lambda d:np.arange(int(SR*d))/SR
def lp(x,f):  # one-pole low-pass, f may be an array
    a=1-np.exp(-2*np.pi*np.broadcast_to(f,x.shape)/SR); y=np.empty_like(x); s=0.
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def boom(d=1.1,f=48): t=T(d); return np.sin(2*np.pi*(f*t+ 60*(1-np.exp(-t*28))/28*2))*np.exp(-t*4.2)+.5*lp(R.normal(size=len(t)),900)*np.exp(-t*26)
def whoosh(d=.45): t=T(d); e=np.sin(np.pi*(t/d)**1.6)**2; n=R.normal(size=len(t)); return (lp(n,300+4200*e)-lp(n,250))*e
def ding(f=1568,d=1.2,k=4): t=T(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k*(1+.5*i)) for i,(m,a) in enumerate([(1,1),(2.76,.45),(5.4,.2)]))
def tick(f=900): t=T(.06); return np.sin(2*np.pi*f*t)*np.exp(-t*90)+.3*R.normal(size=len(t))*np.exp(-t*220)
def riser(d): t=T(d); return (lp(R.normal(size=len(t)),200+3500*(t/d)**3)+.25*np.sin(2*np.pi*(90*t+160*t**2/d)))*(t/d)**2.5
put(1.75,riser(.83),.30); put(2.6,boom(1.4,42),.85)
for t,g in [(3.12,.5),(4.4,.55),(6.3,.6),(7.0,.35),(9.0,.4),(10.68,.45),(15.1,.45),(17.36,.45),(19.9,.5),(22.0,.35),(24.55,.4),(26.65,.5),(27.45,.6)]: put(t,whoosh(.5),g*.55)
put(5.55,ding(2093,1.8,2.6),.16); put(7.96,boom(.7,60),.5); put(9.49,boom(.8,55),.6); put(10.04,lp(R.normal(size=int(.7*SR)),6000)*np.exp(-T(.7)*6),.10)
for i in range(10): put(11.18+i*.06,tick(420+i*18),.16,-.4)
for i in range(19): put(11.88+i*.105,tick(520+i*38),.20,.3)
put(13.93,boom(.6,70),.4); put(13.93,ding(1318,.9),.10)
t=T(1.1); put(16.3,R.normal(size=len(t))*(np.sin(2*np.pi*60*t)>.55)*(R.random(len(t)//441+1).repeat(441)[:len(t)]>.45)*.5,.07)
for i in range(5): put(17.8+i*.085,boom(.3,95),.28,(i-2)*.2)
put(18.97,boom(.8,52),.55)
for q in (19.45,19.8): put(q,tick(1500),.28)
for i in range(3): put(22.2+i*.13,tick(700),.22); put(23.2+i*.17,ding([1046,1318,1568][i],.6,6),.13)
for i,f in enumerate((1046,1318,1568,2093)): put(24.18+i*.045,ding(f,.8,5),.10)
put(26.94,ding(880,1.,4),.08); put(30.35,riser(1.33),.26)
for i in range(6): put(30.7+i*.165,tick(600+i*90),.22)
put(31.7,boom(1.5,42),.85); put(32.02,boom(1.4,50),.6); put(32.02,ding(1046,1.8,2.4),.10)
x=np.tanh(mix*.9); w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32000).astype('<i2').tobytes()); w.close()
