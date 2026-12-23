import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; m=Mix(float(sys.argv[2])); p=m.put
def growl(d=.9,f=62): t=T(d); return lp(np.sign(np.sin(2*np.pi*(f*t+3*np.sin(2*np.pi*11*t))))*.6+noise(d)*.35, 520)*np.sin(np.pi*t/d)**.6*1.6
def burp(d=.62): t=T(d); return lp(np.sign(np.sin(2*np.pi*(96*t-28*t*t)))*(1+.7*np.sin(2*np.pi*31*t)), 700)*np.sin(np.pi*t/d)**.5
def squeak(a=700,b=1300,d=.16): t=T(d); return np.sin(2*np.pi*(a*t+(b-a)*t*t/2/d))*np.sin(np.pi*t/d)
def gulp(): t=T(.22); return np.sin(2*np.pi*(260*t-420*t*t))*np.exp(-t*12)
def balloon(d=.95): t=T(d); return (lp(noise(d),3800)*.7+.35*np.sin(2*np.pi*(900*t-330*t*t+14*np.sin(2*np.pi*17*t))))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.4
# hook: growling shadow, then a tiny squeak
p(.02,boom(1.,46),.45); p(w[3]-.15,growl(1.5),.4); p(w[6]-.05,boom(1.2,42),.7); p(w[7]-.1,whoosh(.45),.4); [p(w[7]-.05+i*.25,pop(520+80*i),.3) for i in range(3)]; p(w[10],squeak(),.2); p(w[15],ding(1568,1.,4),.08); p(w[15]+.12,ding(2093,1.,4),.06); p(w[15]+.25,squeak(900,1500,.12),.14)
for t0 in (w[19]-.1,w[21]+.02): p(t0-.02,whoosh(.35,3000),.35); p(t0+.42,gulp(),.6); [p(t0+.46+i*.12,tick(300),.3) for i in range(4)]; p(t0+.5,squeak(300,520,.2),.12)
p(w[24]+.08,burp(),.7)
t0=w[26]-.28; p(t0,whoosh(.6),.45); r=w[29]+.02-t0; [p(t0+r*i/5,boom(.4,72-4*i),.35+.06*i) for i in range(1,5)]; [p(t0+r*(.2+.2*i),squeak(260,500,.18),.12) for i in range(3)]
c=w[29]+.02; p(c,boom(1.1,48),.8); p(c,lp(noise(.5),2600)*np.exp(-T(.5)*8),.45); [p(c+.05+i*.06,clank(300+90*i,.2),.12) for i in range(3)]
j=w[33]-.22; p(j,whoosh(.6),.45); [p(j+.15+i*.16,boom(.4,54),.45) for i in range(3)]; p(w[35]-.3,whoosh(.4,2200),.4); l=w[36]-.02; p(l,boom(1.6,36),1.); p(l,lp(noise(.9),1800)*np.exp(-T(.9)*5),.5); [p(l+.1+i*.09,clank(210+40*i,.3),.12) for i in range(4)]; p(l+.5,growl(.7,48),.18)
p(w[41]-.25,whoosh(.5),.4); p(w[44],pop(700),.25); p(w[47],pop(420),.3); [p(w[47]+.1+i*.05,ding(f,1.2,3),.06) for i,f in enumerate((1046,1318,1568,2093))]
g=w[51]+.12; p(g-.2,growl(.4,55),.3); p(g,whoosh(.3,5000),.6); p(g+.28,tick(200),.5); p(w[53],gulp(),.9); p(w[53]+.02,boom(.5,60),.5); [p(w[53]+.12+i*.13,tick(240),.35) for i in range(4)]
p(w[55]-.3,whoosh(.8,1800),.4); [p(w[56]+i*.5,cricket(),.05,.4) for i in range(3)]; p(w[59],boom(.6,60),.5); p(w[59]+.1,squeak(520,300,.4),.12)
p(w[62]-.15,whoosh(.45),.4); [p(w[62]+.35+i*1.2,lp(noise(.3),1500)*np.sin(np.pi*T(.3)/.3),.18) for i in range(2)]; p(w[66],boom(.4,80),.55); p(w[67],ding(1318,.8,5),.10); [p(w[67]+.05+i*.2,tick(1100),.2) for i in range(4)]
s=w[70]-.3; p(s,growl(1.1,88),.75); p(s,squeak(500,1500,.8),.2); p(s,boom(1.2,44),.7); b=w[72]-.22; p(b,whoosh(.35),.3); [p(b+.15+i*.2,squeak(900,620,.15),.13) for i in range(4)]
h=w[73]+.02; p(h,pop(300),.6); p(h,balloon(),.42); p(h+.1,boom(.8,58),.4); p(h+.35,ding(784,1.4,3),.07); p(h+.95,pop(620),.45); p(h+1.0,squeak(1000,700,.1),.16)
p(w[75]-.15,whoosh(.4),.3); [ (p(w[i]-.05,pop(380),.35), p(w[i]+.3,clank(420+140*k,.25),.28)) for k,i in enumerate((81,83,85))]
p(w[86]-.25,whoosh(.6),.45); [p(w[89]-.1+i*.09,tick(700+60*i),.2) for i in range(5)]
CH=json.load(open(H+'/hits.json')); [ (p(q,clank(760,.4),.35), p(q+.02,ding(1318+130*i,.6,7),.11)) for i,q in enumerate(CH)]
lv=w[96]+.1; p(lv,boom(.8,58),.4); [p(lv+i*.06,ding(f,1.,4),.10) for i,f in enumerate((1046,1318,1568,2093))]
p(w[102]-.2,whoosh(.45),.4); p(w[102]+.1,growl(.5,70),.22); p(w[102]+.15,clank(900,.4),.14); q=w[105]-.12; p(q,whoosh(.6),.55); p(q+.2,boom(1.2,40),.6); p(q+.3,growl(1.1,50),.3); [p(q+.45+i*.28,boom(.25,90),.25) for i in range(3)]
p(w[110]-.35,whoosh(.65),.5); p(w[114]-.8,riser(.8),.22); p(w[114]-.02,boom(1.6,42),.8); [p(w[114]+i*.04,ding(f,2.4,1.8),.06) for i,f in enumerate((523,784,1046,1568))]
m.save(sys.argv[1])
