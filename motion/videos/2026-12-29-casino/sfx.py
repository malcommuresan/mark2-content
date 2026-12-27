import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def chips(d=.4,n=9): x=np.zeros(int(SR*d)+4000); [x.__setitem__(slice(a,a+len(q)),x[a:a+len(q)]+q) for a,q in ((int(SR*d*R.random()),(ding(2500+1500*R.random(),.06,70)+.5*noise(.06)*np.exp(-T(.06)*160))*(.3+.5*R.random())) for _ in range(n))]; return x
def gulp(): t=T(.32); return np.sin(2*np.pi*(260*t-380*t*t))*np.sin(np.pi*t/.32)*.9+lp(noise(.32),500)*np.exp(-T(.32)*12)
def crunch(): t=T(.3); return lp(noise(.3),2600)*(np.exp(-t*30)+.8*np.exp(-abs(t-.12)*50))
def boing(d=.45): t=T(d); return np.sin(2*np.pi*(180*t+26*np.sin(2*np.pi*11*t)*np.exp(-t*4)))*np.exp(-t*6)*.8
def jingle(t0,g=.05): [p(t0+i*.11,ding(f,.4,9),g,(-1)**i*.4) for i,f in enumerate((1046,1318,1568,1318,1760,1568))]
def murmur(d): t=T(d); return (lp(noise(d),620)-lp(noise(d),180))*(1+.5*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*.7*t))
def burp(): t=T(.6); return lp(np.sign(np.sin(2*np.pi*(72*t+5*np.sin(2*np.pi*13*t)))),700)*np.sin(np.pi*(t/.6)**.6)*.9
def rip(): t=T(.4); return (noise(.4)-lp(noise(.4),2400))*(.5+.5*np.sign(np.sin(2*np.pi*70*t)))*np.sin(np.pi*t/.4)*.9
inn=[(-1,W(91,.2)),(W(112,-.3),W(123,-.2))]; k.bed(murmur(k.D),.16,inn); [jingle(q,.035) for q in (.4,2.6,6.1,9.2,13.,19.1,20.6,42.2)]
# hook
p(0,chips(.5,10),.4); [(p(.05+i*.92,whoosh(.4,2600),.2),p(.72+i*.92,chips(.12,4),.4)) for i in range(2)]; d=W(4,-.1); k.whip(d,.4); f=W(8); p(f-.35,riser(.35),.35); p(f,boom(1.4,42),1.); [p(f+i*.05,ding(2093+300*i,.5,8),.09) for i in range(5)]; p(f+.05,clank(420,.4),.4)
# monday
a=W(10,-.2); k.whip(a); p(W(14),coin(),.4); p(W(16),chips(.2,5),.5); g=W(21); p(g-.25,scratch(.25),.4); p(g,gulp(),1.); p(g+.02,crunch(),.5); p(g,boom(.8,54),.6)
b=W(22,-.15); k.whip(b,.35); p(W(25),chips(.6,22),.8); p(W(25),scratch(.5),.35); p(W(28),riser(W(30)-W(28)-.2),.3); g=W(30); p(g-.28,whoosh(.35,3800),.6); [p(g-.2+i*.07,chips(.12,6),.5) for i in range(4)]; p(g,gulp(),1.); p(g,crunch(),.8); p(g,boom(1.2,42),1.)
c=W(31,-.25); k.whip(c,.5,.6,1800); p(W(34),ding(2637,1.,5),.16); p(W(34),squeak(.12,1200),.1); p(W(38),boom(.9,50),.6); p(W(38),pop(260),.5); [p(q+i*.05,tick(1500+40*i),.12) for q in (W(35),W(39)) for i in range(7)]; [p(W(41)+i*.09,ding(x,1.2,4),.09) for i,x in enumerate((784,988,1318))]
e=W(44,-.2); k.whip(e,.35,.5); p(e+.1,scratch(.35),.2); p(W(45),ding(1760,1.,5),.14); p(W(45,.1),pop(520),.3); q=W(46,-.15); p(q,whoosh(.4,1400),.35); p(q+.2,boing(),.5); p(q+.5,clank(1300,.12),.3); p(q+.62,clank(1300,.12),.3)
n=W(48,-.15); k.whip(n,.5,.7); [p(n+.6+i*.5,tick(600),.0) for i in range(2)]; p(W(48),boom(.8,54),.4); p(W(56),riser(.4),.2); [p(W(57)+i*.1,ding(294,1.,4),.12) for i in range(3)]
z=W(58,-.25); k.whip(z,.45,.6,2000); [p(W(63,.0)+i*.13,coin(1800+150*i),.35) for i in range(5)]; h=W(65,-.1); p(h,rumble(1.8,170),.5); p(h,ding(220,2.4,1.4),.16); [p(h+i*.62,heart(),1.) for i in range(4)]; p(W(72),boom(1.2,38),.7)
# stand up
s=W(74,-.1); p(s,hinge(.45),.5); u=W(76); p(u,rip(),1.); p(u,boom(1.2,46),1.); p(u+.05,crash(.5,8,2400),.3); p(u+.12,step(1.6),.8); p(W(77),whoosh(.3,1500),.3); [p(W(78)+i*.09,scratch(.07),.4) for i in range(3)]
for i in (80,83): x=W(i); p(x-.08,whoosh(.2,4400),.6); p(x,(noise(.12)*np.exp(-T(.12)*50)+np.sin(2*np.pi*180*T(.12))*np.exp(-T(.12)*30)),.9); p(x,boom(.8,54),.7); p(x+.06,gasp(.35),.3)
p(W(81),lp(noise(.4),1200)*np.sin(np.pi*T(.4)/.4),.3)
x=W(84,.02); p(x-.2,riser(.2),.4); p(x,hinge(.3),.4); p(x,boom(1.6,38),1.1); p(x+.02,whoosh(.7,3600),.8); p(x+.1,chips(1.3,60),1.); p(x+.35,crash(1.5,40,3400),.9); p(x+.4,boom(1.,44),.7); [p(x+.2+i*.17,clank(200+90*i,.2),.25) for i in range(4)]; v=W(87,-.1); [p(v+.1+i*.06,coin(1700+110*i),.3) for i in range(12)]; k.sparkle(v+.4,(523,659,784,1046,1318),.11)
# missions
m=W(91,-.3); k.steps(m,m+.8,.16,.45); p(m+.45,hinge(.4),.3); p(m+.6,whoosh(.6,2800),.5); [p(m+.8+i*.4,squeak(.08,2700),.06,R.random()-.5) for i in range(12)]; T0=W(97,.02)
for i in range(4): t=T0+i*.5; p(t-.26,whoosh(.2,3000),.25); p(t,coin(2100+150*i),.5); k.card(t,i); k.steps(t+.14,t+.42,.13,.35)
k.level(W(102,.15)); l=W(103,-.05)+.8; p(l,clank(300,.4),.6); [p(l+i*.06,tick(1100+40*(i%5)),.3) for i in range(int((W(111)-l)/.06))]; y=W(111); [p(y-.28+i*.14,clank(700,.2),.5) for i in range(3)]; p(y,siren(1.,2.4),.12); k.sparkle(y,(1046,1318,1568,2093),.14); [p(y+.05+i*.045,coin(1700+700*R.random()),.28,R.random()-.5) for i in range(26)]; p(y,boom(1.,50),.6)
# or stay
o=W(112,-.25); k.whip(o,.5,.75); k.steps(o+.4,W(115,-.2),.24,.45); p(o+.55,pop(480),.35); r=W(115,-.22); k.whip(r,.45,.6,1600); [p(r+.4+i*.2,scratch(.2),.3) for i in range(3)]; b=W(120); p(b,lp(noise(.5),800)*np.sin(np.pi*T(.5)/.5),.4); g=W(122,.12); p(b+.1,fall(.7,900,1800),.2); p(g,gulp(),1.3); p(g,crunch(),1.); p(g,boom(1.5,36),1.1); p(g+.14,burp(),.9)
q=W(123,-.28); k.whip(q,.6,.8); k.steps(q+.3,W(127,-.1),.16,.35); k.mark2(W(127,-.02)); p(W(127,.1),chips(.8,20),.5,.4); k.save()
