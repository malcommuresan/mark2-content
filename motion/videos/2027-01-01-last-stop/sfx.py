import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def clack(): t=T(.16); return clank(190,.16)*.6+np.sin(2*np.pi*88*t)*np.exp(-t*38)
def brake(d=.9): t=T(d); return np.sin(2*np.pi*np.cumsum(2300-900*t/d+60*np.sin(2*np.pi*31*t))/SR)*np.sin(np.pi*t/d)**1.4*.25+(noise(d)-lp(noise(d),3000))*np.sin(np.pi*t/d)*.25
def hiss(d=.5): t=T(d); return (noise(d)-lp(noise(d),2200))*np.exp(-t*7)*.8
def chime(n=(988,784)): x=np.zeros(int(SR*1.3)); [x.__setitem__(slice(int(SR*.18)*i,int(SR*.18)*i+int(SR*.9)),x[int(SR*.18)*i:int(SR*.18)*i+int(SR*.9)]+ding(f,.9,5)[:int(SR*.9)]) for i,f in enumerate(n)]; return x
def boing(d=.35,f=180): t=T(d); return np.sin(2*np.pi*np.cumsum(f+520*t/d+70*np.sin(2*np.pi*22*t))/SR)*np.exp(-t*7)
def whistle(d=.9): t=T(d); return sum(np.sin(2*np.pi*f*t*(1-.03*t)) for f in (520,660,784))*np.minimum(1,np.minimum(t/.04,(d-t)/.25))*.22+lp(noise(d),3000)*np.sin(np.pi*t/d)*.15
def snore(d=.9): t=T(d); return lp(noise(d),420)*np.sin(np.pi*t/d)**2*(.55+.45*np.sign(np.sin(2*np.pi*31*t)))*2.2
def babble(d): t=T(d); return (lp(noise(d),900)-lp(noise(d),250))*(.5+.5*np.sin(2*np.pi*5.3*t)*np.sin(2*np.pi*3.1*t))*np.minimum(1,np.minimum(t/.1,(d-t)/.3))
S=[(W(20,-.25),W(29,.05)),(W(33,-.25),W(40,.22)),(W(43,-.25),W(53,.02)),(W(66,-.1),W(80,-.15)),(W(89),W(107,.15))]; E=W(140,-.2)
mv=[(0,S[0][0]),(S[0][1],S[1][0]),(S[1][1],S[2][0]),(S[2][1],S[3][0]),(S[3][1],S[4][0]),(S[4][1],E)]
k.bed(rumble(k.D,150),.16,mv); k.bed(wind(k.D,800,250),.3,[(W(41,-.2),S[2][1]),(W(53),W(81))])
for a,b in mv:   # rails: clack-clack while the train rolls
    x=a+.15
    while x<b-.25: p(x,clack(),.3,-.2); p(x+.11,clack(),.22,.2); x+=.62
for i,(a,b) in enumerate(S): p(a-.75,brake(.9),.6); p(a,thud(70),.5); p(a,chime((988,784) if i<4 else (784,988)),.14); p(b,hiss(.5),.5); p(b,clank(140,.4),.35)
def doors(t): p(t,hiss(.35),.55); p(t+.22,clank(330,.25),.35)
# hook: a packed car, everybody promising things, then the noses
p(0,babble(W(5)),1.1); p(.02,boom(1.,50),.5); [p(.06+i*.1,pop(480+90*i),.35,-.4+.4*i) for i in range(3)]
l=W(5); p(l,boom(1.3,40),.8); [p(l+i*.035,boing(.3,150+22*i),.22,R.random()-.5) for i in range(7)]; y=W(7,-.02); p(y,boing(.5,110),.7); p(y,boom(1.4,38),.9)
j=W(8,-.2); k.whip(j,.45,.6); p(j+.1,cheer(1.7),.6); p(W(8),whistle(.8),.55); p(W(13),whistle(.5),.35); p(j,babble(2.6),.6); f=W(16); p(f,boom(.9,50),.45); p(f+.2,squeak(.16,900),.25,.4); k.whip(f-.2,.25,.5)
# stop 1
doors(S[0][0]+.1); g=W(22,-.1); [p(g+i*.15,step(),.35,.2) for i in range(6)]; [p(g+.1+i*.3,ha(170,.16),.3,.2) for i in range(3)]; k.whip(g,.3,.5); h=W(26,-.05); [p(h+i*.24,squeak(.09,1500),.14,-.2) for i in range(4)]; doors(S[0][1]-.35); p(h+.1,clank(520,.3),.2)
# stop 2
doors(S[1][0]+.1); [p(S[1][0]+.35+i*.1,ding(f,1.,5),.09) for i,f in enumerate((659,784,988,1318))]; z=W(34,.1); p(z,gasp(.5),.7); z=W(34,.6)
for i,q in enumerate((0,.2,.37,.65)): a=z+q; p(a,slip(.35,300,500),.3,-.3+.2*i); p(a+.37,clank(1250,.3),.35,-.3+.2*i); p(a+.37,thud(150,.2),.4); p(a+.55,clank(1400,.2),.15)
p(W(39),boom(1.,46),.6); doors(S[1][1]-.35)
# stop 3
p(S[2][0]+.1,thunder(2.2),.5); p(W(45,.3),breath(.5),.7); p(W(46),boom(.9,44),.4); o=W(50,-.1); p(o,hinge(.45),.35); doors(o); p(W(52),boom(1.4,36),.8); k.steps(o+.25,S[2][1]-.2,.17,.3); [p(o+.4+i*.35,breath(.4),.5) for i in range(3)]; doors(S[2][1]-.35)
# february
p(W(53),boom(1.6,34),.9); p(W(53),ding(262,2.4,1.6),.12); k.whip(W(54,-.15),.3,.5,1500); k.whip(W(56,-.12),.35,.5,1500); [p(W(56)+i*1.05,snore(.85),.55,-.2) for i in range(2)]
# lights, couch
q=W(62,-.15); [p(q+x,clank(1900,.12)*.8+noise(.12)*np.exp(-T(.12)*40)*.4,.35) for x in (.02,.2,.28,.5,.72,.9)]; p(W(64),lp(np.sign(np.sin(2*np.pi*100*T(.5))),900)*np.exp(-T(.5)*5),.2); c=W(67,-.1); doors(c); p(c+.1,boom(1.5,36),.8); [p(c+.35+i*.13,ding(x,1.4,4),.1) for i,x in enumerate((523,659,784,659))]; [p(W(72,-.1)+i*.28,squeak(.13,1100),.2) for i in range(4)]; p(W(72),pop(420),.5)
h=W(74,.05); k.whip(W(73),.3,.4); p(h,clank(300,.5),.9); p(h,boom(1.,44),.8); [p(h+.15+i*.1,scratch(.08),.3) for i in range(7)]; [p(h+.1+i*.3,heart(),1.) for i in range(4)]; p(W(76),riser(W(77)-W(76)),.5)
b=W(77); p(b,breath(.7),.9); k.steps(b+.2,W(79),.22,.3); p(W(79,.1),thud(85),.7); p(W(80),fall(.7,700,260),.22); doors(S[3][1]-.35); [p(S[3][1]+.1+i*.35,thud(110,.25),.5,-.3) for i in range(3)]
# tunnel, light, last stop
u=W(81,-.1); p(u,rumble(W(84)-u+.1,110),.8); [p(u+.3+i*.17,whoosh(.16,1800),.28,(-1)**i*.4) for i in range(int((W(84)-u-.4)/.17))]; p(W(84,-.75),riser(.7),.6); e=W(84,-.05); p(e,boom(1.8,38),1.1); p(e,whoosh(1.,4500),.7); k.sparkle(e,(392,523,659,784,988,1318),.13,.07)
n=W(90,-.05); p(n,boom(1.6,40),1.1); k.sparkle(n,(523,659,784,1046,1318,1568),.15); p(n,cheer(1.9),.8); [p(n+.1+i*.16,clank(2400,.06),.14,R.random()-.5) for i in range(6)]; doors(S[4][0]+.1); [p(W(88)+i*.06,tick(1600),.2) for i in range(6)]
s=W(94,-.15); k.whip(s,.35,.5); k.steps(s+.1,s+.7,.15,.35); m=W(97); p(m,ding(1568,1.8,3),.3); p(m,clank(900,.4),.3); p(m+.05,cheer(1.1),.5); p(W(99,.3),snore(.9),.7); k.whip(W(100,-.1),.25,.35); [p(W(102)+i*.12,ha(210,.12),.2,.2) for i in range(3)]; p(W(102,.55),snore(.8),.6)
t=W(107); p(t-.05,thud(60),1.1); p(t-.05,boom(1.6,36),1.1); p(t-.05,clank(240,.5),.5)
# missions
t=W(108,-.3); k.whip(t,.5,.55); T0=W(114,-.12); k.steps(t+.3,T0-.1,.17,.32); [p(t+.3+i*.16,squeak(.06,2100),.07) for i in range(7)]
for i in range(4): c=T0+i*.56; p(c-.16,whoosh(.18,3600),.35); p(c,thud(120,.2),.7); k.card(c,i); k.steps(c+.16,c+.5,.15,.3)
p(T0+1.68,fall(.35,600,1200),.3); p(T0+2.02,thud(75),.9); p(T0+2.02,squeak(.2,700),.25); k.level(T0+2.18); p(T0+2.5,snore(.8),.45); c=W(127); p(c,whistle(1.),.95); p(c,boom(1.,50),.5)
# outside, waving
o=W(129,-.25); k.whip(o,.55,.6); p(o+.2,wind(W(134)-o,2200,500),.9); p(W(132),whistle(.5),.4); w=W(134,-.05); k.whip(w,.6,.8); p(w+.1,whoosh(1.6,3000),.9); p(w+.9,fall(1.,620,420),.25); [p(W(135)+i*.22,squeak(.08,1700),.1,-.4+.2*i) for i in range(5)]; p(W(139),boom(1.5,34),1.); p(W(139),ding(147,2.2,1.6),.2); p(W(138),breath(.6),.6)
e=W(140,-.25); k.whip(e,.5,.7); k.steps(e+.25,W(144,-.1),.15,.32); k.mark2(W(144,-.02)); p(W(144,.1),cheer(1.4),.4); p(W(145,.3),snore(.8),.45); k.save()
