import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; w[58]=w[57]+.55; w[59]=w[57]+1.35; D=float(sys.argv[2]); m=Mix(D); p=m.put; W=lambda i,o=0.: w[i]+o
def step(k=1.): t=T(.13); return (lp(noise(.13),1500)*np.exp(-t*34)*1.5+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6)*k
def slam(): t=T(.8); return np.sin(2*np.pi*(58*t+90*(1-np.exp(-t*30))/30))*np.exp(-t*7)+lp(noise(.8),1800)*np.exp(-t*20)*1.3+.25*np.sin(2*np.pi*41*t)*np.exp(-t*3)
def bell(f=880,d=1.8): t=T(d); return sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in [(1,1,2.2),(1.51,.6,3),(2.02,.5,3.6),(2.74,.4,5),(4.1,.25,8)])+.4*(noise(d)-lp(noise(d),3000))*np.exp(-t*70)
def punch(k=1.): t=T(.5); return (np.sin(2*np.pi*(74*t+150*(1-np.exp(-t*40))/40))*np.exp(-t*12)*1.2+lp(noise(.5),2600)*np.exp(-t*30)*1.7+(noise(.5)-lp(noise(.5),1800))*np.exp(-t*80)*.7)*k
def crowd(d,k=1.): # a hall full of people
    t=T(d); n=noise(d); x=(lp(n,1500)-lp(n,420))*(1+.25*np.sin(2*np.pi*3.1*t)+.15*np.sin(2*np.pi*5.3*t)); return x*np.minimum(1,np.minimum(t/.25,(d-t)/.6))*k
def snore(d=.9): t=T(d); return lp(noise(d),520)*(1+np.sign(np.sin(2*np.pi*31*t)))*np.sin(np.pi*t/d)**1.5
def yawn(d=1.): t=T(d); return np.sin(2*np.pi*(210*t+70*np.sin(np.pi*t/d)*t))*np.sin(np.pi*t/d)*.5+lp(noise(d),800)*np.sin(np.pi*t/d)*.5
def alarm(d=.5): t=T(d); return (np.sin(2*np.pi*2100*t)+.6*np.sin(2*np.pi*2750*t))*(np.sin(2*np.pi*24*t)>0)*.6
def glass(d=.9): t=T(d); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k)*(t>o) for f,k,o in [(2400,9,0),(3300,12,.03),(4100,10,.07),(5200,14,.1),(2900,8,.16)])*.3+(noise(d)-lp(noise(d),2500))*np.exp(-t*12)*.8
def squeak(a=700,b=1300,d=.16): t=T(d); return np.sin(2*np.pi*(a*t+(b-a)*t*t/2/d))*np.sin(np.pi*t/d)
def buzz(d=.3): t=T(d); return lp(np.sign(np.sin(2*np.pi*165*t)),900)*np.minimum(1,np.minimum(t/.01,(d-t)/.03))*.6
def poof(d=1.3): t=T(d); return lp(noise(d),500+3600*np.exp(-t*7))*np.exp(-t*3.4)*1.6
def paper(d=.12): t=T(d); return (noise(d)-lp(noise(d),2400))*np.sin(np.pi*t/d)**2
def heart(): t=T(.16); return np.sin(2*np.pi*(62*t-60*t*t))*np.exp(-t*20)
def wind(d): t=T(d); return (lp(noise(d),460+300*np.sin(2*np.pi*.21*t))-lp(noise(d),160))*np.minimum(1,np.minimum(t/.4,(d-t)/.6))
n1,n4,n7,n8,n9,st=W(16,.02),W(20,.06),W(24,.02),W(48,.02),W(52,.04),W(53)
# hook
p(0,crowd(W(25)),.13); p(0,boom(1.3,42),.5); p(.02,bell(),.12); p(W(2,-.1),whoosh(.6,2600),.4); [p(W(3)+i*.436,squeak(620,900,.12),.05,.3) for i in range(3)]; [p(W(3)+i*.436,step(),.3,.3) for i in range(5)]; p(W(6),boom(1.2,44),.85); p(W(7,-.05),whoosh(.4),.4); p(W(7),crowd(.9),.2)
# replay: the softest knock-out ever
r=W(8,-.14); p(r-.05,riser(.16),.4); [p(r+i*.03,tick(1700-60*i),.2) for i in range(6)]; bo=W(9,.05); p(bo-.2,whoosh(.25,1400),.25); p(bo,squeak(900,1500,.18),.3); p(bo+.03,pop(300),.25); p(bo+.5,poof(.5),.16); p(bo+.82,step(),.6)
tk=W(13,-.05); p(tk-.2,whoosh(.5,1800),.4); p(tk+.05,poof(.6),.2); [p(tk+.2+i*.14,ding(f,.9,5),.06) for i,f in enumerate((1318,1175,1046,784))]; p(tk+.72,squeak(500,800,.12),.12,.3); p(tk+.72,step(),.4,.3)
# the count
for q,nxt in ((n1,.9),(n4,1.4),(n7,.9),(n8,.9),(n9,.9)): p(q-.32,whoosh(.32,3400),.35,-.3); p(q,slam(),1.); p(q,boom(1.2,40),.6); p(q+.01,bell(660,1.3),.13); [p(q+.4+i*.25,tick(1250 if i%2 else 1000),.3,-.3) for i in range(int(nxt/.25))]
[p(q,snore(),.24,-.2) for q in (n1+.45,)]; p(W(20,.75),yawn(1.),.28,.4); p(W(22,.2),snore(.8),.22,-.2)
y=W(25,-.25); [(p(y+i*.085,paper(),.35,(-1)**i*.3)) for i in range(14)]; p(y,whoosh(1.1,2200),.35)
# corner
c=W(30,-.1); p(c,whoosh(.6),.45); p(c+.3,wind(W(41)-c-.3),.3); p(W(34),clank(210,.8),.35); p(W(34),boom(.8,46),.45); [p(W(34,.35)+i*.33,cricket(),.05,.4) for i in range(2)]; p(W(35,-.1),whoosh(.7,1500),.35); [p(W(36)+i*.5,tick(1100),.22,-.2) for i in range(3)]; p(W(38),snore(.9),.18,.5)
# getting up
k=W(41,-.1); p(k,whoosh(.45),.35); p(k+.1,poof(.5),.15); p(W(44),step(),.8); p(W(44),boom(.7,52),.5); [p(W(44,.4)+i*.42,heart(),.8) for i in range(7)]; [p(W(47)+i*.09,tick(300),.16) for i in range(5)]; rp=W(49); p(rp+.1,clank(170,.6),.45); p(rp+.1,whoosh(.3),.3); p(rp+.25,squeak(180,260,.5),.16)
p(st-.55,riser(.55),.6); p(st,boom(1.6,38),1.); p(st,thunder(1.),.3); p(st,whoosh(.7),.6); p(st+.02,crowd(3.2),.3); p(st+.05,bell(880,2.),.2); p(st+.03,squeak(900,1600,.2),.12,.4)
# hit back
g=W(55,.06); p(g,punch(),.65); p(st+3.,crowd(W(77)-st-3.4),.15)
a=W(57); p(a-.05,whoosh(.4,3000),.35,.3); p(a+.02,alarm(.58),.13,.2); j=w[58]+.06; p(j-.1,whoosh(.15,5000),.45); p(j,punch(1.1),1.); p(j,clank(840,.6),.6); [p(j+.06+i*.07,clank(900+170*(i%4),.2),.15) for i in range(6)]
h=w[59]; p(h-.1,whoosh(.4,2400),.4,.4); [p(h+.1+i*.3,buzz(.2),.18,.2) for i in range(2)]; [p(h+.05+i*.11,ding(1760+200*(i%3),.25,14),.06,.3) for i in range(5)]; q=W(60,.06); p(q-.12,whoosh(.18,5000),.5); p(q,punch(1.2),1.); p(q,glass(),.7); p(q+.02,boom(.8,46),.6); p(q+.05,crowd(.9),.2)
v=W(62); [p(v+.0+i*.11,squeak(600,850,.08),.05,.3) for i in range(5)]; [p(v+.7+i*.2,ding(f,1.,4),.05,.2) for i,f in enumerate((1046,1318,1568,1318,1046))]; up=W(68,.08); p(up-.6,riser(.55),.5); p(up-.08,whoosh(.25,5200),.6); p(up,punch(1.3),1.1); p(up,boom(1.5,36),1.); p(up+.05,squeak(700,1900,.18),.15); p(up+.2,boom(1.7,34),1.); p(up+.2,poof(1.7),.9); p(up+.2,thunder(1.2),.3); p(up+.3,crowd(1.6),.34); p(up+.6,bell(880,1.6),.18); p(up+.85,bell(880,1.6),.15); p(up+1.1,bell(880,1.6),.12)
p(W(69),wind(2.4),.12); p(up+1.5,step(),.4); p(W(76,-.3),ding(1568,1.4,3),.07); p(W(76),ding(2093,1.4,3),.06)
# missions
mi=W(77,-.16); p(mi,whoosh(.65,3600),.5); p(mi+.56,step(),1.); p(mi+.56,boom(.5,60),.4); c0=W(83,.05); [p(mi+.7+i*.17,step(),.3) for i in range(int((c0-mi-.8)/.17))]
for i in range(8): b=c0+i*.62; p(b-.08,whoosh(.12,4800),.3); p(b,punch(),.75); p(b+.02,ding(1318+110*i,.6,7),.10); p(b+.05,clank(240,.4),.16); [p(b+.2+e*.19,step(),.25) for e in range(2)]
l=W(88,.05); p(l,boom(.8,58),.4); [p(l+i*.06,ding(f,1.,4),.10) for i,f in enumerate((1046,1318,1568,2093))]; p(W(92),bell(880,1.2),.14)
# soft... or fight
s=W(96,-.12); p(s,whoosh(.5,2000),.4); p(s+.4,wind(1.5),.16); p(s+.45,snore(.9),.26,-.3); p(s+1.3,snore(.7),.2,.3); [p(s+.4+i*.3,ding(f,1.2,3.4),.045) for i,f in enumerate((1046,988,784,659))]; f=W(101,-.06); p(f-.02,whoosh(.45),.5); p(f+.2,crowd(W(107)-f+.3),.3); [p(f+.2+i*.21,heart(),.8) for i in range(3)]
for q,k in ((W(103,.02),1.),(W(105,.04),1.15),(W(106,.08),1.35)): p(q-.08,whoosh(.14,5200),.45); p(q,punch(k),1.); p(q,boom(1.1,42),.7*k); p(q,poof(.9),.5)
# mark ii
e=W(107,-.2); p(e,whoosh(.6),.4); p(e,clank(120,.9),.25); [p(e+i*.16,step(),.35,-.2+.1*i) for i in range(5)]; z=W(111,-.02); p(z-.8,riser(.8),.24); p(z,boom(1.6,42),.85); [p(z+i*.04,ding(q,2.4,1.8),.06) for i,q in enumerate((523,784,1046,1568))]; p(z,crowd(2.4),.32); p(z+.02,bell(880,2.),.13); p(z+.3,bell(880,2.),.11); p(z+.6,bell(880,2.),.09)
m.save(sys.argv[1])
