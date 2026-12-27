import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def murmur(d): t=T(d); return (lp(noise(d),620)-lp(noise(d),180))*(1+.5*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*.7*t))
def tock(f=1700): t=T(.09); return np.sin(2*np.pi*f*t)*np.exp(-t*80)+.6*noise(.09)*np.exp(-t*240)+.5*np.sin(2*np.pi*f*.31*t)*np.exp(-t*50)
def bong(f=131,d=3.): t=T(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*q) for m,a,q in ((1,.9,1.1),(2.01,.6,1.6),(2.74,.4,2.2),(4.1,.25,3.4),(5.4,.15,5)))+.4*clank(f*4,.4).__add__(0)[0]*0
def cuckoo(): x=np.zeros(int(SR*.62)); [x.__setitem__(slice(i,i+len(q)),x[i:i+len(q)]+q) for i,q in ((0,np.sin(2*np.pi*784*T(.2))*np.sin(np.pi*T(.2)/.2)),(int(SR*.27),np.sin(2*np.pi*622*T(.3))*np.sin(np.pi*T(.3)/.3)))]; return x*.7
def fizz(d=.8): t=T(d); return (noise(d)-lp(noise(d),5000))*np.exp(-t*3)*.5
def grind(d=.5,f=150): t=T(d); return (lp(np.sign(np.sin(2*np.pi*(f*t+14*np.sin(2*np.pi*7*t)))),900)*.7+lp(noise(d),1500)*.9)*(.6+.4*np.sign(np.sin(2*np.pi*19*t)))*np.sin(np.pi*t/d)**.6
def strain(d=.5): t=T(d); return lp(np.sign(np.sin(2*np.pi*(115*t+25*t*t))),700)*np.sin(np.pi*t/d)*.5
def blower(d=.7): t=T(d); return lp(np.sign(np.sin(2*np.pi*(370*t-90*t*t))),1900)*np.sin(np.pi*(t/d)**.5)*.4
def fwork(t0,g=.5,pan=0.): p(t0-.3,slip(.3,700,1500),.08,pan); p(t0,boom(.8,60),.6*g,pan); p(t0+.02,lp(noise(1.),2600)*np.exp(-T(1.)*5)*1.3,g,pan); [p(t0+.15+.7*R.random(),tick(2400+1500*R.random()),.12*g,pan) for _ in range(22)]
def gears(a,b,g=.3,per=.125): [p(x,clank(380+110*(i%3),.07),g,(-1)**i*.3) for i,x in enumerate(np.arange(a,b,per))]; p(a,rumble(max(.5,b-a),190),g*.7)
out=[(-1,W(31,-.2)),(W(42,-.2),W(56,-.1)),(W(111,-.2),k.D)]; k.bed(murmur(k.D),.15,out); k.bed(wind(k.D,900,240),.18,out); k.bed(rumble(k.D,130),.22,[(W(56),W(111,-.3))])
# hook
p(.0,bong(131),.55); [p(x,tock(1700-250*(i%2)),.35) for i,x in enumerate(np.arange(.5,W(7,.4),.5))]; fwork(.85,.4,-.4); f=W(5); p(f-.4,riser(.4),.4); p(f,boom(1.5,40),1.); p(f,bong(98),.5); p(f+.05,fall(.8,900,250),.22)
a=W(8,-.2); k.whip(a,.4); p(W(11),pop(520),.45); p(W(11,.12),squeak(.1,1500),.2); p(W(13),ding(2350,1.1,5),.2); p(W(13,.05),fizz(),.5); p(W(13,-.05),pop(300),.3); p(W(14),whoosh(.7,1500),.35)
b=W(19,-.2); k.whip(b,.45); [p(x,tock(1700-250*(i%2)),.5+.05*i) for i,x in enumerate(np.arange(W(19),W(25),.3))]; p(W(20),riser(W(24)-W(20)),.4); p(W(24),boom(.9,50),.5); p(W(25,.2),whoosh(.4,2200),.35); k.sparkle(W(29),(659,784,988,1318),.11); p(W(29),chord((523,659,784)),.08)
# last year
c=W(31,-.25); k.whip(c,.4,.45); [p(c+.35+i*.045,tock(1300+30*i),.22) for i in range(22)]; p(W(33),tock(900),.6); p(W(35),pop(420),.4); s=W(37,-.2); k.whip(s,.5,.6,1700); [p(s+.35+i*.33,scratch(.16),.35) for i in range(4)]; p(W(37),blower(.8),.35); p(W(41),boom(.9,46),.5); p(W(41),ding(196,1.3,2.8),.14)
# machine
m=W(42,-.2); k.whip(m,.45,.75); u=W(47,-.2); p(u,whoosh(.5,1600),.4); gears(u+.2,W(48,.2),.2); p(W(47),boom(1.,46),.5); p(W(48,-.1),whoosh(.5,1800),.4); p(W(51),hinge(.5),.25); p(W(52),thud(60),.4)
d=W(53,-.15); k.whip(d,.35,.4); k.steps(d+.05,d+.45,.13,.5); p(d+.1,fizz(.3),.2); p(d+.45,crash(.4,8),.3,-.5); p(d+.4,hinge(.5),.6); p(W(55,.05),clank(230,.6),.7); p(W(55,.1),boom(1.,44),.6)
k0=W(56); [p(k0+i*.28,heart(),.7) for i in range(2)]; l=W(57,-.04); p(l,clank(170,1.2),1.1); p(l,boom(1.3,40),1.); p(l+.25,clank(210,.6),.5); g=W(58,-.1); p(g,whoosh(.4,1800),.35); gears(g+.05,W(78,-.2),.13,.21); p(W(59),boom(.9,48),.4)
[(k.whip(W(i,-.2),.35,.4,1800),p(W(i,.3),clank(q,.4),.5)) for i,q in ((62,300),(66,240),(70,190))]; p(W(65),breath(.7),.5); p(W(69),clank(620,.3),.5); p(W(69,.2),clank(520,.3),.4); p(W(73),boom(1.3,42),.9); p(W(73),clank(150,1.),.8); p(W(77),clank(220,.5),.6)
# push
for i,n in ((78,.35),(82,.5)): x=W(i,.05); p(x,strain(n+.1),.5); p(x,grind(n,130),.6); p(x+n,clank(260,.4),.6); p(x,boom(.7,56),.5)
p(W(80),breath(.5),.4); p(W(84),breath(.5),.4); [p(W(83)+i*.4,heart(),.8) for i in range(3)]; x=W(85,.05); q=W(86); p(x,strain(.8),.6); p(x,grind(q-x,150),1.); p(x,riser(q-x),.6); p(x,rumble(q-x,260),.6); p(q,tock(1200),1.6); p(q,tock(700),1.2); p(q,bong(196),.7); p(q,boom(1.2,44),.8); p(q+.2,cuckoo(),.5); p(q+.25,gasp(.4),.25)
w=W(89,-.05); gears(q+.15,W(92),.16,.17); k.sparkle(W(91),(523,659,784,1046,1318),.12); p(W(91),boom(.9,50),.5)
# missions
m=W(92,-.3); k.whip(m,.5); T0=W(98,.05); gears(m+.3,W(111,-.4),.2,.105)
for i in range(4): t=T0+i*.52; k.card(t,i); p(t,clank(230,.4),.4); [p(t+.12+j*.09,step(.6),.3,-.4) for j in range(3)]
k.level(W(103,.3)); [p(W(104)+i*.04,tock(1400+40*(i%9)),.16) for i in range(26)]; o=W(109); p(o,bong(262,2.),.45); p(o,chord((523,659,784,1046)),.10); [p(W(105)+i*.3,squeak(.08,2700),.07,.3) for i in range(4)]
# before midnight / the same year
h=W(111,-.28); k.whip(h,.5); fwork(h+.3,.35,.4); p(W(112),strain(.5),.35); p(W(112),grind(.5,170),.4); e=W(114,-.22); k.whip(e,.45,.6,1700); p(W(115),ding(2100,1.2,4.5),.22); p(W(115,.05),fizz(.5),.3); y=W(119); p(y-.15,whoosh(.25,3000),.5); p(y+.05,clank(420,.5),.5); p(y,boom(1.5,38),1.); p(y+.1,links(.4,8),.3); p(y+.35,blower(.9),.5); p(W(121),bong(98,2.),.4)
z=W(122,-.28); k.whip(z,.6,.75); k.steps(z+.3,W(126,-.1),.16,.35); n=W(126,-.02); k.mark2(n); [fwork(n+q,.5,g) for q,g in ((.05,-.5),(.33,.5),(.6,-.1),(.95,.5),(1.2,-.5),(1.5,.3),(1.8,-.3))]; p(n+.3,cheer(1.8),.4); p(n+.4,cuckoo(),.3); k.save()
