import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; D=float(sys.argv[2]); m=Mix(D); p=m.put
def engine(d,f0,f1,k=1.): # soft putt-putt engine whose pitch follows the speed
    t=T(d); f=f0+(f1-f0)*np.clip(t/d*k,0,1)**.7; ph=2*np.pi*np.cumsum(f)/SR; return lp(np.sign(np.sin(ph))*.5+.5*np.sin(ph*.5)+.12*noise(d)[:len(t)],480)*np.minimum(1,np.minimum(t/.12,(d-t)/.18))
def skid(d=.6,f=900): t=T(d); return lp(np.sign(np.sin(2*np.pi*(f*t-260*t*t+6*np.sin(2*np.pi*23*t)))),2600)*np.sin(np.pi*t/d)**.5*.5+lp(noise(d),3000)*np.sin(np.pi*t/d)*.6
def honk(d=.32): t=T(d); return lp(np.sign(np.sin(2*np.pi*392*t))+np.sign(np.sin(2*np.pi*494*t)),1700)*np.minimum(1,np.minimum(t/.02,(d-t)/.05))*.5
def squeak(a=700,b=1300,d=.16): t=T(d); return np.sin(2*np.pi*(a*t+(b-a)*t*t/2/d))*np.sin(np.pi*t/d)
def yell(d=.6): t=T(d); return lp(np.sign(np.sin(2*np.pi*(430*t+60*np.sin(2*np.pi*2.2*t)+5*np.sin(2*np.pi*19*t)))),1900)*np.sin(np.pi*t/d)**.4*.5
def snore(d=.8): t=T(d); return lp(noise(d),520)*(1+np.sign(np.sin(2*np.pi*34*t)))*np.sin(np.pi*t/d)**1.5
def rain(d): t=T(d); return lp(noise(d),5200)*np.sin(np.pi*t/d)**.5
W=lambda i,o=0.: w[i]+o
floor=W(19,-.08); stop=W(25,.15); couch=W(27,.03); tin=W(28,-.26); rn=W(29); turn=W(32); arr=W(39); toss=W(57,-.1); land=toss+.5; grab=W(59); go=grab+.22; kick=W(61); scr=W(63); don=W(66)
# drive
p(0,engine(W(14),58,66),.16); p(.02,boom(1.,46),.45); p(W(6,-.1),whoosh(.4),.35); p(W(6),honk(),.22); p(W(6,.36),honk(.2),.18); p(W(8,-.1),whoosh(.35),.3); p(W(9),pop(620),.35)
p(W(10,-.05),whoosh(.3,3000),.35); p(W(11),clank(420,.3),.35); p(W(11),boom(.4,80),.5); p(W(13,-.05),whoosh(.7,3600),.55); p(W(13),squeak(1300,500,.4),.13)
p(W(14,-.2),ding(1318,.9,4),.09); [p(W(16)+i*.21,pop(420+70*(i%3)),.22) for i in range(4)]; p(W(17),ding(1568,.9,4),.09)
p(floor-.5,riser(.5),.3); p(floor,boom(1.2,44),.8); p(floor,engine(W(23)-floor+.1,70,190),.3); p(floor,skid(.5,1000),.3); p(floor+.05,fire(1.),.35); p(floor,whoosh(.7),.5); p(W(20),yell(.5),.12)
p(W(23,-.02),squeak(500,1500,.25),.14); p(stop-.5,skid(.7,1150),.5); p(stop,boom(.7,56),.6); p(couch-.3,whoosh(.35,2600),.35); p(couch,boom(.6,70),.6); p(couch,lp(noise(.4),1500)*np.exp(-T(.4)*9),.4); [p(couch+.06+i*.07,squeak(300+60*i,240,.09),.1) for i in range(3)]
p(tin,whoosh(.4,2400),.3); p(tin+.4,engine(turn-tin-.4,60,120),.2); p(rn,thunder(1.8),.5); p(rn-.1,rain(turn-rn+1.),.2); p(turn-.15,skid(.8,1050),.5); p(turn,whoosh(.5),.45); p(turn+.1,engine(arr-turn-.2,90,185),.24); [p(turn+.5+i*.45,whoosh(.35,3200),.22) for i in range(5)]
p(arr-.45,skid(.6,900),.45); p(arr,boom(1.1,44),.75); p(arr,clank(240,.5),.2); p(W(41),boom(.8,40),.4)
[p(W(43)+i*.143,tick(1000),.16) for i in range(13)]; p(W(48),snore(.7),.3); p(W(51,-.1),snore(.8),.45); p(W(52,.3),squeak(900,1300,.35),.05); p(W(52,.1),snore(.6),.3)
p(W(53,-.15),ding(784,2.,1.6),.08); p(W(54),ding(1046,2.,1.6),.07); p(W(55,-.05),cricket(),.05,.4)
p(toss-.15,riser(.25),.3); p(toss,whoosh(.6),.6); p(toss,yell(.55),.22); p(land,boom(.8,58),.7); p(land+.03,clank(300,.3),.2); p(grab,clank(760,.35),.4); p(grab,ding(1568,1.2,3),.12); p(grab+.02,boom(.8,52),.5)
p(go,engine(W(67)-go,70,165),.24); p(go,skid(.4,950),.3); [p(kick-.1+i*.13,boom(.22,120),.4) for i in range(5)]; p(scr-.15,yell(.8),.3); p(scr,boom(.7,60),.4)
p(don-.45,whoosh(.6,2600),.35); p(don,ding(1318,1.,4),.1); p(don+.12,ding(1760,1.,4),.08); p(don+.1,squeak(600,1500,.3),.13); p(W(67,-.1),yell(.7),.24)
p(W(70,-.1),pop(300),.4); p(W(70),engine(D-4-W(70),120,130),.12); p(W(72,.1),rain(1.2),.16); p(W(73),ding(1046,1.2,3),.08)
c0=W(79,.28); [(p(c0+i*.735,clank(760,.4),.35),p(c0+i*.735+.02,ding(1318+130*i,.6,7),.11)) for i in range(5)]; p(W(76),whoosh(.5),.3)
b=c0+2*.735+.33; p(b,clank(190,.6),.55); p(b,pop(260),.5); p(b+.05,squeak(1200,500,.4),.12)
l=W(84,.05); p(l,boom(.8,58),.4); [p(l+i*.06,ding(f,1.,4),.10) for i,f in enumerate((1046,1318,1568,2093))]
p(W(91,-.1),whoosh(.4),.35); p(W(92),ding(1760,1.,4),.12); p(W(93,-.15),whoosh(.4),.4); p(W(95),boom(.7,52),.5)
n=W(97,-.12); p(n,whoosh(.6),.5); [p(n+.3+i*.436,squeak(420,560,.18),.12) for i in range(4)]; [p(n+.2+i*.22,ding(f,.4,7),.07) for i,f in enumerate((1046,784,880,698,784,587,659))]; p(W(102),boom(1.2,38),.6)
p(W(103,-.3),whoosh(.7),.5); p(W(107,-.8),riser(.8),.22); p(W(107,-.12),skid(.35,1000),.25); p(W(107,-.02),boom(1.6,42),.8); [p(W(107)+i*.04,ding(f,2.4,1.8),.06) for i,f in enumerate((523,784,1046,1568))]; p(W(108,.1),honk(.2),.14); p(W(108,.35),honk(.3),.14)
m.save(sys.argv[1])
