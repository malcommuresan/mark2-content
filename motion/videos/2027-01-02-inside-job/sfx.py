import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def tip(): t=T(.09); return np.sin(2*np.pi*(520*t+900*t*t))*np.exp(-t*42)*.6
def ingot(): return clank(1250,.5)*.7
def gold(f=1870): return ding(f,.8,6)*.5
def roll(d): t=T(d); return lp(noise(d),240)*3.2*np.sin(np.pi*t/d)**.6*(.7+.3*np.sin(2*np.pi*14*t))+lp(np.sign(np.sin(2*np.pi*74*t)),500)*.16*np.sin(np.pi*t/d)
def bells(d): t=T(d); return sum(np.sin(2*np.pi*f*t) for f in (1320,1985,2640))*(.5+.5*np.sign(np.sin(2*np.pi*17*t)))*.3*np.minimum(1,np.minimum(t/.02,(d-t)/.03))
def squeakwheel(d): t=T(d); return np.sin(2*np.pi*np.cumsum(1500+420*np.sin(2*np.pi*3.3*t))/SR)*(np.sin(2*np.pi*3.3*t)>0)*.28*np.sin(np.pi*t/d)**.3
def motor(d): t=T(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(52+150*(t/d)**1.6)/SR)),700)*np.minimum(1,t/.1)*(1-t/d)**.4*.7
def wail(d=.9): t=T(d); f=760+130*np.sin(2*np.pi*6.5*t)-260*(t/d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1900)*np.sin(np.pi*t/d)**.5*.3
def boing(d=.4): t=T(d); return np.sin(2*np.pi*np.cumsum(190+560*t/d+70*np.sin(2*np.pi*21*t))/SR)*np.exp(-t*6)
def water(d): t=T(d); return (lp(noise(d),2600)-lp(noise(d),700))*(.6+.4*np.sin(2*np.pi*13*t))*np.sin(np.pi*t/d)**.3
def autoplay(): t=T(.3); return (np.sin(2*np.pi*880*t)*(t<.1)+np.sin(2*np.pi*1320*t)*(t>=.1))*np.exp(-t*6)*.5
def shing(d=.9): t=T(d); return sum(np.sin(2*np.pi*f*t*(1+.06*t)) for f in (2100,2790,3500))*np.exp(-t*5)*.25
E0=W(136,-.2)
k.bed(wind(k.D,600,200),.16); k.bed(lp(np.sign(np.sin(2*np.pi*55*T(k.D))),220),.05,[(W(11,-.2),W(87,-.2))]); [p(.5+i*1.1,cricket(),.05,(-1)**i*.6) for i in range(4)]
# hook
p(.0,boom(1.1,48),.5); [p(.1+i*.24,tip(),.28,-.5+.06*i) for i in range(16)]; p(W(2),boom(1.3,42),.8); p(W(2),clank(300,.4),.3); p(.15,hinge(.9),.3,.3); d=W(6,-.1); k.whip(d,.3,.45); p(W(9),boom(1.1,46),.7); p(W(10),hinge(.5),.3,.3)
# vault
v=W(11,-.2); k.whip(v,.5,.6); [p(v+.2+i*.035,gold(1400+45*i),.1,-.5+i/24) for i in range(24)]; p(W(13),shing(),.35); p(W(13),boom(1.2,48),.5); k.whip(W(16,-.1),.2,.5); [p(W(18)+i*.5,tick(1100),.3) for i in range(3)]
# the crew
c=W(23,-.2); k.whip(c,.35,.5); p(c,roll(.75),.7); p(c+.5,clank(150,.6),.6); [p(c+.35+i*.19,tip(),.3,-.3+.1*i) for i in range(6)]; p(W(26),boom(1.2,42),.6); f=W(27,-.15); k.whip(f,.25,.4); p(f+.12,pop(620),.4); p(W(30),squeak(.14,2300),.3); [p(W(31)+i*.12,ding(q,1.1,4),.1) for i,q in enumerate((1046,1318,1568,2093))]
g=W(32,-.1); k.whip(g,.4,.35); G=[g+.28+i*.16 for i in range(3)]; [(p(x,ingot(),.5),p(x,gold(1600+220*i),.35),p(x,thud(110,.25),.5)) for i,x in enumerate(G)]; r=G[2]+.2; [p(r+i*.09,tip(),.35,-.1*i) for i in range(9)]; p(r,whoosh(.7,2600),.45,-.3); p(r,boing(.3),.25)
e=W(35,-.2); k.whip(e,.3,.45); [p(e+.05+i*.2,step(),.28) for i in range(4)]; p(e+.5,pop(420),.35); [p(e+1.+i*.17,scratch(.06),.16,.2) for i in range(5)]
n=W(38,-.1); N=[n+.05+i*.2 for i in range(4)]; [(p(x,pop(480+90*i),.6,-.2+.2*i),p(x,autoplay(),.16)) for i,x in enumerate(N)]; Q=[W(41,-.1)+j*.09 for j in range(5)]; [(p(x,ingot(),.35,-.4+.2*j),p(x+.05,gold(1500+130*j),.25,-.4+.2*j)) for j,x in enumerate(Q)]; o=W(42,-.2); [p(o+i*.06,step(),.35,-.06*i) for i in range(14)]; p(o,whoosh(.8,2400),.45,-.3)
b=W(44); p(W(42),boom(1.8,34),.8); [p(o+.25+i*.24,thud(64,.35),.7) for i in range(3)]; p(b,ding(110,2.2,1.6),.3); p(W(45),ha(120,.2),.3); p(W(45,.25),ha(105,.25),.3); p(W(47),boom(1.5,36),.6)
h=W(48,-.05); p(h,clank(240,.5),.5); p(W(50,-.05),roll(1.9),.6); p(W(50),squeakwheel(1.9),.5,-.2); [p(W(50)+i*.11,clank(900+200*(i%3),.1),.09) for i in range(16)]; p(W(52),boom(1.3,40),.8); x=W(52,-.05)+.5; [p(x+d,ingot(),.5/(1+i)) for i,d in enumerate((0,.29,.5,.66))]; p(x,gold(1500),.4)
# alarm, snooze
a=W(53,-.1); k.whip(a-.05,.35,.4); p(a,bells(W(58,.02)-a),.75); p(a,siren(W(58)-a),.14); s=W(58,.02); p(s-.18,whoosh(.2,3600),.5); p(s,thud(90,.4),1.1); p(s,clank(420,.3),.6); p(s+.02,boom(.9,50),.6); p(s+.25,breath(.5),.5)
# goodbye
g=W(60,-.2); k.whip(g,.5,.6); [p(g+.35+i*.2,squeak(.07,1500+200*(i%3)),.14,-.4+.1*(i%4)) for i in range(5)]; p(W(62),clank(1500,.15),.2,-.5); p(W(62,.15),clank(1500,.15),.2,-.5); k.whip(W(63,-.1),.25,.4); [p(W(64)+i*.28,squeak(.08,1100),.13,.2) for i in range(3)]; m=W(66,-.95); p(m,motor(1.3),.5,-.5); p(m+.1,whoosh(.9,2000),.4,-.5)
o=W(66,-.2); k.whip(o,.35,.5,1600); p(W(66),ding(523,2.6,1.6),.25); p(W(66),boom(1.5,34),.6); [p(W(67)+i*.09,tick(2600),.06,.3) for i in range(12)]; k.steps(W(68),W(69,.1),.22,.25); k.whip(W(69,-.1),.2,.4); p(W(73),pop(360),.45); p(W(75),boom(1.2,40),.7); p(W(76),breath(.5),.5)
# second night
n=W(77,-.2); k.whip(n,.5,.6); p(W(77),ding(196,2.,2.),.25); [p(n+.2+i*.19,tip(),.3,-.4+.08*i) for i in range(7)]; q=W(81,-.25); k.whip(q,.3,.35); K=W(82,.05); p(K-.2,whoosh(.25,3400),.5); p(K,thud(48,.8),1.3); p(K,clank(130,.9),1.); p(K,boom(1.6,36),1.1); p(K,crash(1.,30),.35); p(K+.1,whoosh(.7,2200),.6,.4); p(K+.58,thud(54,.7),1.,.5); p(K+.58,clank(170,.8),.7,.5)
e=W(86); p(e,scratch(.25),.5); p(e+.05,gasp(.4),.6); p(e,boom(1.,44),.5); [p(e+.15+i*.12,squeak(.05,2200),.1,-.3+.2*i) for i in range(4)]
# where the gold went
s=W(87,-.15); k.whip(s,.5,.6); k.steps(s+.1,W(91,-.1),.14,.35); p(s+.1,squeakwheel(1.1),.35,.2); [p(s+.1+i*.13,gold(1500+180*(i%4)),.12,.2) for i in range(8)]
y=W(91,-.12); k.whip(y,.3,.35); p(y+.34,clank(300,.5),.8); p(y+.34,boom(1.1,46),.8); p(y+.1,ha(150,.25),.25); z=W(93,-.15); k.whip(z,.35,.35); p(z+.12,whoosh(.3,3600),.4); p(z+.28,thud(160,.2),.4); k.sparkle(z+.3,(784,988,1318,1568),.1)
d=W(95,-.15); k.whip(d,.35,.45); r=W(97,.05); p(r,whoosh(.7,4200),.8); p(r+.42,boom(1.3,42),.9); p(r+.42,clank(1900,.15),.4); k.sparkle(r+.42,(523,659,784,1046,1318),.13); p(r+.45,cheer(1.3),.6)
# crying
c=W(100,-.15); k.whip(c,.45,.6); [p(c+.5+i*.28,squeak(.1,1500-120*i),.2) for i in range(3)]; i=W(102,-.1); k.whip(i,.2,.35); p(i+.05,wail(.75),.6); p(i+.8,wail(.7),.5); p(i,water(W(104)-i),.25); [p(c+.3+i*.3,scratch(.07),.16,-.4) for i in range(5)]
# missions: every bar becomes a step
t=W(104,-.25); k.whip(t,.5,.6); T0=W(110,-.15); k.steps(t+.2,T0-.1,.17,.32)
for i in range(4): c=T0+i*.54; p(c-.25,fall(.26,1500,500),.25); p(c,thud(70,.5),1.); p(c,clank(210,.5),.45); p(c,gold(1300+200*i),.3); k.card(c,i); p(c+.06,slip(.24,420,1100),.2); p(c+.34,step(),.4)
k.level(T0+2.04); p(T0+2.1,cheer(1.2),.5); k.whip(T0+3.1,.35,.7); h=W(122,-.3); [p(h+i*.16,tip(),.3,-.5+.05*i) for i in range(6)]; p(W(124),boom(1.2,42),.6); [p(W(124,.35)+i*.39,boing(.25),.28) for i in range(3)]; p(W(125),gasp(.35),.45)
# first... or the door
s=W(127,-.15); k.whip(s,.45,.5); [p(s+.33+i*.667,gold(2100),.35) for i in range(3)]; p(W(130),boom(1.,48),.5); o=W(131,-.1); k.whip(o,.6,.7); [p(o+.3+i*.15,tip(),.28,-.5+.1*(i%8)) for i in range(10)]; p(W(135),hinge(.7),.35,.2); p(W(135),boom(1.5,34),.9); p(W(135),ding(147,2.2,1.6),.2)
k.whip(E0,.5,.7); k.steps(E0+.25,W(140,-.1),.15,.32); k.mark2(W(140,-.02)); p(W(140,.1),cheer(1.4),.4); p(W(140,.3),clank(260,.6),.45,.5); k.save()
