import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; D=float(sys.argv[2]); m=Mix(D); p=m.put
def surf(d,lo=250,hi=1500,sp=.9): t=T(d); e=.55+.45*np.sin(2*np.pi*t/3.1*sp); x=noise(d); y=(lp(x,lo+hi*e)-lp(x,160))*e; n=min(len(y),9000); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); return y
def horn(d=1.3,f=104): t=T(d); return sum(a*np.sign(np.sin(2*np.pi*f*q*t)) for q,a in ((1,.5),(1.26,.35),(1.5,.3)))*np.minimum(1,np.minimum(t/.12,(d-t)/.25))*.5
def splash(d=.9,hi=5200): t=T(d); return (lp(noise(d),500+hi*np.exp(-t*5))-lp(noise(d),200)*.4)*np.exp(-t*4.2)*np.minimum(1,t/.02)
def motor(d=1.7): t=T(d); e=np.exp(-((t-d*.5)/(d*.22))**2); f=np.where(t<d*.5,150,118); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6+noise(d)*.4,1500)*e
def gull(): t=T(.34); return np.sin(2*np.pi*(1500*t-900*t*t+60*np.sin(2*np.pi*9*t)/9))*np.sin(np.pi*t/.34)**2
def chop(): return clank(240,.25)[:int(SR*.25)]*.5+boom(.25,110)[:int(SR*.25)]
def creak(d=.4): t=T(d); return lp(np.sign(np.sin(2*np.pi*(70*t+90*t*t))),900)*np.sin(np.pi*t/d)
i0=w[72]-.15; i1=w[76]-.1
p(0,surf(i0),.10); p(i1,surf(D-i1-.05),.10)
p(.15,horn(1.5),.16,.35); p(.1,whoosh(.4),.2); p(w[6]-.1,riser(.5),.18); p(w[7],boom(1.2,42),.8); p(w[8]+.35,horn(.9,98),.10,.5)
p(w[9]-.15,whoosh(.4),.4); [p(w[9]+.2+i*.5,gull(),.06,-.4) for i in range(2)]; p(w[12]-.2,whoosh(.35),.35); p(w[12]+.02,clank(500,.2),.3); p(w[14]-.15,whoosh(.4),.35); p(w[17]-.2,whoosh(.45),.4); [p(w[18]+i*.23,tick(1900),.22,.2) for i in range(4)]
p(w[20]-.35,whoosh(.45),.35); [p(w[21]+i*.07,ding(f,1.2,3),.05,-.4) for i,f in enumerate((1318,1568,2093,2637))]; p(w[23]-.2,whoosh(1.4,1700),.45); p(w[25],boom(.6,60),.35)
p(w[29]+.05-.95,motor(1.9),.32); p(w[29]+.12,splash(1.1),.5); p(w[31],boom(.5,64),.35)
p(w[33]-.25,whoosh(.4),.3); [p(w[35]+i*.26,pop(210-14*i),.4) for i in range(7)]; p(w[37],boom(1.,40),.55)
p(w[39]-.15,whoosh(.3),.4); p(w[39],boom(.9,55),.8); p(w[41]-.1,whoosh(.45,2200),.3); p(w[46]-.03,ding(1046,1.4,3),.12); p(w[46]+.05,ding(1568,1.4,3),.10); p(w[46]+.1,clank(1500,.4),.12)
c=w[47]+.06; p(c-.2,whoosh(.25,5000),.45); p(c,chop(),1.1); p(c+.1,creak(),.3); p(c+.5,boom(1.,46),.8); p(c+.5,lp(noise(.5),2200)*np.exp(-T(.5)*7),.4)
q=w[49]+.05; [p(q+i*.075,clank(300+50*i,.15),.3,(i-2)*.2) for i in range(5)]; p(q+.42,ding(1318,.8,5),.10)
p(w[51]-.1,lp(noise(.5),900)*np.sin(np.pi*T(.5)/.5),.4); p(w[51]+.3,splash(.8),.5); [p(w[56]-.05+i*.09,tick(150),.35) for i in range(6)]; [p(w[56]+i*.2,boom(.2,58),.4) for i in range(2)]
p(w[57],whoosh(.4),.45); p(w[58]+.35,splash(.9),.6); s=w[61]+.22; p(w[59]-.1,riser(s-w[59]),.45); p(s-.18,whoosh(.25,6000),.6); p(s,lp(noise(.25),7000)*np.exp(-T(.25)*22),1.3); p(s,boom(1.3,44),1.); p(s+.03,splash(1.4,6500),.8); [p(s+.45+i*.13,pop(700+90*(i%2)),.2) for i in range(4)]
s=w[65]+.32; p(s-.2,whoosh(.27,6000),.55); p(s,lp(noise(.25),7000)*np.exp(-T(.25)*22),1.2); p(s,boom(1.1,48),.9); p(s+.03,splash(1.,6500),.7)
g=w[66]-.1; p(g,whoosh(.6),.55); p(g+.1,splash(1.3),.35); p(g,boom(.6,60),.4); [p(w[69]+i*.05,ding(f,1.,4),.06) for i,f in enumerate((1046,1318,1568))]
ph=[w[70]-.1+i*1.0 for i in range(1)]+[w[72]-.15+i/1.7 for i in range(7)]; [ (p(x+.25,splash(.45,2200),.28), p(x+.2,creak(.25),.07)) for x in ph]
r=noise(i1-i0+.5); r=(lp(r,5200)-lp(r,900)); r[:6000]*=np.linspace(0,1,6000); r[-16000:]*=np.linspace(1,0,16000); p(i0,r,.13); p(i0+.25,thunder(),.55); p(i0+.95,thunder(),.45)
t=T(2.2); p(w[77],(np.sin(2*np.pi*(190*t-34*t*t+3*np.sin(2*np.pi*1.4*t)))+.4*np.sin(2*np.pi*(380*t-68*t*t)))*np.sin(np.pi*t/2.2)**2,.16); [p(w[77]+.3+i*.4,ding(f,2.,2),.03) for i,f in enumerate((523,659,784))]
p(w[82]-.25,whoosh(.6),.4); [p(w[85]-.1+i*.09,tick(700+60*i),.2) for i in range(5)]
[ (p(q,clank(760,.4),.3), p(q+.02,ding(1318+130*i,.7,7),.11)) for i,q in enumerate(json.load(open(H+'/hits.json')))]
lv=w[91]+.12; p(lv,boom(.9,56),.5); p(lv,whoosh(.5),.4); p(lv+.05,splash(.9),.3); [p(lv+i*.06,ding(f,1.2,4),.10) for i,f in enumerate((1046,1318,1568,2093))]
p(w[100]-.25,whoosh(.45),.5); [p(w[100]+.1+i*.4,pop(200),.3) for i in range(3)]; p(w[100]+.3,gull(),.05,.4); p(w[102]-.12,whoosh(.5),.5)
l=w[105]-.15; p(l-.35,riser(.4),.35); p(l,whoosh(.6),.6); p(l,splash(1.),.5); p(l+.13,boom(1.1,46),.7); p(l+.72,boom(1.2,38),.9); p(l+.72,splash(1.5,6000),.8)
p(w[107]-.25,whoosh(.6),.35); p(w[109],chop(),.35); p(w[111]-.8,riser(.8),.22); p(w[111]-.02,boom(1.6,42),.8); [p(w[111]+i*.04,ding(f,2.4,1.8),.06) for i,f in enumerate((523,784,1046,1568))]; p(w[111]+.7,horn(1.2,131),.07)
m.save(sys.argv[1])
