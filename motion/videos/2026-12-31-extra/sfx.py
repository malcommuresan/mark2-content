import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def reel(d): t=T(d); return (noise(d)-lp(noise(d),2500))*(np.sin(2*np.pi*17*t)>.55)*np.minimum(1,np.minimum(t/.1,(d-t)/.1))*.5
def chomp(): t=T(.13); return (noise(.13)-lp(noise(.13),1500))*np.exp(-t*38)*(.5+.5*np.sin(2*np.pi*55*t))
def slap(): t=T(.25); return (noise(.25)*np.exp(-t*70)*1.6+clank(420,.25)[:len(t)]*.5+np.sin(2*np.pi*140*t)*np.exp(-t*34))
def echo(x,d=.15,n=4,g=.42): o=np.zeros(len(x)+int(SR*d)*n); [o.__setitem__(slice(int(SR*d)*i,int(SR*d)*i+len(x)),o[int(SR*d)*i:int(SR*d)*i+len(x)]+x*g**i) for i in range(n+1)]; return o
def roar(d=.9): t=T(d); return lp(np.sign(np.sin(2*np.pi*(70+20*np.sin(2*np.pi*5*t))*t))+noise(d),900)*np.sin(np.pi*t/d)**.6*.8
def switch(): return clank(260,.4)+thud(60,.4)[:len(T(.4))]
def ring(f,d=1.4): return ding(f,d,3)
k.bed(rumble(k.D,120),.10); k.bed(reel(k.D),.10,[(0,W(8)),(W(17,-.2),W(24,-.2)),(W(60),W(80)),(W(85),W(111,-.2))])
# hook: camera on somebody else
p(.02,slap(),.55); p(.05,boom(1.3,42),.5); [p(.3+i*.35,chomp(),.4,.3) for i in range(5)]; p(.52,thud(140,.25),.45); f=W(6); p(f,boom(1.4,38),1.); p(f,ring(196,1.8),.18); p(f+.05,pop(300),.4); [p(W(7,.3)+i*.12,ha(200,.12),.18,-.3) for i in range(4)]
l=W(8,-.2); k.whip(l,.4,.5); o=W(11); [p(o-.1+i*.1,tick(1500),.35) for i in range(3)]; p(o+.2,fall(.4,900,500),.12); h=W(14,-.12); k.whip(h,.35,.35); [p(h+.2+i*.3,chomp(),.5) for i in range(3)]; p(W(16),ring(1568,1.2),.18); p(W(16),boom(.8,50),.4)
# love scene, fight, plant
q=W(17,-.22); k.whip(q,.45,.6); [p(q+.4+i*.14,ding(x,1.6,3),.08) for i,x in enumerate((523,659,784,988,784))]; w=W(20,-.1); k.steps(w,W(24,-.1),.27,.32); [p(w+.15+i*.3,chomp(),.4,-.2+i*.15) for i in range(4)]; c=w+.5; p(c,scratch(.35),.55); p(c+.05,gasp(.3),.35)
r=W(24,-.22); k.whip(r,.45,.55); p(r+.35,roar(),.55); p(r+.55,clank(1100,.4),.4); p(r+.85,clank(900,.4),.4); s=W(27,-.15); k.whip(s,.4,.45); [p(s+.2+i*.07,grass(),.25,.2) for i in range(9)]; p(W(31),lp(fire(.8),4000),.6); p(W(31),pop(520),.4)
# the chair
d=W(32,-.2); k.whip(d,.4,.7,1500); k.steps(d+.25,W(36),.32,.28); p(W(34),switch(),.45); n=W(40); p(n-.2,scratch(.35),.35); k.sparkle(n,(523,659,784,1046),.12); u=W(46); p(u-.05,breath(.7),.9); p(u+.1,ha(170,.14),.5); p(u+.32,ha(150,.14),.45); p(u,boom(.9,46),.4)
# nobody calls, drop it, light
b=W(47,-.2); k.whip(b,.35,.6,1500); [p(b+.5+i*.5,tick(480),.45) for i in range(3)]; p(W(48),wind(1.2,900,300),.4)
x=W(54); p(x,fall(.35,900,300),.25); p(x+.36,thud(62),1.); p(x+.36,chomp(),.8); m=W(55); [p(m+.1+i*.06,squeak(.05,2300+300*R.random()),.14,-.5+.05*i) for i in range(8)]; p(m+.62,squeak(.14,2600),.3)
z=W(56,-.12); k.whip(z,.35,.5); k.steps(z+.15,W(59),.16,.42); y=W(59); p(y,echo(switch()),.9); p(y,boom(1.4,40),.9); k.sparkle(y,(392,523,659,784,1046),.12)
# speak!
[p(W(60)+i*.45,heart(),.75) for i in range(3)]
for i,g in ((63,.7),(66,1.2)): v=W(i); p(v-.25,riser(.25),.4*g); p(v,boom(1.7,36),1.1*g); p(v,whoosh(.7,3800),.7*g); [p(v+.05+j*.05,scratch(.1),.2*g,R.random()-.5) for j in range(6)]; p(v+.05,echo(thud(80)),.5*g)
j=W(64,-.1); k.whip(j,.3,.3); [p(j+.1+i*.045,tick(1200+300*R.random()),.16,R.random()-.5) for i in range(18)]; [p(j+.1+i*.4,heart(),.9) for i in range(3)]; [p(W(66,.06)+i*.05,clank(300+40*i,.2),.18,-.5+i*.16) for i in range(7)]
a=W(67,-.1); p(a,rumble(1.4,90),.5); [p(a+.1+i*.05,pop(700+500*R.random()),.13,R.random()*1.4-.7) for i in range(22)]; e=W(70,-.1); p(W(69),pop(420),.3); p(e,switch(),.7); p(e,cheer(2.3),.75); p(W(74),cheer(1.4),.55); p(W(74),boom(1.,44),.6); [p(W(74)+.1+i*.09,noise(.03)*np.exp(-T(.03)*140),.3,R.random()*1.4-.7) for i in range(14)]
# stunts
q=W(75,-.2); k.whip(q,.55,.7); p(q+.3,wind(1.2,1100,300),.5); k.steps(W(77),W(80,-.2),.22,.25); f=W(80); p(f-.1,fall(.55,1500,300),.45); p(f+.28,scratch(.16),.6); p(f+.42,thud(50),1.2); p(f+.44,squeak(.2,500),.4)
g=W(81); k.steps(g-.3,g,.09,.45); p(g,thud(90),1.3); p(g,clank(210,.6),.7); p(g,boom(1.,50),.7); [p(g+.1+i*.1,ding(1900+200*(i%3),.4,9),.08) for i in range(9)]
u=W(82); p(u,riser(W(84)-u),.55); p(u+.15,breath(.4),.5); v=W(84); p(v-.03,slap(),1.2); p(v+.03,boom(2.2,30),1.4); p(v+.03,crash(2.,40,1800),1.1); p(v+.05,rumble(1.6,200),.8); k.steps(v+.25,W(85,-.1),.3,.35)
# scenes
t=W(85,-.2); k.whip(t,.5,.55); T0=W(91,.05); k.steps(t+.3,T0-.2,.18,.32)
for i in range(4): c=T0+i*.5; p(c-.16,whoosh(.18,3600),.35); p(c,slap(),.8); k.card(c,i); k.steps(c+.14,c+.42,.13,.3)
k.level(W(96,.22)); k.steps(W(97),W(107,-.3),.26,.3)
l=W(107,-.22); k.whip(l,.55,.6); p(l+.45,thud(70),.8); p(l+.45,boom(1.2,42),.8); p(l+.45,cheer(.9),.45); k.sparkle(l+.45,(523,659,784,1046,1318),.13); p(l+.75,ding(2637,.8,6),.16)
o=W(111,-.2); k.whip(o,.45,.5,1500); p(o+.35,reel(W(117)-o-.5),.5); f=W(114); p(f,boom(1.5,34),1.1); p(f,ding(147,2.2,1.6),.22); p(W(116),thud(56),.5)
e=W(117,-.28); k.whip(e,.6,.8); k.steps(e+.3,W(121,-.1),.16,.32); k.mark2(W(121,-.02)); p(W(121,.1),cheer(1.4),.4); [p(W(121,.1)+i*.17,clank(2400,.06),.14,R.random()*1.4-.7) for i in range(7)]; k.save()
