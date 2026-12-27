import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def engine(d,f=420): t=T(d); return .55*(lp(noise(d),f)*3+lp(noise(d),90)*5)*(.8+.2*np.sin(2*np.pi*13*t))*np.minimum(1,np.minimum(t/.12,(d-t)/.25))
def rattle(d): x=np.zeros(int(SR*d)+3000); [x.__setitem__(slice(i,i+len(q)),x[i:i+len(q)]+q) for i,q in ((int(SR*d*R.random()),clank(500+900*R.random(),.06)*.4) for _ in range(int(d*22)))]; return x
def beep(f=880,d=.12): t=T(d); return np.sin(2*np.pi*f*t)*np.minimum(1,(d-t)/.02)*.5
def crick(): t=T(.3); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*27*t)>0)*np.sin(np.pi*t/.3)
# hook
q=W(2,.08); p(0,engine(q+.25,600),.5); p(0,rattle(q),.5); [p(i*.3,beep(988),.25) for i in range(3)]; p(q,boom(1.2,44),1.); p(q,whoosh(.6,5000),.8); p(q,crash(.8,16),.4); p(q+.1,fall(1.2,900,300),.22,-.4); r=W(3,-.1); p(r,whoosh(.8,1500),.35); [p(r+.5+i*.18,ding(f,2.6,1.4),.08) for i,f in enumerate((523,784,1046))]
# moon rocket
m=W(8,-.2); k.whip(m,.55,.8); p(m+.35,boom(1.6,36),1.); p(m+.35,engine(4.,520),.85); [p(m+.4+i*.21,tick(1000+60*i),.22) for i in range(13)]; p(W(18),boom(.7,52),.5); j=W(20,-.15); p(j,whoosh(.4,1800),.45); p(W(21),pop(340),.4); p(W(22),boom(.9,44),.5); p(W(22,.1),fall(.6,500,260),.2)
# two rockets
t2=W(23,-.25); k.whip(t2,.5,.7); p(W(24),pop(480),.35,-.4); p(W(25),pop(620),.35,.4); p(W(27),clank(420,.3),.35); k.whip(W(28,-.15),.4,.7,1800); p(W(29),ding(784,1.8,2.2),.14); d=W(30,-.2); k.whip(d,.35,.5); [p(W(30,.1)+i*.22,beep(660),.25) for i in range(3)]
f=W(32); p(f,boom(1.6,36),1.1); p(f,engine(W(54)-f,480),.62); p(W(33),boom(1.2,42),.7); s=W(35); p(s,rattle(W(47)-s),.6); p(s,boom(1.2,46),.8); k.whip(W(36,-.2),.35); [p(W(41)+i*.11,tick(1500-40*i),.3) for i in range(6)]; p(W(46),boom(.8,50),.5); p(W(46),beep(392,.35),.3)
c=W(47,-.15); k.whip(c,.6,.8,2200); [p(W(51)+i*.09,ding(x,1.,5),.09) for i,x in enumerate((784,988,1175))]
n=W(54,-.12); k.whip(n,.5,.45); p(n+.3,engine(W(58)-n-.2,520),.6); p(n+.3,rattle(1.1),.6); [p(n+.35+i*.2,beep(1175),.28) for i in range(5)]; e=W(58,.02); p(e,boom(1.2,44),1.); p(e,whoosh(.6,5000),.8); p(e,crash(.7,14),.35); p(e+.1,fall(.6,1000,500),.25); p(e+.5,lp(noise(.3),900)*np.exp(-T(.3)*12)*2,.6); l=W(59,.8); p(l,thud(80),.8); p(l+.05,squeak(.3,600),.25); p(W(61,.1),pop(300),.3)
# stubborn
b=W(62,-.25); k.whip(b,.55,.8); p(b+.4,engine(W(80)-b-.2,480),.62); p(b+.4,rattle(W(75)-b-.4),.6); [p(W(66)+i*.4,heart(),.8) for i in range(4)]; p(W(69),boom(.9,50),.6); p(W(69),clank(300,.4),.4); k.whip(W(71,-.2),.4); [(p(x,thunder(1.6),.7),p(x,boom(1.,42),.5)) for x in (W(73,-.1),W(73,.35))]; k.whip(W(75,-.3),.35); p(W(75),rattle(1.4),.3); p(W(79),fall(.8,420,240),.2)
# silence
o=W(81); p(o-.1,lp(noise(.5),600)*np.exp(-T(.5)*9),.5); [p(o+.5+i*.9,ding(x,3.2,1.),.09,(-1)**i*.4) for i,x in enumerate((523,784,659,1046,784,1318))]; p(W(82),blip:=pop(700),.15); [p(W(82,.3)+i*.7,squeak(.08,2300),.08,.3) for i in range(3)]; p(W(86),chord((523,784,1046),2.4,1.6),.09); p(W(91),lp(noise(.3),900)*np.exp(-T(.3)*8),.35); p(W(91,.3),lp(noise(.3),900)*np.exp(-T(.3)*8),.25)
# missions
g=W(93,-.3); k.whip(g,.5,.7); T0=W(99,.05)
for i in range(4): t=T0+i*.5; k.card(t,i); p(t+.12,slip(.35,300,900),.16); p(t+.2,engine(.35,700),.2)
k.level(W(104,.2)); p(W(107),ding(1568,1.2,3),.16); p(W(114,.1),engine(1.4,520),.4); h=W(116,-.28); p(h,whoosh(.8,3000),.5); z=W(120,.05); p(z,thud(50),1.); p(z,boom(1.,42),.6); p(z+.1,lp(noise(.7),1200)*np.exp(-T(.7)*5),.7); k.sparkle(z+.25,(523,659,784,1046,1318),.11)
r=W(121,-.2); k.whip(r,.5,.7); p(r+.2,fall(.65,1300,400),.4); x=W(123,.1); p(x,boom(1.6,38),1.1); p(x,crash(1.6,40,3200),.9); p(x+.1,squeak(.3,500),.25); [p(W(126)+i*.4,crick(),.05,.5) for i in range(2)]
q=W(127,-.28); k.whip(q,.6,.9); k.mark2(W(131,-.02)); [p(W(131,.4)+i*.25,squeak(.08,2300),.12,.4) for i in range(4)]; k.save()
