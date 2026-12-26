import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
J=json.load(open(H+'/words.json')); w=[x['s'] for x in J]; w[28]-=.22
D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def hiss(d,f=5200): t=T(d); n=noise(d); return (n-lp(n,f*.5))*np.minimum(1,np.minimum(t/.15,(d-t)/.2))*.5      # falling sand
def waves(d): t=T(d); return (lp(noise(d),900)-lp(noise(d),200))*(.35+.65*np.sin(np.pi*t/d)**2)
def gull(d=.5): t=T(d); f=1500+500*np.sin(np.pi*(t/d)**.6)-600*(t/d)**3; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*.5+np.sin(4*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*.2
def sandhit(d=.45,k=1.): t=T(d); return (lp(noise(d),2600)*np.exp(-t*13)*1.4+np.sin(2*np.pi*70*t)*np.exp(-t*22)*.8)*k
def step(): t=T(.13); return lp(noise(.13),1500)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6
def glasshit(k=1.): t=T(.6); return (sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in ((820,.7,9),(1930,.5,13),(3270,.35,18),(5150,.2,26)))+.7*noise(.6)*np.exp(-t*90))*k
def crackle(d=.5,n=16): x=np.zeros(int(SR*d)+4000); [x.__setitem__(slice(a,a+len(q)),x[a:a+len(q)]+q) for a,q in ((int(SR*d*R.random()),(noise(.03)*np.exp(-T(.03)*160)+ding(3000+2600*R.random(),.03,60)[:len(T(.03))])*(.5+.6*R.random())) for _ in range(n))]; return x
def shatter(d=2.3,n=95):
    x=lp(noise(d),7000)*np.exp(-T(d)*6)*1.3
    for i in range(n): a=int(SR*(d-.4)*R.random()**2); q=ding(2200+4600*R.random(),.32,12+18*R.random())*(.3+.6*R.random()); q=q[:len(x)-a]; x[a:a+len(q)]+=q*.55
    return x*.65
def claw(): t=T(.05); return np.sin(2*np.pi*1500*t)*np.exp(-t*120)+.4*noise(.05)*np.exp(-t*200)
def muffled(d=.5): t=T(d); f=330+140*np.sin(np.pi*t/d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),420)*np.sin(np.pi*t/d)*.8
def rumble(d): t=T(d); return lp(noise(d),120)*3*np.minimum(1,np.minimum(t/.2,(d-t)/.4))
# the beach
hg=W(6,-.02); p(0,waves(2.2),.32); p(0,waves(2.8),.1); p(.1,gull(),.13,.5); p(.42,gull(.35),.09,.6); u=W(1,.12); p(u,pop(700),.35); p(u,clank(1200,.15),.12); p(W(2,.1),hiss(W(10)-W(2)),.10,.35); [p(W(3)+i*.14,claw(),.22,.4) for i in range(3)]; p(W(5,.0),ding(2200,1.2,4),.08)
p(hg-.05,whoosh(.8,1800),.7); f=W(8,.02); p(f,boom(1.6,38),1.); p(f,glasshit(),.35); p(f+.03,ding(660,2.2,1.8),.14); p(f,rumble(1.),.4)
# grains
g=W(10,-.22); p(g,whoosh(.55,2600),.45); p(g,hiss(W(15)-g+.4),.2); [p(g+.25+i*.22,ding(1175+110*(i%5),.35,12),.08,(-1)**i*.4) for i in range(7)]; p(W(15,-.1),whoosh(.5,2000),.4); p(W(21,-.05),boom(1.,46),.45); [p(W(20)+i*.05,tick(420-20*i),.25) for i in range(7)]
# ankles waist neck
p(W(22),hiss(W(31)-W(22)),.13,.3)
for i,(q,k) in enumerate(((W(22),.8),(W(25),.95),(W(28,-.02),1.1))): p(q-.12,whoosh(.3,1500),.4); p(q,sandhit(.7),.8*k); p(q,boom(.9,58-8*i),.7*k)
[p(W(23)+i*.17,pop(900+120*(i%3)),.13,.2) for i in range(6)]; [p(W(26)+i*.13,(noise(.09)-lp(noise(.09),2500))*np.sin(np.pi*T(.09)/.09),.22) for i in range(6)]; p(W(29),pop(300),.4); [p(W(29,.1)+i*.33,cricket(),.06,-.3) for i in range(2)]
# nobody
p(W(31,-.1),whoosh(.6,2000),.45); [p(W(31,.4)+i*.4,muffled(),.3) for i in range(3)]; [p(W(33)+i*.085,claw(),.2,.1+.1*i) for i in range(8)]; p(W(35,-.08),whoosh(1.,1500),.7); p(W(36,.1),boom(1.4,40),.4); [p(W(36)+i*.21,ding(523*(1-.07*i),1.,4),.05) for i in range(4)]; p(W(35),hiss(1.5,8000),.1)
# move
a=W(41,.02); p(a-.3,whoosh(.35,4200),.6); p(a,boom(1.2,44),1.); p(a,rumble(1.8),.55); p(a,sandhit(.5),.6); 
for i,q in enumerate((W(42,.02),W(44,.02))): p(q-.1,whoosh(.2,3000),.5); p(q,sandhit(.55),1.); p(q,boom(.8,56),.7); p(q,clank(300,.25),.15)
p(W(47),hiss(.95,3000),.55); p(W(47),lp(noise(.7),900)*np.exp(-T(.7)*5),.5); s=W(52); p(s,sandhit(.5),.8); p(s+.02,whoosh(.5,2400),.4); p(s+.35,step(),.7)
al=W(55); p(al,riser(W(59)-al),.35); [p(W(56)+i*.06,ding(784*(1.0595**i),.4,9),.05,(-1)**i*.4) for i in range(14)]; l=W(61,-.08); p(l,boom(1.1,46),.8); [(p(l+i*.045,sandhit(.25),.45),p(l+i*.045,ding(1046*(1.0595**(i*2)),.7,7),.09)) for i in range(8)]
c=W(62,-.03); h=W(63,-.08); [p(c+i*(h+.3-c)/8,step(),.65) for i in range(8)]; [p(c+i*(h+.3-c)/8,ding(1318+90*i,.2,18),.06) for i in range(8)]; p(c,whoosh(.4),.35)
# glass
p(W(66),glasshit(),.22); p(W(67),lp(noise(.5),800)*np.sin(np.pi*T(.5)/.5),.35)
for i,q in enumerate((W(68,.1),W(71,.1),W(73,.1))): p(q-.24,whoosh(.24,3600),.5); p(q,glasshit(),.75+.12*i); p(q,boom(1.,52-5*i),.9); p(q+.02,crackle(.25+.12*i,8+6*i),.4)
[p(W(70)+i*.16,boom(.25,60),.45) for i in range(4)]
k=W(74,-.02); p(k,crackle(.95,34),.5); p(k+.28,glasshit(),.4); p(k+.45,crackle(.7,30),.5); b=W(77,.06); p(b-.7,riser(.7),.55); p(b,shatter(),1.); p(b,boom(1.8,36),1.); p(b,thunder(1.2),.55); p(b+.1,hiss(2.2,2600),.55); p(b+.1,waves(2.2),.6); p(b+.05,whoosh(1.1,3000),.6); p(b+.62,sandhit(.6),.9); p(b+.62,boom(.8,60),.5); p(b+.4,gull(.4),.1,.4)
# castle
mi=W(78,-.2); p(mi+.1,whoosh(.6,2600),.4); c0=W(84,-.06); [(p(c0+i*.43,sandhit(.35),.8),p(c0+i*.43,boom(.45,66),.5),p(c0+i*.43+.03,ding(1318+140*i,.6,7),.14)) for i in range(5)]
lv=W(89,.02); p(lv,boom(.8,56),.5); [p(lv+i*.06,ding(q,1.,4),.11) for i,q in enumerate((1046,1318,1568,2093))]; [p(lv+.2+i*.09,claw(),.18,-.4) for i in range(4)]; gn=W(93); p(gn,riser(W(95)-gn),.2); [p(gn+i*.05,ding(1568+60*(i%9),.25,16),.05,R.random()-.5) for i in range(24)]; [p(W(95)+i*.05,ding(f,1.8,2.2),.08) for i,f in enumerate((523,784,1046))]
# the neighbour
ge=W(96,-.16); p(ge,whoosh(.55,2200),.45); o=W(99,-.02); [p(ge+.3+i*.37,glasshit(),.26,-.2) for i in range(max(1,int((o-ge-.35)/.37)))]; p(o-.1,hiss(W(103)-o),.4,.2); [p(o+i*.242,glasshit(),.34,-.2) for i in range(int((W(103,-.2)-o)/.242))]; bu=W(102,.02); p(bu,boom(1.6,36),1.); p(bu,sandhit(.8),1.); p(W(103,-.33),tick(300),.5)
# mark ii
en=W(103,-.2); p(en-.02,whoosh(.6),.5); [p(en+.1+i*.16,step(),.35,.3) for i in range(6)]; q=W(107,-.02); p(q-.8,riser(.8),.24); p(q,boom(1.6,42),.8); [p(q+i*.04,ding(f,2.4,1.8),.07) for i,f in enumerate((523,784,1046,1568))]; p(q,waves(1.8),.2); p(q+.6,gull(.4),.09,.4); [p(q+.3+i*.1,claw(),.16,-.4) for i in range(5)]
m.save(sys.argv[1])
