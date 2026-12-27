import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def roar(d=1.,k1=1.): t=T(d); f=92*(1+.5*np.sin(np.pi*t/d))*(1+.03*np.sin(2*np.pi*31*t)); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); return (lp(s,900)*.8+lp(noise(d),1300)*1.3*(.6+.4*np.sin(2*np.pi*43*t)))*np.sin(np.pi*(t/d)**.55)*k1
def scream(d=1.): t=T(d); f=620+520*np.sin(np.pi*(t/d)**.5)+40*np.sin(2*np.pi*37*t); return (lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),3200)*.5+lp(noise(d),3800)*.6)*np.sin(np.pi*(t/d)**.5)
def cluck(): t=T(.09); return lp(np.sign(np.sin(2*np.pi*(700*t+1700*t*t))),2600)*np.sin(np.pi*t/.09)*.5
def drip(): t=T(.16); return np.sin(2*np.pi*(1500*t-2600*t*t))*np.exp(-t*38)
def chirp(): return np.concatenate([squeak(.06,2300),np.zeros(1500),squeak(.07,2600)])
cave=[(-1,W(22,-.3)),(W(46,-.1),W(111,-.3))]; camp=[(W(22,-.3),W(46)),(W(111,-.3),W(124,-.2))]
k.bed(wind(k.D,420,120),.35,cave); k.bed(fire(k.D),.16,camp); k.bed(fire(k.D),.07,[(W(44),W(92,.2))]); [p(q,drip(),.12,.4*(-1)**i) for i,q in enumerate(np.arange(3.6,W(92),1.7)) if not W(22)<q<W(46)]
[p(W(24)+i*.62,(np.sin(2*np.pi*4300*T(.3))*(np.sin(2*np.pi*27*T(.3))>0)*np.sin(np.pi*T(.3)/.3)),.05,.5) for i in range(9)]
# hook
k.steps(.02,3.6,.2,.5); p(0,roar(1.1),.6); p(1.25,roar(.9),.35); f=W(8); p(f-.35,riser(.35),.4); p(f,boom(1.4,40),1.); p(f,crash(.7,10,2400),.35); [p(.3+i*.55,gasp(.3),.15) for i in range(4)]
a=W(9,-.2); k.whip(a); p(W(12),boom(1.3,36),.9); p(W(12),rumble(1.,200),.4); q=W(13); p(q-.15,whoosh(.4,3200),.5); p(q+.1,roar(.8),.6); [p(q+.3+i*.12,clank(900+90*i,.1),.12) for i in range(4)]; d=W(15,-.15); k.whip(d,.6,.8,3400); k.sparkle(d+.5,(659,784,1046,1318),.10)
# camp
c=W(22,-.25); k.whip(c,.5,.8); [p(W(29,-.1)+i*.29,scratch(.24),.5,-.2) for i in range(4)]; p(W(31,.3),ding(2637,1.2,4),.14); [p(W(33)+i*.17,scratch(.13),.16,.2) for i in range(6)]; p(W(35),ding(2093,1.2,4),.16); p(W(35,.12),ding(3136,1.,5),.10); p(W(36),whoosh(.7,1200),.35); p(W(37),cluck(),.25); p(W(38),wind(.9,900,200)*np.sin(np.pi*T(.9)/.9),.4,.5)
e=W(40,-.1); p(e,boom(1.2,46),.9); p(e+.05,step(1.4),.6); p(W(41,.05),whoosh(.4,2600),.4); p(W(44),lp(noise(.7),1800)*np.exp(-T(.7)*4)*1.4,.6); [p(W(44,.2)+i*.13,cluck(),.2,.3) for i in range(3)]
w=W(45); k.steps(w,W(47,.2),.24,.5); p(W(47),stone(.4),.6)
r=W(49,-.05); p(r,roar(1.0),1.15); p(r,boom(1.2,40),.7); p(r,rumble(1.,260),.5); p(r+.05,whoosh(.7,2000),.4); k.steps(W(50),W(52),.21,.5); s=W(53,-.05); p(s,scream(1.05),.6); p(s,roar(1.1),.7); p(s,boom(1.2,44),.7); p(s,rumble(1.,300),.4); [p(s+.1+i*.15,cluck(),.22,-.3) for i in range(5)]
[p(W(54)+i*.4,heart(),.7) for i in range(4)]; p(W(57),fall(.9,500,220),.3); k.steps(W(58),W(64,.4),.24,.45); p(W(64),fall(1.,760,340),.32); p(W(64),ding(784,1.2,3),.12)
[p(W(65)+i*.055,clank(420+60*(i%3),.05),.22) for i in range(12)]; [p(x,step(1.6),.7) for x in (W(67,.2),W(70))]; k.steps(W(67,.35),W(68),.22,.5); g=W(69); t=T(.5); p(g,lp(np.sign(np.sin(2*np.pi*(70*t+30*np.sin(2*np.pi*9*t)))),500)*np.sin(np.pi*t/.5)*.8,.6); k.steps(W(70,.12),W(72,.4),.2,.5)
# reveal
h=W(73,-.12); p(h-.5,whoosh(.55,1600),.4); p(h,riser(W(86)-h),.5); [p(W(74)+i*.62,heart(),.8) for i in range(5)]; x=W(86); p(x,squeak(.25,1500),.4); p(x+.02,chirp(),.35); p(x,pop(420),.5); p(x+.55,slip(.2,900,2400),.12); p(W(88),clank(620,.4),.35); p(W(89),ding(1318,1.,4),.14); p(W(89,.4),chirp(),.2)
# missions
m=W(92,-.3); k.whip(m); T0=W(98,.1)
for i in range(4): t=T0+i*.52; k.card(t,i); p(t,lp(noise(.5),1500)*np.exp(-T(.5)*8),.7); p(t,[roar(.35,.6),roar(.3,.5),scream(.25)*.5,chirp()][i],.5); (i<3) and k.steps(t+.12,t+.45,.12,.35)
k.level(W(103,.2)); z=W(107,.2); p(z,whoosh(.5,3000),.4); k.sparkle(z+.1,(523,659,784,1046,1318,1568),.12); p(W(110),chord((523,784,1046)),.10)
# or hide
i0=W(111,-.25); k.whip(i0,.55,.8); p(i0+.4,pop(560),.35); p(W(113),cluck(),.25); o=W(114,-.22); k.whip(o,.5,.7,1800); [p(W(115)+i*.24,scratch(.06),.2,.3) for i in range(6)]; [p(W(115)+i*.05,clank(500,.04),.10) for i in range(24)]; v=W(122); p(v,chirp(),.5); p(v,boom(1.2,42),1.); p(v+.08,scream(.8),.35); p(v+.1,gasp(.4),.4); p(v,pop(300),.6)
n=W(124,-.28); k.whip(n,.6,.85); k.steps(n+.3,W(128,-.1),.16,.35,grass); k.mark2(W(128,-.02)); p(W(128,.5),chirp(),.3); [p(W(128,.3)+j*.2,cluck(),.18,.4) for j in range(4)]; k.save()
