import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
J=json.load(open(H+'/words.json')); w=[x['s'] for x in J]; w[3]=1.68
D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def hum(d): t=T(d); return .22*np.sin(2*np.pi*50*t)+.12*np.sin(2*np.pi*100*t+.4)+lp(noise(d),300)*1.2                   # empty prison
def wind(d): t=T(d); return (lp(noise(d),700)-lp(noise(d),180))*(.6+.4*np.sin(2*np.pi*.23*t))
def step(k=1.): t=T(.16); return (lp(noise(.16),1900)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6)*k
def grass(): t=T(.14); return (noise(.14)-lp(noise(.14),1800))*np.exp(-t*30)*.6+np.sin(2*np.pi*80*t)*np.exp(-t*36)*.6
def drip(): t=T(.16); return np.sin(2*np.pi*(1500*t-2600*t*t))*np.exp(-t*38)
def scratch(d=.22): t=T(d); return (noise(d)-lp(noise(d),3400))*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*46*t))*.7
def links(d=.4,n=9,k=1.): x=np.zeros(int(SR*d)+4000); [x.__setitem__(slice(a,a+len(q)),x[a:a+len(q)]+q) for a,q in ((int(SR*d*R.random()),ding(1500+2300*R.random(),.09,46)*(.3+.6*R.random())) for _ in range(n))]; return x*k
def hinge(d=1.): t=T(d); f=210+120*np.sin(2*np.pi*1.1*t)+260*(t/d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2300)*np.sin(np.pi*t/d)**.7*(.6+.4*np.sin(2*np.pi*27*t))*.42
def snore(d=.8): t=T(d); return lp(noise(d),520)*(.5+.5*np.sign(np.sin(2*np.pi*32*t)))*np.sin(np.pi*t/d)*1.6
def siren(d): t=T(d); f=620+340*np.sin(2*np.pi*1.05*t-1.2); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2600)*np.minimum(1,np.minimum(t/.05,(d-t)/.5))*.5
def ha(f=230,d=.13): t=T(d); return lp(np.sign(np.sin(2*np.pi*f*t*(1-.25*t/d))),1500)*np.sin(np.pi*t/d)*.6+lp(noise(d),1800)*np.sin(np.pi*t/d)*.4
def bird(): t=T(.16); return np.sin(2*np.pi*(2600*t+3600*t*t*np.sin(40*t)))*np.sin(np.pi*t/.16)
def squeak(d=.12): t=T(d); return np.sin(2*np.pi*(1900*t+2600*t*t))*np.sin(np.pi*t/d)*.5
steps=lambda a,b,per,g=.3,f=step: [p(a+i*per,f(),g,(-1)**i*.12) for i in range(int(max(0,(b-a)/per)))]
# rooms
x=hum(D); t=T(D)[:len(x)]; ins=np.zeros(len(x)); 
for a,b in ((-1,W(61,.1)),(W(98,-.2),W(111,-.2))): ins=np.maximum(ins,np.clip((t-a)/.3,0,1)*np.clip((b-t)/.3,0,1))
p(0,x*ins,.20); p(0,wind(D)[:len(x)]*(1-ins),.16); [p(q,drip(),.10,.5) for q in (.35,1.35,3.95,5.35,6.45,10.75,11.95,12.85)]
# hook: the padlock was open all along
p(.05,links(.4,6),.14); p(.9,squeak(),.12,.3); a=W(4); p(W(3),riser(a-W(3)),.35); p(a-.12,whoosh(.35,3600),.5); p(a,boom(1.3,40),1.); p(a,clank(520,.6),.6); [p(a+.35+i*.42,links(.16,3),.16) for i in range(4)]; p(W(7),ding(392,1.4,2.6),.16); p(W(7),clank(900,.25),.3)
# same same same
b=W(9,-.18); p(b,whoosh(.45),.45); p(b+.2,hinge(.35),.25); p(W(10),lp(noise(.3),700)*np.exp(-T(.3)*14),.8); p(W(11,-.1),whoosh(.5,1800),.4); p(W(12),squeak(.2),.07); p(W(13,-.1),whoosh(.5),.4); [p(q,scratch(.16+.1*R.random()),.42,.2) for q in np.arange(W(15,-.1),W(20,.6),.23)]; p(W(20),boom(.8,50),.4)
# nobody's coming
k=W(21,-.2); steps(k,k+.5,.17,.3); p(k+.45,pop(520),.35); p(k+.5,ding(1568,.7,6),.10); p(W(26),pop(260),.25); p(W(27,-.18),whoosh(.7,1500),.4); [(p(W(27,.05)+i*.13,clank(300,.18),.5,(5-i)*.15-.3),p(W(27,.05)+i*.13,boom(.35,70),.4)) for i in range(6)]
# the guard
q=W(29,-.2); p(q,whoosh(.55),.4); [p(z,snore(.75),.40) for z in (W(28,.35),W(30),W(32,.15),W(33,.75))]; p(W(34,-.35),links(.2,3),.1); p(W(34,-.3),slip:=whoosh(.4,3000),.3); p(W(34),squeak(),.15); y=W(35); p(y,boom(1.2,44),.8); p(y,ding(1046,1.4,3),.2); p(y+.02,ding(1318,1.4,3),.14); h=W(38,-.05); p(h,whoosh(.25,3000),.4); p(h+.1,pop(150),.8); p(h+.12,boom(.7,62),.5)
# get up, push
u=W(41); p(u-.12,whoosh(.4,2800),.5); p(u+.26,step(1.6),.7); p(u+.05,links(.4,9),.25); g=W(43); p(g-.05,step(1.5),.5); p(g,clank(210,.6),.9); p(g,boom(.9,52),.9); p(g+.05,links(.3,6),.3); p(W(45),links(.2,3),.14); o=W(46,.05); p(o,hinge(1.0),.75); p(o+.76,clank(240,.8),.9); p(o+.76,boom(1.,46),.6); [p(o+.2+i*.06,ding(f,2.2,1.9),.08) for i,f in enumerate((523,659,784,1046))]
# walk past the laughs
v=W(49); steps(v,W(59,-.1),.31,.42); [p(z,links(.25,5),.12,-.3) for z in np.arange(v,W(59),.4)]; p(W(50,.7),snore(.7),.2,-.2)
for i in range(26): z=W(51,.1)+i*.105+.03*R.random(); (z<W(59,-.15)) and p(z,ha([230,310,190][i%3]*(1+.1*R.random())),.34,[-.5,.5,.1][i%3])
# alarm
l=W(59,-.1); p(l-.04,clank(420,.3),.6); p(l,siren(W(69)-l),.34); p(l,boom(1.,48),.8); r=W(60); p(r-.05,whoosh(.4,4000),.5); steps(r,W(63,-.05),.215,.6); [p(z,links(.2,5),.18,-.3) for z in np.arange(r,W(63),.23)]; p(W(61,-.35),whoosh(.5,2600),.4); p(W(61),clank(180,.5),.4,.3); p(W(61),boom(.6,60),.5); p(W(62),whoosh(.4,3600),.4)
[p(W(63,.1)+i*.48,(lp(noise(.4),1700)-lp(noise(.4),500))*np.sin(np.pi*T(.4)/.4)**2,.4) for i in range(3)]; p(W(63,.8),lp(noise(.4),500)*np.exp(-T(.4)*12)*2,.5,-.5); p(W(66),ding(784,1.,4),.14); f=W(68); [p(f+i*.05,ding(q,2.4,1.8),.10) for i,q in enumerate((523,659,784,1046,1318))]; p(f,boom(1.1,48),.5)
# the wall
steps(W(69),W(72,-.1),.25,.45); c=W(72); [p(c+i*.68,whoosh(.5,2200),.45,(-1)**i*.4) for i in range(2)]; p(c,links(1.,16),.2); h=W(75,-.02); p(h-.1,whoosh(.55,3200),.7); p(h+.1,links(.45,14),.3); p(h+.5,boom(1.3,42),.9); p(h+.5,clank(260,.7),.8); p(h+.55,links(.4,10),.3); p(h+1.05,links(.2,5),.25)
k=W(76,-.05); p(k,boom(.7,60),.5); [(p(k+i*.105,step(),.35),p(k+i*.105,links(.08,2),.2)) for i in range(9)]; p(k,riser(1.1),.4); j=k+1.14; p(j,whoosh(.55,4200),.7); p(j+.1,noise(.3)*np.sin(np.pi*T(.3)/.3)**2*.4,.25); p(j+.5,lp(noise(.4),900)*np.exp(-T(.4)*14)*2,.8); p(j+.5,boom(.9,54),.7); [p(j+.1+i*.06,ding(q,2.4,1.7),.08) for i,q in enumerate((392,523,659,784,1046))]
# missions on the road
steps(j+.6,W(94,-.1),.19,.38,grass); [p(j+.8+i*.47+.2*R.random(),bird(),.06,R.random()-.5) for i in range(8)]
for i in range(5): z=36.42+i*.44; p(z,clank(760,.3),.35); p(z+.02,ding(1318+140*i,.6,7),.17)
lv=W(88,.2); p(lv,boom(.9,54),.6); [p(lv+i*.06,ding(q,1.,4),.12) for i,q in enumerate((1046,1318,1568,2093))]; p(W(94,-.15),whoosh(1.,2600),.6); [p(W(94,.2)+i*.033,tick(700+30*i),.16) for i in range(20)]; p(W(97),ding(784,1.8,2.2),.18); p(W(97),boom(.8,50),.4)
# or rot
n=W(98,-.22); p(n,whoosh(.8,3000),.6); p(n+.65,squeak(),.2,.4); p(n+.85,squeak(),.2,.4); p(W(101),whoosh(.5,1500),.4); p(W(102),boom(1.2,36),.6); [p(z,drip(),.14,.5) for z in (W(101,.2),W(104,.1))]; p(W(103),hinge(.5),.3); s=W(109); p(s-.1,hinge(.6),.6); p(s,boom(1.4,38),1.); p(s,clank(230,.8),.9); p(s+.3,hinge(.5),.35)
# mark ii
e=W(111,-.28); p(e,whoosh(.85,2600),.6); steps(e+.3,W(115,-.1),.17,.3,grass); q=W(115,-.02); p(q-.8,riser(.8),.26); p(q,boom(1.6,42),.8); [p(q+i*.04,ding(f,2.4,1.8),.07) for i,f in enumerate((523,784,1046,1568))]; [p(q+.05+.05*i+.03*R.random(),lp(noise(.05),3200)*np.exp(-T(.05)*90),.35*(1-i/34),R.random()-.5) for i in range(30)]; p(q+.5,squeak(),.15,-.3)
m.save(sys.argv[1])
