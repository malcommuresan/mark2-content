import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def step(k=1.): t=T(.13); return (lp(noise(.13),1500)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6)*k
def crunch(d=.35): t=T(d); return lp(noise(d),2600)*np.exp(-t*11)
def heart(): t=T(.16); return np.sin(2*np.pi*(62*t-60*t*t))*np.exp(-t*20)
def wind(d): t=T(d); return (lp(noise(d),500+350*np.sin(2*np.pi*.23*t))-lp(noise(d),160))*np.minimum(1,np.minimum(t/.6,(d-t)/.8))
def bell(f=196,d=3.): t=T(d); return sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in [(1,1,1.1),(2,.6,1.6),(2.4,.5,2),(3,.35,2.6),(4.5,.2,4)])
def alarm(d=.45): t=T(d); return (np.sin(2*np.pi*2100*t)+.6*np.sin(2*np.pi*2750*t))*(np.sin(2*np.pi*24*t)>0)*.6
def yell(d=.6,f=430): t=T(d); return lp(np.sign(np.sin(2*np.pi*(f*t+55*np.sin(2*np.pi*2.2*t)+5*np.sin(2*np.pi*19*t)))),1900)*np.sin(np.pi*t/d)**.4*.5
def wheeze(d=.35): t=T(d); return lp(noise(d),3200)*np.sin(np.pi*t/d)**2+.12*np.sin(2*np.pi*(900*t+300*t*t))*np.sin(np.pi*t/d)
def snore(d=.8): t=T(d); return lp(noise(d),520)*(1+np.sign(np.sin(2*np.pi*34*t)))*np.sin(np.pi*t/d)**1.5
def glass(d=.9): t=T(d); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k)*(t>o) for f,k,o in [(2400,9,0),(3300,12,.03),(4100,10,.07),(5200,14,.1),(2900,8,.16),(4700,12,.22)])*.3+(noise(d)-lp(noise(d),2500))*np.exp(-t*12)*.8
def bang(): t=T(1.); return lp(noise(1.),1400)*np.exp(-t*7)+.6*(noise(1.)-lp(noise(1.),3000))*np.exp(-t*4)*(R.random(len(t))>.96)
steps=lambda a,b,dt,g=.3: [p(a+i*dt,step(),g*(1 if i%2 else .8),.15*(-1)**i) for i in range(int((b-a)/dt))]
p(0,wind(D),.10)
# hook
p(0,boom(1.2,44),.5); steps(.1,W(4),.2,.22); [p(.05+i*.42,heart(),.55) for i in range(3)]; p(W(4,-.35),riser(.35),.35); p(W(4),boom(1.4,38),1.); p(W(4),whoosh(.7),.5); p(W(4,.5),step(),.9); p(W(4,.5),crunch(),.4); steps(W(4,.6),W(7),.17,.35)
steps(W(7),W(12,-.2),.42,.4); p(W(8),wheeze(.6),.25); p(W(11,-.1),ding(1760,.6,8),.08); [p(W(11)+.1+i*.25,tick(1500),.3) for i in range(3)]
sn=W(12,-.16); p(sn-.1,whoosh(.4),.35); p(sn,alarm(),.16); p(sn+.4,clank(500,.25),.4); p(sn+.7,snore(.7),.35); st=W(15); p(st-.3,whoosh(.4,2000),.25); p(st+.28,step(),1.); p(st+.28,boom(.6,58),.5)
sk=W(18,-.12); steps(sk-.1,sk+.7,.15,.3); p(sk,whoosh(.5),.4); p(sk+.8,crunch(.2),.4); p(sk+.95,pop(700),.25); ro=W(22,-.1); steps(ro-.4,ro,.13,.3); p(ro,whoosh(.6,3600),.55); p(ro+.4,boom(1.,46),.7); p(ro+.4,crunch(),.5)
mi=W(25,-.15); p(mi,whoosh(.5),.35); p(W(26),bell(),.28); p(W(26,.95),bell(),.22); b=W(28,-.05); steps(b-.55,b,.12,.32); p(b,boom(.8,52),.6); [p(b+.1+i*.36,heart(),.75) for i in range(6)]; bl=W(31,.02); p(bl,whoosh(.45,1600),.45); p(bl+.3,crunch(.25),.3); p(bl+.45,ding(1046,1.4,3),.07); p(bl+.55,ding(784,1.4,3),.06)
r=W(35,.06); p(r,boom(1.1,44),.85); p(r,whoosh(.6),.6); steps(r+.1,W(38),.155,.42); steps(r+.18,W(38),.155,.25); [p(W(36)+i*.3,wheeze(.24),.22) for i in range(3)]; j=W(38); p(j-.1,whoosh(.8,3400),.6); p(j,yell(.5,390),.14); p(j+.5,boom(.7,54),.6); p(j+.5,crunch(),.5)
steps(W(40),W(46),.155,.4); steps(W(40,.07),W(46),.155,.28); p(W(43),boom(.6,50),.4); p(W(46,-.15),whoosh(.35),.35); steps(W(46),W(49,-.1),.17,.7); p(W(48),ding(1318,.8,5),.1)
s=W(49,.02); p(s,crunch(.6),.8); p(s,boom(.8,50),.6); p(s+.35,lp(noise(.4),3000)*np.exp(-T(.4)*8),.35); t0=W(51); p(t0,whoosh(.35),.45); p(t0+.1,boom(.7,46),.5); p(t0+.35,wind(.6),.3)
c=W(54,-.06); p(c-.6,riser(.6),.45); p(c,boom(1.4,40),1.); p(c,whoosh(.6),.6); p(c+.05,yell(.9,470),.24); steps(c+.1,W(62),.145,.42); [p(W(55)+i*.62,yell(.45,500+30*i),.17) for i in range(4)]
f=W(62,.02); p(f-.02,pop(300),.4); p(f,glass(),.75); p(f,boom(.9,48),.6); p(f+.15,yell(.5,340),.16); p(f+.55,boom(.9,60),.55); p(f+.6,clank(230,.5),.25)
mm=W(63,.1); p(mm,whoosh(.5),.4); steps(mm+.1,W(76,-.2),.17,.3); c0=W(69,.22); [(p(c0+i*.7,clank(760,.4),.35),p(c0+i*.7+.02,ding(1318+130*i,.6,7),.11)) for i in range(5)]
l=W(74,.06); p(l,boom(.8,58),.4); [p(l+i*.06,ding(q,1.,4),.10) for i,q in enumerate((1046,1318,1568,2093))]; [p(W(77)+i*.42,wheeze(.36),.3,-.4) for i in range(4)]
p(W(81,-.12),whoosh(.4),.4); p(W(81),boom(.9,46),.65); p(W(83),heart(),.7); p(W(84,-.1),whoosh(.5),.5); g0=W(85,.14); p(g0,boom(1.2,36),.7); p(g0,lp(ding(196,1.6,2),900),.5); [p(W(87)+i*.25,whoosh(.2,3800),.22) for i in range(6)]; p(W(89),boom(1.5,36),1.); p(W(89),whoosh(.5),.4)
e=W(91,-.2); p(e,whoosh(.6),.5); steps(e+.2,W(95,-.15),.16,.32); p(W(95,-.8),riser(.8),.22); p(W(95,-.02),boom(1.6,42),.8); [p(W(95)+i*.04,ding(q,2.4,1.8),.06) for i,q in enumerate((523,784,1046,1568))]; [p(W(95)+d,bang(),.28,x) for d,x in ((.1,-.5),(.45,.5),(.85,-.4),(1.2,.5),(1.6,-.5))]
m.save(sys.argv[1])
