import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def glass(n=70,d=1.6): return crash(d,n,6200)+np.pad(noise(.05)*np.exp(-T(.05)*90),(0,int(SR*d)-int(SR*.05)))*1.2
def strum(fs,g=1.): x=np.zeros(int(SR*1.6)); [x.__setitem__(slice(i*900,None),x[i*900:]+(np.sign(np.sin(2*np.pi*f*T(1.6)))*.12+np.sin(2*np.pi*f*T(1.6))*.4)[:len(x)-i*900]*np.exp(-T(1.6)*3.2)[:len(x)-i*900]) for i,f in enumerate(fs)]; return lp(x,3000)*g
def bellring(d): t=T(d); return sum(a*np.sin(2*np.pi*f*t) for f,a in ((1480,.5),(2210,.3),(3100,.15)))*(.5+.5*np.sign(np.sin(2*np.pi*15*t)))*np.minimum(1,(d-t)/.2)*.55
def coo(): t=T(.4); return np.sin(2*np.pi*(430*t+16*np.sin(2*np.pi*13*t)))*np.sin(np.pi*t/.4)*.5
def flap(): return lp(noise(.09),1700)*np.exp(-T(.09)*40)
def echo(x,d=.16,n=3,g=.4): o=np.zeros(len(x)+int(SR*d)*n); [o.__setitem__(slice(int(SR*d)*i,int(SR*d)*i+len(x)),o[int(SR*d)*i:int(SR*d)*i+len(x)]+x*g**i) for i in range(n+1)]; return o
hallp=[(W(11,-.2),W(94,-.1))]; k.bed(rumble(k.D,110),.12,hallp); k.bed(wind(k.D,800,220),.28,[(-1,W(11,-.2)),(W(114,-.2),W(125,-.2))])
es=lambda a,b,per,g=.3: [p(a+i*per,echo(step()),g,(-1)**i*.2) for i in range(int(max(0,(b-a)/per)))]
# outside
p(.05,boom(1.4,40),.45); [p(.3+i*.09,ding(f,2.4,1.6),.05) for i,f in enumerate((392,466,587,784))]; p(.2,whoosh(1.6,1100),.35); a=W(8,-.15); k.whip(a,.5); p(a+.35,coo(),.5); p(W(10),ding(2093,.9,6),.16); p(W(10,.12),clank(900,.15),.35)
# rooms
def room(i,g=.5): r=W(i,-.3); k.whip(r,.45,.7); es(r+.15,r+.8,.28,.35); p(W(i),echo(boom(.7,58)),.4)
room(11); p(W(14),strum((147,196,247,294)),.35); p(W(15),strum((110,139),.6),.35); p(W(16),tick(700),.4); t=W(17,-.1); [p(t+i*.14,echo(tick(420)),.5) for i in range(2)]; p(W(18),ding(330,.8,6),.14)
room(20); p(W(23),chord((523,659,784),1.4,3),.08); n=W(24,-.1); k.whip(n,.4,.45); p(W(26),lp(noise(.25),3800)*np.exp(-T(.25)*16),.5); p(W(26),fall(.5,520,300),.2); [p(W(27,.55)+i*.1,ding(1046+220*i,.7,7),.13) for i in range(5)]
room(33); p(W(36),boom(.8,52),.4); p(W(36),chord((392,494,587),1.4,3),.07); b=W(39,-.1); p(b,thud(80),.6); p(W(42),scratch(.4),.3); p(W(42),pop(240),.4)
l=W(43,-.25); k.whip(l,.45,.7,1700); es(l+.3,W(48),.42,.3); p(W(45),riser(W(49)-W(45)),.4); y=W(49,-.05); p(y,boom(1.4,38),.9); p(y,ding(262,3.,1.2),.2); p(y+.05,gasp(.4),.35); p(W(50),boom(.8,48),.45); q=W(53,-.1); [(p(q+i*.52,echo(tick(520)),.5),p(q+.2+i*.52,echo(step()),.25)) for i in range(4)]
# the last room
r=W(59,-.2); k.whip(r,.4,.8,1500); p(W(60),echo(tick(520)),.5); p(W(64),chord((220,262,330),3.,1.1),.08); p(W(66),echo(boom(.9,46)),.35); s=W(70); p(s-.02,clank(1200,.4),.3); k.sparkle(s,(523,659,784,1046,1318),.13); p(s,boom(1.,48),.6)
[p(W(72)+i*.62,heart(),.8) for i in range(4)]; h=W(81); p(h-.35,whoosh(.4,1800),.35); p(h,clank(240,.5),.6); p(h,thud(60),.6)
# smash
m=W(82,.12); p(m-.3,whoosh(.32,4200),.7); p(m,glass(90),1.25); p(m,boom(1.6,38),1.1)
g=W(86,-.02); k.whip(g-.45,.45,.35,3600); p(g-.22,whoosh(.24,4200),.6); p(g,glass(60),1.1); p(g,boom(1.,44),.8); p(g+.2,strum((147,220,294,370),1.3),.55)
n=W(89,-.02); k.whip(n-.42,.45,.35,3600); p(n-.22,whoosh(.24,4200),.6); p(n,glass(60),1.1); p(n,boom(1.,44),.8)
o=W(94,-.12); u=W(90,-.05); p(u,bellring(o-u+.5),.30); p(u,siren(o-u+.6,1.6),.24); k.steps(u+.05,o,.17,.55); [p(u+.1+i*.11,flap(),.3,.4) for i in range(16)]; p(u+.78,glass(50),.9); p(W(92),cheer(1.),.3); p(o,boom(1.6,36),1.2); p(o,crash(1.5,24,1400),1.); [p(o+.05+i*.07,stone(.3),.45,R.random()-.5) for i in range(8)]
# missions
[p(o+.8+i*.45,squeak(.08,2700),.05,R.random()-.5) for i in range(10)]; T0=W(100,.05)
for i in range(4): t=T0+i*.5; p(t-.2,whoosh(.2,3600),.35); p(t,glass(34,1.1),.75); p(t,thud(70),.5); k.card(t,i); k.steps(t+.14,t+.3,.12,.3,grass)
p(T0+.05,strum((196,247,294)),.3); k.level(W(105,.22)); c=W(113,-.05); p(c-.5,fall(.5,700,260),.3); p(c,glass(70),1.1); p(c,boom(1.1,42),.8)
# steal it / queue again
s=W(114,-.28); k.whip(s,.5,.75); [p(W(114,.1)+i*.28,step(.5),.3) for i in range(3)]; p(W(116),ding(2637,.9,6),.16); p(W(117),strum((147,196),.6),.25); q=W(119,-.22); k.whip(q,.45,.55,1600); p(q+.4,coo(),.4); [(p(q+.45+i*.17,clank(700,.08),.35),p(q+.5+i*.17,scratch(.08),.3)) for i in range(8)]; p(W(124),boom(.8,48),.45); p(W(124),ding(196,1.4,2.6),.14)
e=W(125,-.28); k.whip(e,.6,.8); k.steps(e+.3,W(129,-.1),.16,.32,grass); k.mark2(W(129,-.02)); x=W(129,.1); [p(x+i*.36,strum([(196,247,294,392),(220,277,330,440)][i%2]),.4,.3) for i in range(5)]; k.save()
