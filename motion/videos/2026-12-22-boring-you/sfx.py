import sys, json, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../..')
from sfxlib import *
w=[x['s'] for x in json.load(open(H+'/words.json'))]; m=Mix(float(sys.argv[2])); p=m.put
p(.55,clank(520),.35); p(w[7],whoosh(.95),.6); p(w[10],ding(1046,1.4,3),.12); p(w[11]-.4,whoosh(.8,2600),.5); [p(w[11]+i*.17,pop(420+90*i),.4,(i-1.5)*.3) for i in range(4)]
t=w[21]-.1; n=0
while t<w[30]-.1: p(t,clank(560+60*(n%3),.2),.16,-.3+.2*(n%2)); t+=.105; n+=1
p(w[23],whoosh(.5),.3); p(w[25],boom(.7,60),.45); p(w[26],pop(300),.3); p(w[29]-.05,whoosh(.4,5200),.5); f=fire(2.1); f[-6000:]*=np.linspace(1,0,6000); p(w[29]-.05,f,.16); p(w[31],pop(260),.3); p(w[34],boom(1.,48),.6); p(w[34]-.03,lp(noise(.8),2600)*np.exp(-T(.8)*5),.3)
p(w[35]-.4,whoosh(.55),.5); [p(w[35]-.3+i*.055,tick(210+40*(i%4)),.32,(i%5-2)*.25) for i in range(14)]; [p(w[42]+i*.3,pop(620),.16,(-1)**i*.4) for i in range(3)]; p(w[44]+.14,boom(.35,90),.35)
p(w[45]-.3,whoosh(.5),.45); [p(w[46]+i*.21,ding(1900+300*(i%3),.18,22),.06,.3) for i in range(9)]; [p(w[51]-.1+i*.12,tick(1300),.28) for i in range(5)]; p(w[54]+.15,boom(.35,90),.35)
p(w[55]-.3,whoosh(.55),.45); [p(q+.1,clank(700,.5),.42) or p(q+.12,ding(1318,.7,6),.07) for q in (w[58],w[60],w[60]+.22,w[60]+.44,w[60]+.66,w[65],w[68],w[71],w[97]+.35)]
[p(w[62]+.42+i*.36,cricket(),.05,.4) for i in range(3)]; p(w[64]-.32,whoosh(.5),.4)
d=w[76]-w[64]+.2; r=noise(d); r=(lp(r,5200)-lp(r,900)); r[:4000]*=np.linspace(0,1,4000); r[-9000:]*=np.linspace(1,0,9000); p(w[64]-.15,r,.13)
[p(q,thunder(),g) for q,g in ((w[64]+.02,.55),(w[67]-.1,.4),(w[70],.45),(w[73]+.1,.3))]; [p(q,whoosh(.45,3000),.35) for q in (w[66]+.2,w[69]+.2)]
p(w[73]-.1,riser(w[76]-w[73]+.05),.3); p(w[76],boom(1.,55),.4); [p(w[76]+i*.05,ding(f,1.6,2.4),.05) for i,f in enumerate((784,988,1175,1568))]; p(w[80],whoosh(.9,2200),.45); p(w[82]-.15,whoosh(.6),.45)
[p(w[87]-.1+i*.07,tick(700+60*i),.2) for i in range(7)]; [p(w[84]+.55+i*.84,ding(1318+130*i,.5,8),.09) for i in range(5)]; lv=w[92]+.02; p(lv,boom(.8,58),.4); [p(lv+i*.06,ding(f,1.,4),.10) for i,f in enumerate((1046,1318,1568,2093))]
p(w[100]-.25,whoosh(.55),.5)
for i in range(4):
    q=w[100]-.05+i*.62
    if q<w[105]-.4: [p(q+j*.075,clank(600,.15),.13) for j in range(6)]; p(q+.5,lp(noise(.3),2500)*np.exp(-T(.3)*9),.28); p(q+.5,boom(.4,70),.3)
p(w[105]-.45,whoosh(.65),.5); p(w[107],tick(180),.4); p(w[109]-.8,riser(.8),.22); p(w[109]-.02,boom(1.6,42),.8); [p(w[109]+i*.04,ding(f,2.4,1.8),.06) for i,f in enumerate((523,784,1046,1568))]
m.save(sys.argv[1])
