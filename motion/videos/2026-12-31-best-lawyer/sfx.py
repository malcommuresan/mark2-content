import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def gavel(g=1.): t=T(.5); return (np.sin(2*np.pi*190*t)*np.exp(-t*26)+lp(noise(.5),2600)*np.exp(-t*60)*1.6+np.sin(2*np.pi*88*t)*np.exp(-t*14)*.8)*g
def echo(x,d=.13,n=3,g=.35): o=np.zeros(len(x)+int(SR*d)*n); [o.__setitem__(slice(int(SR*d)*i,int(SR*d)*i+len(x)),o[int(SR*d)*i:int(SR*d)*i+len(x)]+x*g**i) for i in range(n+1)]; return o
def key(): return tick(900+900*R.random())
def violin(d,fs): t=T(d); f=np.interp(t,np.linspace(0,d,len(fs)),fs)*(1+.012*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(f)/SR; return lp(sum(np.sin(ph*n)/n for n in range(1,7)),3200)*np.minimum(1,np.minimum(t/.1,(d-t)/.15))*.5
def rain(d): t=T(d); return (noise(d)-lp(noise(d),2200))*np.minimum(1,np.minimum(t/.1,(d-t)/.2))*.5
def paper(d=.18): t=T(d); return (noise(d)-lp(noise(d),2600))*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*60*t))*.7
def cricket(): t=T(.4); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*24*t)>0)*np.exp(-t*3)*.35
k.bed(rumble(k.D,110),.10,[(0,W(70)),(W(84,-.3),W(103,-.3))]); k.bed(wind(k.D,700,200),.2,[(W(70),W(84)),(W(103,-.3),k.D)])
# hook
p(.05,boom(1.4,40),.5); p(.1,echo(gavel()),.35); p(W(4),ding(784,1.2,3),.1); g=W(10); p(g-.35,scratch(.3),.35); p(g,paper(.25),.6); p(g,boom(1.,44),.6); p(g+.38,thud(110,.3),.45)
n=W(13,-.2); k.whip(n,.35,.45); p(W(16),pop(320),.5); p(W(16),ding(2637,.9,6),.2); p(W(16),boom(.9,46),.55)
# cases
def typing(a,b): [p(a+i*.085+.03*R.random(),key(),.13,.4) for i in range(int((b-a)/.085))]
def case(i,g=.45): t=W(i,-.25); k.whip(t,g,.6); p(t+.3,thud(120,.3),.4); p(t+.33,paper(.2),.35); p(t+.32,squeak(.1,1500),.22)
def win(i,j): v=W(i); p(v-.36,whoosh(.32,3000),.4); p(v,echo(gavel(1.2)),1.1); p(v,boom(1.2,46),.8); p(v+.22,cheer(1.1),.42); p(v+.27,thud(90),.7); [p(v+.24+q*.05,coin(1900+300*q),.16) for q in range(4)]; p(v+.3,whoosh(.35,3400),.3); p(v+.72,thud(150,.2),.35); p(v+.3,ding(220-30*j,1.2,3),.16)
case(17); typing(W(18),W(33,-.3)); [p(W(25)+i*.13,squeak(.07,1300+500*R.random()),.22,.3) for i in range(9)]; s=W(29,-.1); p(s,gasp(.35),.35); p(W(31),pop(500),.45)
u=W(33,-.15); k.whip(u,.35,.45); p(u+.25,hinge(.4),.18); p(W(36),pop(380),.4); r=W(40); p(r-.12,pop(260),.5); p(r-.05,rain(W(42)-r+.2),.5); p(r,boom(.8,50),.35); typing(W(36),W(41)); win(42,0)
case(43); p(W(43,.15),breath(.5),.5); p(W(45),ha(150,.16),.4); p(W(45,.25),ha(140,.16),.35); y=W(49,-.12); k.whip(y,.3,.4); p(y+.05,violin(W(52)-y+.15,[659,622,587,523,494,440]),.28); win(53,1)
case(54); p(W(56),squeak(.12,700),.35); b=W(60); k.whip(W(57,-.12),.3,.4); p(b-.05,pop(420),.5); [p(b+i*.13,ding(f,.8,5),.13) for i,f in enumerate((523,523,587,523,698,659))]; p(b+.1,cheer(.8),.2); win(62,2); k.laugh(W(62,.25),W(63,-.15),.3)
# 300
m=W(63,-.2); [p(m+.1+i*.045,thud(110+i*3,.15),.3,(-1)**i*.3) for i in range(int((W(66,.4)-m)/.045))]; p(m,riser(W(66,.4)-m),.35); e=W(66,.4); p(e,boom(1.3,42),.8); p(e,cheer(1.4),.4); k.sparkle(e,(523,659,784,1046),.1)
h=W(70,-.15); k.whip(h,.45,.8,1500); k.steps(h+.2,W(76,-.05),.34,.35); c=W(76); p(c+.05,thud(58),.8); p(c+.05,breath(.6),.5); p(W(79),ding(196,2.,2),.15)
q=W(81,-.1); [p(q+i*.09,ding(f,2.,2.),.09) for i,f in enumerate((392,494,587,784))]; p(W(83),boom(.8,48),.3)
# fired, alone, guilty
f=W(84,-.3); k.whip(f,.5,.45); p(f+.2,thud(160,.25),.7); p(f+.2,paper(.2),.5); x=W(85,.14); p(x-.2,whoosh(.22,4200),.7); p(x,boom(1.4,40),1.1); p(x,thud(70),.9); p(x+.05,fall(.9,1100,260),.3); p(x+.23,crash(1.5,70),1.); [p(x+.15+i*.07,paper(.12),.3,R.random()-.5) for i in range(8)]
a=W(87,-.1); p(a,clank(300,.4),.4); p(a+.02,echo(thud(70)),.5); [p(W(88)+i*.42,heart(),.85) for i in range(4)]; p(W(93),riser(W(94)-W(93)+.05),.35); y=W(94); p(y,boom(1.8,34),1.2); p(y,chord((262,392,523,659),2.6,1.2),.1); p(y+.1,gasp(.5),.7); p(y+.14,gasp(.45),.5,.4)
z=W(95); [p(z+.25+i*.42,cricket(),.3,.4) for i in range(3)]; [p(z+.15+i*.2,step(.4),.16,-.4+i*.15) for i in range(6)]
s=W(96,-.15); k.whip(s,.35,.5); p(s+.2,paper(.5),.6); p(s+.65,thud(130,.3),.4); o=W(99); p(o,echo(boom(.9,50)),.55); p(o,ding(784,1.4,3),.14); d=W(101); p(d-.05,echo(gavel(1.3)),1.2); p(d,boom(1.3,42),.9); k.sparkle(d+.15,(523,659,784,1046),.1)
# missions
t=W(103,-.35); k.whip(t,.55,.6); T0=W(109,.05); k.steps(t+.4,T0-.2,.2,.35)
for i in range(4): c=T0+i*.5; p(c-.16,whoosh(.18,3600),.35); p(c,[pop(420),paper(.22),crash(.5,8,2600),clank(420,.3)][i],.6); p(c,thud(80),.45); k.card(c,i); k.steps(c+.14,c+.42,.13,.3)
k.level(W(114,.22)); k.steps(W(115),W(121,-.2),.24,.32)
r=W(123,.05); k.whip(W(121,-.1),.3,.4); p(r,scratch(.3),.7); p(r,boom(.9,48),.6); p(r+.1,gasp(.35),.4)
w=W(125,-.22); k.whip(w,.5,.55,1600); [p(w+.4+i*.2,paper(.12),.35,.3) for i in range(9)]; k.laugh(W(126,.2),W(130,-.1),.22); p(W(130),boom(1.,42),.7); p(W(130),ding(147,2.,1.8),.2)
e=W(133,-.28); k.whip(e,.6,.8); k.steps(e+.3,W(137,-.1),.16,.32); k.mark2(W(137,-.02)); k.save()
