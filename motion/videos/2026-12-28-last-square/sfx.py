import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
k.bed(rumble(k.D,120),.10); k.bed(wind(k.D,500,150),.16)
def hop(t,g=.8): p(t-.32,whoosh(.32,2600),.35); p(t,stone(),g); p(t,boom(.6,62),.45)
p(.05,boom(1.4,38),.6); p(W(2,-.25),k and whoosh(.7,1500),.45); p(W(2),stone(.7),.5); p(W(7,-.2),whoosh(.45,3000),.5); p(W(9),ding(784,1.2,3),.14)
a=W(11,-.2); k.whip(a); [p(a+.1+i*.15,stone(.35),.45,-.5+i*.33) for i in range(4)]; p(W(13),boom(1.,46),.5); c=W(15,-.15); k.whip(c,.6,.7,3400); k.sparkle(W(16),(659,784,1046,1318),.11); p(W(16),boom(.9,52),.4)
# knight
n=W(22,-.25); k.whip(n); j=W(27); [(p(j+q-.3,slip(.3),.12),p(j+q-.34,whoosh(.36,3200),.4),p(j+q,stone(.4),.6)) for q in (.12,.48,.84)]; l=W(29,.14); p(l-.4,whoosh(.45,3800),.5); p(l,clank(240,.5),.6); p(l+.3,squeak(.2,900),.15); g=W(31); p(g-.2,whoosh(.25,4600),.7); p(g,boom(1.2,40),1.); p(g,crash(.8,16),.5); p(g+.05,fall(1.,500,1700),.2,.4); p(g+.95,ding(2637,.7,5),.2,.4)
# bishop
b=W(32,-.2); k.whip(b); s0=W(37,-.1); s1=W(43,-.1); [p(q,scratch(.5),.35) for q in np.arange(s0,s1,.42)]; p(W(37),whoosh(.6,1800),.3); p(W(40),whoosh(.6,1800),.3); p(s1,squeak(.2,900),.2); p(s1+.05,fall(1.1),.4); p(s1+.95,thud(50),.3)
# rook
r=W(44,-.25); k.whip(r); [p(W(49)+i*.5,tick(1300),.2) for i in range(8)]; [p(W(49)+i*.36,scratch(.12),.18,-.4) for i in range(9)]; p(W(54,.1),squeak(.09,2600),.16); p(W(54,.3),squeak(.09,2900),.14); [p(W(54,.1)+i*.32,tick(4200),.05) for i in range(3)]
# pawn
u=W(56,-.25); k.whip(u); p(W(57),boom(.8,54),.5); O1=W(61,.1); O2=W(67,.06); O3=W(71,.1); O4=W(78,.0)-.05; O5=O4+.42; hop(O1,1.); k.laugh(W(65,.1),O2-.35); hop(O2,1.); [p(W(69)+i*.45,heart(),.8) for i in range(3)]; p(W(69),rumble(1.2,220),.4); hop(O3,1.)
c=W(74,-.05); [(p(c+.15+i*.13,stone(.6),.7,-.5+i*.1),p(c+.2+i*.13,rumble(.8,300),.25)) for i in range(6)]; p(c+.1,crash(1.6,20,1400),.5); hop(O4,.9); hop(O5,.9)
l=W(84,-.1); p(l,chord((523,784,1046),2.,2.2),.10); p(l,boom(.9,50),.45); p(W(86),riser(W(95)-W(86)),.35); q=W(95,-.02); p(q-.45,whoosh(.45,3600),.6); hop(q-.12,.8); p(q,boom(1.6,40),1.); p(q,crash(1.2,30),.3); k.sparkle(q,(523,659,784,1046,1318,1568),.12,.05); [p(q+.45+i*.12,thud(60),.4,-.3+.3*i) for i in range(3)]
# missions
m=W(97,-.3); k.whip(m,.55); T0=W(103,.1)
for i in range(4): p(T0-.75+i*.3,stone(.4),.35); t=T0+i*.58; hop(t,.55); k.card(t,i)
k.level(W(108,.28)); x=W(114,-.05); p(x,pop(620),.4); p(x,ding(1318,1.,4),.15); hop(x+.55,.6)
o=W(116,-.25); k.whip(o,.6,.7,3200); hop(o+.4,.9); d=W(118,-.2); p(d+.05,whoosh(.6,1200),.6); p(d+.5,pop(180),.6); p(d+.65,creak:=hinge(.5),.2); p(W(125,.35),stone(.7),1.); p(W(125,.35),boom(1.2,40),.8)
e=W(126,-.28); k.whip(e,.6,.8); [p(e+.35+i*.16,stone(.25),.3) for i in range(4)]; k.mark2(W(130,-.02)); k.save()
