import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def dig(k=1.): t=T(.22); return (lp(noise(.22),2100)*np.exp(-t*22)*1.6+np.sin(2*np.pi*110*t)*np.exp(-t*30)*.7)*k
def toss(k=1.): t=T(.3); return (lp(noise(.3),3400)-lp(noise(.3),700))*np.sin(np.pi*t/.3)**2*.7*k
def step(): t=T(.13); return lp(noise(.13),1500)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6
def splash(d=1.1): t=T(d); return lp(noise(d),900+4200*np.exp(-t*5))*np.exp(-t*3.6)*1.5
def bubble(f=420): t=T(.14); return np.sin(2*np.pi*(f*t+1500*t*t))*np.sin(np.pi*t/.14)
def pluck(f,d=.7): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+2.2*k))/k for k in (1,2,3,4,5))
def horn(d=.7): t=T(d); f=330+190*np.minimum(1,t/.12)-20*np.sin(2*np.pi*7*t); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2100)*np.minimum(1,np.minimum(t/.03,(d-t)/.15))*.6
def yawn(d=.7): t=T(d); return np.sin(2*np.pi*(300*t-110*t*t))*np.sin(np.pi*t/d)*.6+lp(noise(d),900)*np.sin(np.pi*t/d)*.5
def shh(d=.6): t=T(d); return (noise(d)-lp(noise(d),3500))*np.sin(np.pi*t/d)**.6
def wind(d): t=T(d); return (lp(noise(d),460+300*np.sin(2*np.pi*.21*t))-lp(noise(d),160))*np.minimum(1,np.minimum(t/.6,(d-t)/.8))
def coins(d=1.1,n=26): x=np.zeros(int(SR*d)+SR); [x.__setitem__(slice(i,i+len(q)),x[i:i+len(q)]+q) for i,q in ((int(SR*d*R.random()**1.6),ding(2100+1500*R.random(),.3,18)*(.4+.6*R.random())) for _ in range(n))]; return x
digs=lambda t0,t1,per,g=.4,pan=0.: [(p(t0+i*per,dig(),g,pan),p(t0+i*per+.42*per,toss(),g*.45,pan)) for i in range(int(np.ceil((t1-t0)/per)))]
p(0,wind(D),.08)
# hook
p(0,boom(1.2,46),.45); digs(.12,W(2,-.05),.3,.55); [p(q-.05,whoosh(.35,3000),.45) for q in (W(2),W(2,.62))]; [(p(q,dig(),.6),p(q,pop(520),.3)) for q in (W(2,.3),W(2,.94))]; digs(W(2,1.),W(4,-.05),.3,.5); p(W(4,-.02),whoosh(.7,2600),.5); p(W(5,.28),clank(330,.5),.6); p(W(5,.28),boom(.6,62),.6); [p(W(5,.5)+i*.17,ding(1760+220*(i%3),.4,10),.05) for i in range(5)]; p(W(5,.73),clank(500,.2),.25)
# two of you
p(W(6,-.26),whoosh(.4),.4); p(W(6,.04),pop(300),.6); p(W(6,.04),boom(.8,58),.55); p(W(6,.1),ding(1318,1.,4),.09); [p(W(9,-.05)+i*.33,cricket(),.05,.4) for i in range(3)]; p(W(12,.0),clank(760,.6),.4); p(W(12,.02),ding(2093,.9,5),.08)
p(W(13,-.1),whoosh(1.,1800),.65); [p(W(13,.02)+i*.07,tick(700-20*i),.2) for i in range(9)]; [p(W(15,-.05)+i*.07,ding(f,1.8,2.2),.06) for i,f in enumerate((784,988,1175,1568))]; p(W(15,.1),coins(.9,14),.07)
# starter
u=W(18,-.42); p(u-.05,whoosh(.55,3600),.5); digs(u+.3,W(23,-.1),.3,.45); p(W(22,.02),tick(1400),.4); p(W(24,-.02),yawn(),.28); n=W(25,-.02); p(n-.05,whoosh(.5,3200),.5); p(n+.42,step(),.7)
for i,q in enumerate((W(28),W(31),W(34))): p(q-.36*(i>0)-.04,whoosh(.4,3000),.4 if i else .0); p(q-.04,dig(),.75); p(q,boom(.6,60),.5); p(q+.03,pop(500+90*i),.35)
[p(W(28,.28)+i*.571,clank(260,.3),.22) for i in range(2)]; [p(W(31,.06)+i*.16,pluck(f),.2,.2) for i,f in enumerate((196,247,294,392,294,247))]; [p(W(34,.15)+i*.2,tick(520+80*(i%2)),.22) for i in range(6)]
# stubborn
p(W(36,-.25),whoosh(.5,2400),.45); per=.56; digs(W(36),W(44,-.4),per,.6); [p(W(38)+i*per*.999,ding(988+60*i,.5,8),.05) for i in range(4)]
# rock
tr=W(46); digs(W(44),tr-.35,.4,.5); p(W(44,-.1),whoosh(.4,2400),.35); p(tr-.2,whoosh(.22,2600),.35); p(tr,clank(410,1.),1.); p(tr,clank(655,.8),.5); p(tr,boom(.9,60),.7); [p(tr+.05+i*.045,tick(1500),.25*np.exp(-i*.25)) for i in range(8)]; p(tr+.14,shh(),.11,-.4)
tk=tr+.52; p(tk,boom(1.2,44),1.); p(tk,thunder(1.),.5); p(tk,clank(300,.4),.5); digs(tk+.1,W(49,-.15),.24,.45); [p(tk+.15+i*.12,tick(900+40*i),.2) for i in range(10)]
# water
p(W(49,-.02),splash(),.75); p(W(49,-.02),boom(.8,55),.6); [p(W(49,.35)+i*.13,bubble(330+90*(i%4)),.17,(-1)**i*.3) for i in range(6)]
p(W(50,-.06),whoosh(.75,3200),.55); [p(W(50,.05)+i*.16,step(),.4,.3) for i in range(5)]; [p(W(52)+i*.4,cricket(),.05,-.3) for i in range(4)]; p(W(57,.04),boom(.7,58),.75); p(W(57,.04),clank(240,.25),.25); th=W(58,-.12); p(th-.75,toss(),.35); p(th-.3,dig(),.7); p(th-.3,pop(260),.35)
# gold
g=W(60); p(W(58,-.15),whoosh(.5,2200),.45); digs(W(58,.35),g-.5,.3,.5); p(g-.62,riser(.6),.5); p(g,boom(1.5,40),1.); p(g,thunder(1.1),.45); p(g,whoosh(.6),.5); p(g+.42,coins(1.3,44),.17); p(g+.42,boom(.7,60),.6); [p(g+.42+i*.05,ding(f,2.,2.),.08) for i,f in enumerate((523,659,784,1046,1318))]; p(g+.8,horn(),.16,-.4)
# look up / thirty holes
z=W(63,-.08); p(z,whoosh(1.,4200),.75); a=W(64,.1); [p(a+i*.0225,tick(500+45*i),.3) for i in range(30)]; p(a+.68,boom(.9,48),.5); p(W(66,-.12),whoosh(.4),.4); [p(W(66)+i*.09,pop(500+60*i),.2) for i in range(6)]; [p(W(66,-.3)+i*.36,dig(),.35) for i in range(5)]
s=W(69,-.02); p(s-.15,whoosh(.45),.4); [p(s+.12+i*.026,clank(420+26*i,.12),.13,.3) for i in range(30)]; p(W(72,-.05),boom(1.,46),.7); p(W(72,-.05),ding(1046,1.4,3),.1)
# one boot
p(W(73,-.15),whoosh(.5,2200),.4); [p(W(74)+i*.5,yawn(.4),.13) for i in range(3)]; p(W(80,-.2),pop(300),.4); p(W(80),boom(.6,62),.45); [p(W(80,.1)+i*.22,pluck(f,.5),.2) for i,f in enumerate((294,277,262,196))]
# missions
mi=W(84,-.14); p(mi+.12,whoosh(.55,3400),.5); p(mi+.5,dig(),.5); p(mi+.85,clank(700,.4),.3); c0=W(90,.05); [(p(c0+i*.64,dig(),.75),p(c0+i*.64,clank(760,.4),.35),p(c0+i*.64+.02,ding(1318+130*i,.6,7),.11),p(c0+i*.64+.08,whoosh(.25),.22)) for i in range(5)]
l=W(95,.05); p(l,boom(.8,58),.4); [p(l+i*.06,ding(q,1.,4),.10) for i,q in enumerate((1046,1318,1568,2093))]; digs(c0+5*.64,W(107,-.1),.448,.5); p(W(98),riser(W(102)-W(98)),.22); p(W(102),coins(1.,18),.09); p(W(102),ding(784,1.8,2.2),.08)
p(W(103,-.2),whoosh(.35),.4); p(W(104),boom(.9,46),.6)
# forever
f=W(107,.4) if W(108)-W(107)>.5 else W(108,-.1); p(f-.35,whoosh(.45,2000),.45); p(f,wind(1.9),.45); p(f,boom(1.4,38),.6); [p(f+.2+i*.8,dig(),.3) for i in range(2)]; [p(f+.3+i*.42,clank(180,.5),.12) for i in range(3)]
# mark ii
e=W(112,-.22); p(e-.02,whoosh(.6),.5); [p(e+.1+i*.17,step(),.35,.4) for i in range(6)]; k=W(116,-.02); p(k-.8,riser(.8),.24); p(k,boom(1.6,42),.8); [p(k+i*.04,ding(q,2.4,1.8),.06) for i,q in enumerate((523,784,1046,1568))]; p(k,coins(1.4,40),.13); p(k+.35,horn(.8),.14,-.4)
m.save(sys.argv[1])
