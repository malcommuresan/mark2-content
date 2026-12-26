import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
J=json.load(open(H+'/words.json')); w=[x['s'] for x in J]; w[47]=J[46]['e']+.3; w[118]=J[118]['e']-.28
D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def china(d=.55,n=9,k=1.):   # a plate breaking: a hard click, then porcelain bits ringing
    x=noise(d)*np.exp(-T(d)*42)*1.1; x-=lp(x,1500)
    for i in range(n):
        a=0 if i<3 else int(SR*d*.55*R.random()**1.5); q=ding(1900+3600*R.random(),.22,20+20*R.random())*(.5+.5*R.random())*(.5 if i>3 else .8); q=q[:len(x)-a]; x[a:a+len(q)]+=q
    return x*k*.5
def bigcrash(d=1.9,n=70):
    x=lp(noise(d),5200)*np.exp(-T(d)*5)*1.3+lp(noise(d),500)*np.exp(-T(d)*9)
    for i in range(n):
        a=int(SR*(d-.35)*R.random()**2.1); q=ding(1500+3800*R.random(),.26,14+22*R.random())*(.3+.6*R.random()); q=q[:len(x)-a]; x[a:a+len(q)]+=q*.6
    return x*.62
def rattle(d,k=1.): x=np.zeros(int(SR*d)); [x.__setitem__(slice(i,i+len(q)),x[i:i+len(q)]+q) for i,q in ((int(max(0,SR*d-4000)*R.random()),ding(2300+1700*R.random(),.07,60)[:3000]*.35) for _ in range(int(d*24)))]; return x*k
def step(): t=T(.13); return lp(noise(.13),1500)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6
def gasp(d=.45): t=T(d); n=noise(d); return (lp(n,2600)-lp(n,700))*np.sin(np.pi*(t/d)**.6)**2
def meow(d=.5): t=T(d); f=620+330*np.sin(np.pi*(t/d)**.7); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); return lp(s,1900)*np.sin(np.pi*t/d)**.7*.5
def murmur(d): t=T(d); return (lp(noise(d),620)-lp(noise(d),180))*(1+.5*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*.7*t))
def creak(d=.35): t=T(d); return lp(np.sign(np.sin(2*np.pi*(130*t+160*t*t))),1200)*np.sin(np.pi*t/d)*.4
def scrape(d=.3): t=T(d); return (noise(d)-lp(noise(d),2600))*np.sin(np.pi*t/d)**2*.6
def slip(d=.32): t=T(d); return np.sin(2*np.pi*(500*t+1500*t*t))*np.sin(np.pi*t/d)*.7
def splat(d=.4): t=T(d); return lp(noise(d),900+2200*np.exp(-t*16))*np.exp(-t*13)*1.6
steps=lambda a,b,per,g=.3: [p(a+i*per,step(),g) for i in range(int(max(0,(b-a)/per)))]
p(0,murmur(D),.035)
# hook
steps(.05,W(3,-.1),.27,.45); p(0,boom(1.1,46),.4); p(.0,rattle(W(3)),.35); p(W(1),scrape(.25),.35); p(W(1,.05),whoosh(.6,2600),.35); h=W(3,.12); p(h,china(),1.1); p(h,boom(.6,70),.5); p(h+.08,gasp(),.28); l=W(5,-.1); p(l,whoosh(.4,2400),.5); p(l,rattle(.6),.6); s=W(7,.1); p(s-.12,whoosh(.2,4000),.5); p(s,bigcrash(),1.); p(s,boom(1.4,40),1.); p(s,thunder(1.),.4); p(s+.25,bigcrash(1.2,30),.35,.4); p(s+.5,meow(.4),.12,.5)
# two of you
t=W(9,-.16); p(t,whoosh(.45),.5); p(t+.12,creak(),.35,-.4); p(t+.14,boom(.7,60),.6); steps(t+.15,t+.65,.13,.35); q=W(12,-.04); [p(q+i*.0207,tick(700+34*i),.26,(-1)**i*.35) for i in range(30)]; [p(q+i*.1,ding(1500+90*i,.12,30),.08) for i in range(6)]; p(q+.64,clank(900,.2),.25)
z=W(14,-.12); p(z,whoosh(1.,1800),.7); [p(W(14)+i*.08,tick(1800),.2) for i in range(5)]; p(W(14,.12),boom(.9,52),.6); [p(W(15)+i*.05,ding(f,1.4,3),.06) for i,f in enumerate((523,784,1046))]; p(W(15,-.1),whoosh(1.3,700),.18,.4)
# flawless
p(W(16,-.2),whoosh(.6,3000),.45); b=W(18); [p(b+i*.11,ding(2093*(1+.12*i),.5,8),.05) for i in range(6)]; go=W(19,.3); p(go-.2,whoosh(.6,3600),.45); [p(x,scrape(.4),.22) for x in np.arange(go,W(25),.42)]; [p(W(i),ding(f,.8,6),.12) for i,f in ((21,1046),(23,1174),(25,1318))]; p(W(25,.12),scrape(.3),.3)
p(W(26,.05),pop(420),.4); p(W(26,.1),rattle(.5),.3); c=W(28,.42); p(W(26,.15),slip(c-W(26,.15)),.10); p(c,china(.7,14),1.2); p(c,boom(.7,64),.6); p(c+.07,gasp(.5),.35)
[p(W(29,.2)+i*.5,cricket(),.05,.4) for i in range(3)]; p(W(32),pop(300),.35); p(W(34),riser(W(40,.2)-W(34)),.5); p(W(35),rattle(W(40)-W(35)),.6); [p(W(35)+i*.3,boom(.3,58),.5) for i in range(4)]; [p(W(36)+i*.35,whoosh(.25,5000),.15) for i in range(3)]
k=W(40,.26); p(k-.14,whoosh(.2,4600),.6); p(k,boom(1.5,38),1.); p(k,thunder(1.2),.5); p(k,bigcrash(2.2,90),1.); p(k+.3,bigcrash(1.4,40),.4,-.4); p(k+.45,bigcrash(1.2,30),.3,.5); p(k+.1,gasp(.5),.4)
j=W(43,-.05); p(j,pop(340),.35); p(W(46,-.1),pop(520),.5); [p(W(46)+i*.09,ding(f,.7,6),.07) for i,f in enumerate((784,988,1175,1568))]; [p(W(46,-.1)+i*.39,step(),.3) for i in range(3)]
# restart
for a,sl,sm in ((W(47,-.12),W(48),W(49,.06)),(W(50,-.06),W(51,.2),W(52,.02))): p(a,whoosh(.4,3400),.45); p(a+.05,ding(1318,.9,5),.14); p(a+.2,clank(820,.25),.35); p(a+.02,scrape(.16),.4); p(sl-.03,slip(),.4); p(sl+.05,whoosh(.45,2600),.45); p(sm,boom(1.1,44),.9); p(sm,bigcrash(1.5,50),.8); p(sm+.2,clank(300,.5),.2)
# messy
steps(W(53,-.1),W(56,.1),.24,.4); p(W(53),rattle(.9),.35); e=W(56,.2); p(W(55,.05),slip(.3),.10); p(e,china(),1.); p(e,boom(.5,70),.4); p(e+.06,gasp(.35),.2); [p(W(58,.05)+i*.36,cricket(),.07,.3) for i in range(3)]; g=W(62); p(g+.0,creak(.4),.25); p(g+.2,whoosh(.5,1800),.4); p(g+.62,step(),.8); p(g+.62,boom(.4,72),.35); p(W(64,.15),whoosh(.3,1800),.3); p(W(64,.45),step(),.7); [p(W(64,.45)+i*.06,ding(f,.8,6),.06) for i,f in enumerate((784,1046))]
o=W(69,-.02); p(W(66,-.2),meow(.45),.16,-.2); steps(W(65,.3),o,.25,.35); p(W(66,.08),clank(700,.15),.2); p(o-.28,slip(.28),.12); p(o,splat(),.9); p(o,clank(540,.5),.4); p(o,boom(.5,66),.5)
steps(o+.25,W(72),.25,.35); p(W(71,.2) if W(71)-W(70)<.3 else W(70,.34),china(),.75,-.4); ke=W(72); p(ke-.12,pop(600),.3); p(ke,meow(.3),.12); steps(ke,W(75,.4),.18,.4); p(ke,whoosh(.8,3000),.4); p(ke+.3,china(.5,7),.55,-.5); p(W(73,.3),china(.5,7),.45,-.6); p(ke,rattle(1.6),.4)
# day thirty
p(W(74,-.1),whoosh(.6,2200),.35); [p(W(75)+i*.07,ding(f,1.6,2.6),.07) for i,f in enumerate((523,659,784))]; steps(W(76),W(79),.2,.3); tb=W(79,.08); p(tb,boom(1.,48),.8); p(tb,clank(620,.4),.35); p(tb,rattle(.3),.6); [p(tb+.15+i*.08,ding(2093+200*i,.5,8),.09) for i in range(3)]
v=W(80); p(v,boom(.9,54),.5); [p(v+i*.055,ding(f,2.,2.2),.09) for i,f in enumerate((523,659,784,1046,1318))]; [p(v+.05+.05*i+.03*R.random(),lp(noise(.05),3200)*np.exp(-T(.05)*90),.35*(1-i/34),R.random()-.5) for i in range(32)]; [p(v+i*.24,whoosh(.4,5000),.14) for i in range(3)]; [p(v+.2+i*.24,tick(320),.3,.3) for i in range(5)]
# zero
p(W(82,-.18),whoosh(.8,2600),.55); [p(W(84)+i*.29,scrape(.16),.14,.2) for i in range(5)]; zr=W(88,.02); [p(W(84)+i*.27,step(),.16,-.4) for i in range(6)]; p(zr-.1,tick(2600),.4); p(zr,china(.6,10),.8); p(zr+.02,boom(1.2,42),.8); p(zr+.35,china(.4,6),.35)
# missions
mi=W(89,-.16); p(mi,whoosh(.55,3200),.5); p(mi+.5,creak(),.3,-.3); p(mi+.52,boom(.6,62),.4); c0=W(95,-.05); steps(mi+.4,W(109,-.15),.189,.3); [(p(c0+i*.46,clank(760,.3),.3),p(c0+i*.46+.02,ding(1318+140*i,.6,7),.14),p(c0+i*.46+.15,ding(2600,.12,30),.12)) for i in range(5)]
lv=W(100,.05); p(lv,boom(.8,56),.5); [p(lv+i*.06,ding(q,1.,4),.11) for i,q in enumerate((1046,1318,1568,2093))]; [p(lv+.1+i*.075,tick(900+30*i),.2) for i in range(22)]; ba=W(103,-.02); p(ba,slip(.3),.10); p(ba+.34,china(),.9); p(ba+.36,whoosh(.35,2600),.4); p(ba+.62,step(),.6); p(W(106),riser(W(108)-W(106)),.25); p(W(108),ding(784,1.6,2.4),.1)
# step over it / forever
st=W(109,-.1); p(st,whoosh(.35),.4); p(st+.12,creak(.3),.2); p(st+.45,step(),.9); p(st+.45,boom(.7,52),.6); p(W(111,.2),step(),.7)
f=W(113,.1); p(f-.05,whoosh(.45,1800),.45); p(f,boom(1.3,38),.6); sw=.604; [p(f+.05+i*sw,scrape(.42),.42,.2) for i in range(4)]; [p(f+.3+i*sw,china(.3,4),.13,.3) for i in range(3)]; p(f,(lp(noise(2.),420)-lp(noise(2.),150))*np.sin(np.pi*T(2.)/2.),.4)
# mark ii
en=W(118,-.2); p(en-.02,whoosh(.6),.5); steps(en+.1,W(122,-.1),.16,.35); k=W(122,-.02); p(k-.8,riser(.8),.24); p(k,boom(1.6,42),.8); [p(k+i*.04,ding(q,2.4,1.8),.07) for i,q in enumerate((523,784,1046,1568))]; [p(k+.05+.05*i+.03*R.random(),lp(noise(.05),3200)*np.exp(-T(.05)*90),.35*(1-i/34),R.random()-.5) for i in range(30)]; p(k+.55,meow(.45),.13)
m.save(sys.argv[1])
