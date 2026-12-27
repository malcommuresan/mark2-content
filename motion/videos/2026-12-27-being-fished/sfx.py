import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
J=json.load(open(H+'/words.json')); w=[x['s'] for x in J]; w[81]=33.72; SPL=32.34
D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def deep(d): t=T(d); return lp(noise(d),240)*(1+.4*np.sin(2*np.pi*.21*t))*2+.10*np.sin(2*np.pi*55*t)                 # under the sea
def surf(d): t=T(d); return (lp(noise(d),1300)-lp(noise(d),260))*(.4+.6*np.sin(np.pi*((t*.42)%1))**2)
def blip(f=420,d=.09): t=T(d); return np.sin(2*np.pi*(f*t+f*5*t*t))*np.sin(np.pi*t/d)
def bub(t0,n=8,d=.7,g=.13): [p(t0+d*R.random(),blip(260+620*R.random(),.05+.07*R.random()),g*(.5+.5*R.random()),R.random()*1.2-.6) for _ in range(n)]
def splash(d=1.1,k=1.): t=T(d); return (lp(noise(d),900+5200*np.exp(-t*5))*np.exp(-t*4.2)*1.5+np.sin(2*np.pi*(62*t+30*(1-np.exp(-t*20))/20))*np.exp(-t*9)*.9)*k
def reel(d=.6): t=T(d); return sum((np.exp(-((t-i*.026)%99)*320)*(t>=i*.026)*np.sin(2*np.pi*2600*(t-i*.026))) for i in range(int(d/.026)))*.6
def twang(f=196,d=.7): t=T(d); return np.sign(np.sin(2*np.pi*f*t*(1+.05*np.exp(-t*9))))*np.exp(-t*6)*.35+np.sin(2*np.pi*f*2*t)*np.exp(-t*5)*.4
def zip_(d=.6): t=T(d); return np.sin(2*np.pi*(220*t+900*t**2/d))*np.sin(np.pi*(t/d)**.6)*.5+(noise(d)-lp(noise(d),2500))*np.sin(np.pi*t/d)*.3
def squawk(d=.28): t=T(d); f=520-240*t/d+60*np.sin(2*np.pi*38*t); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2100)*np.sin(np.pi*t/d)**.6*.5
def bell(): t=T(1.1); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in ((880,.7,5),(1770,.45,7),(2660,.25,10)))*(.65+.35*np.sin(2*np.pi*17*t))
def snip(): t=T(.16); return (noise(.16)-lp(noise(.16),3000))*(np.exp(-t*60)+.8*np.exp(-abs(t-.07)*130))+.5*clank(2100,.35)[:len(t)]
def cash(): x=np.zeros(int(SR*.9)); a=clank(900,.2); x[:len(a)]+=a; b=ding(2093,.7,6); i=int(SR*.12); x[i:i+len(b)]+=b*.6; return x
def creak(d=.35): t=T(d); return lp(np.sign(np.sin(2*np.pi*(130*t+160*t*t))),1200)*np.sin(np.pi*t/d)*.4
def step(): t=T(.13); return lp(noise(.13),1500)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6
def notif(i=0): t=T(.3); return (np.sin(2*np.pi*(1046+130*i)*t)+.5*np.sin(2*np.pi*(1568+130*i)*t))*np.exp(-t*16)*.6
def strokes(a,b,per=.5,g=.2): [p(x,whoosh(.36,1300),g) for x in np.arange(a,b,per)]
x=deep(D); t=T(D)[:len(x)]; up=np.zeros(len(x))
for a,b in ((2.1,4.55),(W(36,-.25),W(48,-.1)),(W(73,.5),SPL+.8),(W(110),W(115,-.1))): up=np.maximum(up,np.clip((t-a)/.25,0,1)*np.clip((b-t)/.25,0,1))
p(0,x*(1-.75*up),.30); p(0,surf(D)[:len(x)]*up,.20)
# hook
bub(.1,14,1.6); [p(.3+i*.42,tick(1500),.12) for i in range(4)]; p(.9,notif(),.07); f=W(5); p(f-.7,riser(.7),.3); p(f-.03,twang(150),.6); p(f,boom(1.1,44),.8); p(f+.03,reel(.75),.45); p(f+.05,zip_(.5),.3); bub(f,26,.8,.16); p(f+.12,squawk(),.10,.4)
# dive
dv=W(9,-.12); p(3.15,whoosh(.6),.45); [p(3.35+i*.13,step(),.4,(-1)**i*.3) for i in range(3)]; p(dv-.25,creak(.25),.25); [(p(dv+.1*i-.05,whoosh(.35,3800),.35),p(dv+.1*i+.52,splash(.9),.6,(i-1)*.4)) for i in range(3)]; bub(dv+.6,20,.7)
tr=W(12,-.17); p(tr,whoosh(.8,2400),.6); [p(W(13)+i*.07,ding(q,1.6,2.6),.10) for i,q in enumerate((523,659,784,1046))]; p(W(13),boom(.8,52),.35); p(W(13,.5),creak(.3),.15)
# bored
b=W(14,-.3); p(b,whoosh(.7,2600),.5); bub(b+.4,8,.8); [p(W(17,.0)+i*.09,ding(2093+260*i,.5,8),.07) for i in range(5)]; p(W(17,-.3),reel(.4),.2); [p(W(19)+i*.21,blip(620+60*(i%2),.1),.16) for i in range(7)]
u=W(22); p(u-.14,whoosh(.2,4400),.6); p(u,pop(190),.9); p(u+.03,boom(.7,70),.8); bub(u,18,.5,.16); g=W(23); p(g-.02,twang(170),.7); p(g,zip_(.7),.5); p(g,boom(1.,46),.6); p(g+.02,reel(.6),.4); bub(g,30,.8,.15)
# smart
p(W(24,-.22),whoosh(.6,2200),.5); bub(W(24),6,1.); p(W(26),blip(300,.12),.2); p(W(29,-.2),creak(.3),.3); p(W(29),clank(420,.3),.3); p(W(32),riser(W(34)-W(32)),.22)
h=W(34,.06); p(h,bell(),.4); [p(h+.12+i*.13,notif(i),.13,(-1)**i*.5) for i in range(7)]; [p(h+.05+i*.035,tick(1200+20*i),.14) for i in range(18)]; g=W(35); p(g-.02,twang(170),.7); p(g,zip_(.7),.5); p(g,boom(1.,46),.65); p(g+.02,reel(.6),.4); bub(g,30,.8,.15); p(g,bell(),.2)
# the boat
z=W(36,-.3); p(z,whoosh(.85,3600),.6); p(z+.45,splash(.7),.4); p(W(38),squawk(),.14,.3); [p(W(41)+i*.36,creak(.3),.12,-.3) for i in range(5)]; [p(W(42)+i*.17,blip(900,.05),.08,.2) for i in range(6)]; p(W(44),notif(2),.1); q=W(47); p(q,splash(.35),.35); p(q,clank(520,.4),.5); p(q+.1,cash(),.55); p(q+.35,squawk(),.13,.3)
# focused, tempted
p(W(48,-.25),whoosh(.9,2200),.6); strokes(W(48,.2),W(52),.5,.16); bub(W(48,.2),10,1.4)
for i,o in ((54,0),(56,1),(58,2)): p(W(i,-.4),reel(.35),.25,(-.4,0,.4)[o]); p(W(i),ding((1046,1318,784)[o],.9,5),.16); p(W(i),pop(420),.25)
p(W(59,-.1),whoosh(.4,1500),.3); [p(W(59)+i*.36,boom(.3,56),.5) for i in range(3)]; p(W(62),whoosh(.35,3200),.45); strokes(W(62),W(65,-.1),.3,.3); bub(W(62),16,.6)
# he looks at the line
p(W(65,.05),reel(.6),.2); bub(W(66),6,1.); p(W(71),notif(),.10); p(W(72,-.05),riser(W(73)-W(72)),.35); p(W(73,-.12),whoosh(.9,3600),.65); strokes(W(73),W(75,.2),.2,.25); bub(W(73),24,.9); p(W(75,.05),ding(392,1.2,3),.2)
g=W(77); p(g,twang(120,.9),.7); p(g,boom(.6,60),.6); p(g+.15,creak(.5),.4,.4)
g=W(80); p(g-.1,whoosh(.3,3000),.5); p(g,twang(90,.8),.7); p(g,boom(1.,48),.9); p(g+.05,zip_(.9),.35,.3); p(g+.15,squawk(.4),.2,.4); bub(g,18,.6)
p(SPL-.03,splash(1.9),1.3); p(SPL,boom(1.6,38),1.); p(SPL+.2,splash(1.2),.6,.4); [p(SPL+.55+i*.07,splash(.22),.22,.3) for i in range(8)]; bub(SPL+.1,40,1.2,.16)
v=W(81); p(v-.4,whoosh(.5,1600),.3); [p(v+i*.12,blip(180,.2),.2,.3) for i in range(3)]; q=W(83,.0); p(q,clank(380,.4),.3); [p(q+.05+i*.08,ding(r,.8,6),.10) for i,r in enumerate((784,988,1318))]; bub(v,10,1.)
# missions
mi=W(85,-.3); p(mi,whoosh(.8,2400),.55); strokes(mi+.2,W(91,-.6),.3,.2); d0=W(91); p(d0-.52,creak(.35),.45); p(d0-.4,boom(1.,50),.7); [p(d0-.4+i*.05,ding(r,2.,2.2),.09) for i,r in enumerate((523,659,784,1046,1318))]; [p(d0-.3+i*.05,pop(500+80*i),.2) for i in range(4)]
for i in range(4): c=d0+.32+i*.29; p(c,clank(760,.3),.35); p(c+.02,ding(1318+160*i,.6,7),.17); p(c-.12,whoosh(.2,3000),.25)
lv=W(96,.12); p(lv,boom(.9,54),.6); [p(lv+i*.06,ding(r,1.,4),.12) for i,r in enumerate((1046,1318,1568,2093))]; [p(lv+.5+i*.09,pop(440+90*i),.22) for i in range(4)]; k=W(101); p(k,twang(262,.8),.4); p(k,ding(1568,1.6,2.6),.18); bub(k,16,1.)
# cut, menu
c=W(106,-.28); p(c,whoosh(.6,2600),.5); s=W(108,.05); p(s-.1,scr:=whoosh(.12,6000),.4); p(s,snip(),1.); p(s,boom(.8,60),.6); p(s+.03,twang(240,.4),.35); bub(s,18,.9); o=W(110,-.27); p(o,whoosh(.65,3200),.6); p(o+.35,splash(.6),.3); [p(W(111)+i*.14,tick(2400),.12) for i in range(8)]; p(W(114),clank(1200,.5),.35); p(W(114,.1),squawk(),.22,.4); p(W(114),boom(.7,56),.4)
# mark ii
e=W(115,-.3); p(e,whoosh(.8,2400),.6); bub(e+.3,20,.8); n=W(119,-.02); p(n-.8,riser(.8),.26); p(n,boom(1.6,42),.8); [p(n+i*.04,ding(r,2.4,1.8),.07) for i,r in enumerate((523,784,1046,1568))]; bub(n,40,1.6,.14)
m.save(sys.argv[1])
