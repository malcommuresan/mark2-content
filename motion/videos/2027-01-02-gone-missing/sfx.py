import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def bark(f=420): t=T(.16); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f+260*np.sin(np.pi*t/.16))/SR)),1600)*np.sin(np.pi*t/.16)*.6+lp(noise(.16),1500)*np.sin(np.pi*t/.16)*.4
def mega(d=.5): t=T(d); f=250+60*np.sin(2*np.pi*4*t); return (lambda x: x-lp(x,500))(lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),2600))*(.5+.5*np.sign(np.sin(2*np.pi*7*t)))*np.sin(np.pi*t/d)**.3*.5
def sniff(): t=T(.1); return (noise(.1)-lp(noise(.1),2400))*np.sin(np.pi*t/.1)**2*.6
def clap4(d): # party beat, four on the floor
    x=np.zeros(int(SR*d)+SR); per=.48
    for i in range(int(d/per)): a=int(i*per*SR); q=boom(.4,55); x[a:a+len(q)]+=q; b=int((i+.5)*per*SR); h=(noise(.06)-lp(noise(.06),5000))*np.exp(-T(.06)*70); x[b:b+len(h)]+=h*.5
    return lp(x[:int(SR*d)],2600)
def drip(f=900): t=T(.2); return np.sin(2*np.pi*(f*t+1400*t*t))*np.exp(-t*26)*.6
def ping(f=1318): x=ding(f,.5,9); y=ding(f*1.5,.4,9); a=int(SR*.08); x[a:a+len(y)]+=y; return x
def anvil(): return clank(980,.7)*.8+ding(1480,.7,5)*.5
def paper(d=.3): t=T(d); return (noise(d)-lp(noise(d),2600))*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*61*t))*.6
def rip(d=.35): t=T(d); return (noise(d)-lp(noise(d),1900))*(.4+.6*(np.sin(2*np.pi*(40+90*t/d)*t)>0))*np.exp(-t*3)*.9
def gush(d): t=T(d); return (lp(noise(d),3200)-lp(noise(d),600))*np.exp(-t*1.6)*.7
def saw(d,f=48): t=T(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f+150*(t/d)**1.5)/SR)),700)*np.sin(np.pi*t/d)**.5*.5
def drone(d): t=T(d); return sum(np.sin(2*np.pi*f*t) for f in (55,82.5,110.4))*.2*np.sin(np.pi*t/d)**.4
LK=W(8,-.2); GO=W(28,-.05); L1=GO+.78; L2=W(42,-.25); L3=W(52,-.25); UP=W(56,-.2); LT=W(69,-.15); KP=W(72,-.12); MN=W(74,-.2); SH=W(78,-.05); RI=W(82,-.05); LA=W(97,.1); E0=W(126,-.2)
k.bed(wind(k.D,500,160),.16); [p(.3+i*1.3,cricket(),.05,(-1)**i*.6) for i in range(3)]
b=clap4(L1-LK+.1); t=T(len(b)/SR); g=W(22,-.2)-LK; muff=lp(b,240)*1.6; x=b.copy(); i0=int(g*SR); x[i0:]=muff[i0:]; p(LK,x,.42)
# hook
p(0,mega(.6),.45,-.4); p(.7,mega(.5),.35,-.4); [p(.35+i*.28,sniff(),.3,-.2) for i in range(6)]; p(.4,clank(210,.3),.3); p(W(2),boom(1.4,40),1.); p(W(3),boom(1.,46),.6); q=W(4,-.1); k.whip(q,.35,.45); p(q+.12,scratch(.3),.25); p(W(6),thud(120,.25),.7); p(W(6),paper(.25),.5); p(W(7),thud(110,.25),.6); p(W(7,.35),bark(),.35,-.3); p(W(7,.55),bark(450),.3,-.3)
# the week
k.whip(LK,.5,.6); [p(W(i,o),pop(f),.45,c) for i,o,f,c in ((12,0,520,-.4),(13,0,600,.4),(14,0,700,0),(15,0,560,.4),(16,0,640,-.4),(18,0,760,0),(19,0,820,-.3),(21,0,900,.3))]; [p(W(i),ping(f),.14,c) for i,f,c in ((12,1046,-.4),(13,1318,.4),(14,1568,0),(15,1175,.4),(16,1396,-.4))]; p(W(13),cheer(1.2),.3); p(W(21),boom(.9,48),.5); p(W(16,.2),cheer(1.),.25)
s=W(22,-.2); k.whip(s,.4,.5,1600); p(W(23),boom(1.5,34),.7); p(W(23),ding(262,2.2,1.8),.14); p(s+.5,paper(.3),.25)
# the hatch
o=W(24,-.15); k.whip(o,.4,.45); p(o+.15,hinge(.5),.5); p(o+.15,scratch(.35),.3); p(o+.5,clank(150,.8),.9); p(o+.5,boom(1.1,42),.6); p(GO,slip(.25,420,900),.35); p(GO+.15,fall(.65,1200,320),.35); p(GO+.15,whoosh(.65,2600),.6); p(GO+.68,clank(130,.9),.7); p(L1,thud(50,.7),1.2); p(L1,boom(1.3,38),.9)
# one: silence
k.bed(drone(k.D),.0); p(L1+.1,drone(L2-L1),.4); [p(L1+.7+i*.83,drip(820+120*(i%3)),.16,.4) for i in range(4)]; p(W(32),breath(.5),.3); [p(W(34)+i*.3,squeak(.05,2600),.06,.1) for i in range(5)]; p(W(38),ping(1568),.07); p(W(41),whoosh(.5,2400),.3); p(W(41),pop(300),.35)
# two
k.whip(L2,.45,.6); p(L2+.3,clank(900,.12),.3); [p(W(44)+i*.52-.05,breath(.3),.5,-.3) for i in range(2)]; [p(W(44)+i*.52+.1,thud(100,.2),.35,-.3) for i in range(2)]; r=W(46,-.1); p(r,slip(.2,500,1000),.25); [p(r+.15+i*.16,paper(.14),.35) for i in range(4)]; f=W(48,-.1); p(f,squeak(.2,1200),.2,.2); p(f+.22,clank(420,.5),.9,.2); p(f+.24,gush(1.6),.3,.2); p(f+.26,fall(.3,900,400),.3); p(f+.54,thud(56,.6),1.2,.1); p(f+.54,boom(.9,44),.6); n=W(50,-.15); k.whip(n,.2,.4,1500); [p(n+.15+i*.28,drip(1300),.1,.3) for i in range(3)]; p(W(51),squeak(.09,2400),.25,.3)
# three
k.whip(L3,.45,.6); p(L3+.2,rumble(1.9,140),.4); per=.38; 
def hits(a,b,per,g): 
    import math
    i=math.ceil((a-.92*per)/per)
    while i*per+.92*per<b: x=i*per+.92*per; p(x,anvil(),g); p(x,thud(95,.25),g*.9); i+=1
hits(L3+.3,UP+.1,.38,.5); B=W(54,-.1)+.05; p(B,boom(1.2,42),.8); p(B,ding(784,.9,5),.16); p(B+.38,boom(1.,46),.6); p(B+.38,ding(988,.9,5),.16)
# theories
k.whip(UP,.5,.7); [p(UP+.15+i*.526,thud(70,.3),.5) for i in range(10)]; [p(UP+.15+i*.526,clank(260,.2),.16) for i in range(10)]
for i,f in ((61,-.3),(63,0),(65,.3)): x=W(i,-.15); k.whip(x,.25,.35); p(x+.1,pop(560+80*((i-61)//2)),.55,f); p(x+.12,ping(1046),.1,f)
p(W(64),coin(1500),.15); p(W(68),chord((147,175,220),1.3,2.4),.07); p(W(62),squeak(.12,1500),.12)
k.whip(LT,.5,.7); [p(LT+.2+i*.17,ha([250,330,210][i%3],.1),.12,[-.3,.1,.3][i%3]) for i in range(6)]; hits(LT+.3,KP,.38,.2); k.whip(KP,.35,.45); hits(KP+.05,MN,.17,.45); [(p(KP+.05+i*.17,ding(660*1.122**i,.7,6),.13),p(KP+.05+i*.17,thud(120,.15),.5)) for i in range(5)]; p(KP+.1,riser(MN-KP),.4)
# morning
k.whip(MN,.4,.7); [p(MN+.5+i*.21,squeak(.08,2500+300*(i%3)),.1,.5-.2*i) for i in range(5)]; d=RI-SH; p(SH,rumble(d+.25,120),1.3); p(SH,saw(d),.35); [p(SH+.1+i*.11,clank(300+90*(i%4),.15),.18,(-1)**i*.3) for i in range(int(d/.11))]; [p(SH+.15+i*.13,paper(.2),.22,(-1)**i*.5) for i in range(6)]; p(RI-.7,riser(.7),.6)
p(RI,boom(2.,34),1.4); p(RI,crash(1.5,26,3000),.8); p(RI,thunder(1.8),.4); [p(RI+.1+i*.07,stone(.3),.25,R.random()*1.2-.6) for i in range(10)]; p(RI+.05,fall(.6,1300,600),.25,-.5); p(RI+.55,thud(80),.6,-.6); p(RI+.58,thud(85),.6,.6); k.sparkle(W(83),(523,659,784,1046),.12)
h=W(86,-.45); k.whip(h+.2,.3,.45); [p(h+.1+i*.13,step(),.3,.3-.1*i) for i in range(5)]; p(W(89),paper(.25),.45); p(W(92),scratch(.06),.15); g=W(94,-.12); k.whip(g,.25,.35); p(W(95),ding(330,1.6,2.5),.15); v=W(96,-.1); p(v,paper(.12),.4); p(v+.15,rip(.4),.9)
p(LA,boom(1.6,36),1.2); p(LA,rumble(1.25,170),1.); p(LA,saw(1.2,60),.5); p(LA,whoosh(1.2,3800),.7); [p(LA+.1+i*.1,clank(200+40*i,.2),.2) for i in range(10)]; p(LA+.05,fall(.8,1400,300),.25,.5); p(LA+1.13,thud(48,.7),1.); k.sparkle(LA+1.1,(523,784,1046,1318,1568),.13); p(LA+1.05,cheer(1.),.3)
# missions: the lift goes up, floors light up
m=W(100,-.25); k.whip(m,.5,.7); T0=W(106,-.15)
for i in range(4): c=T0+i*.54; k.card(c,i); p(c,clank(1900,.12),.35); p(c,chord((262*1.26**i,330*1.26**i,392*1.26**i),.9,3.4),.07); (i<3) and p(c+.12,saw(.42,90),.3)
k.level(T0+2.04); p(T0+2.04,slip(.3,420,1100),.25); p(T0+2.4,thud(90),.5); p(T0+2.3,cheer(1.1),.4); q=W(112,.05); k.whip(q,.4,.8); [p(q+.1+i*.05,tick(900+40*i),.2) for i in range(18)]; p(q+1.1,ding(1568,1.6,3),.2); p(W(115),boom(1.2,42),.6)
# missing tonight / average
g=W(117,-.15); k.whip(g,.5,.6); p(g+.44,thud(100,.3),.9); p(g+.44,paper(.3),.6); p(W(118,.2),breath(.5),.25); a=W(120,-.1); k.whip(a,.45,.5); p(a+.1,lp(clap4(E0-a),400),.6); p(W(122),boom(1.5,38),1.1); p(W(123),chord((110,117,138),1.5,2.),.1); p(a+.5,pop(300),.5); p(W(125),boom(1.4,34),.9); [p(W(123)+i*.3,ha(140,.2),.14,(-1)**i*.4) for i in range(3)]
k.whip(E0,.5,.75); k.steps(E0+.3,W(130,-.1),.16,.3); k.mark2(W(130,-.02)); p(W(130,.1),cheer(1.4),.35); [p(W(130,.15)+i*.196,(noise(.05)*np.exp(-T(.05)*90)),.16,.4) for i in range(9)]; k.save()
