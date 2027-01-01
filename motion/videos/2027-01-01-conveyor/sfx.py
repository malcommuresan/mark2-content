import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../..')
from sfxkit import *
k=Kit(__file__,sys.argv); p,W=k.p,k.W
def servo(d=.45,a=260,b=520): t=T(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)),1800)*np.sin(np.pi*t/d)**.5*.35
def squelch(): t=T(.28); return lp(noise(.28),900+1400*np.abs(np.sin(2*np.pi*9*t)))*np.exp(-t*9)*1.6+np.sin(2*np.pi*(240*t-300*t*t))*np.exp(-t*14)*.5
def gun(): t=T(.16); return (clank(520,.16)*.8+noise(.16)*np.exp(-t*60)+np.sin(2*np.pi*120*t)*np.exp(-t*30))*(.6+.4*np.sign(np.sin(2*np.pi*44*t)))
def zap(d=.45): t=T(d); return lp(np.sign(np.sin(2*np.pi*(90+40*np.sin(2*np.pi*23*t))*t)),3200)*np.exp(-t*5)*.5+(noise(d)-lp(noise(d),3000))*np.exp(-t*8)*.5
def imp(d=.6): t=T(d); f=520+160*np.sin(2*np.pi*6.5*t); return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1500)*np.sin(np.pi*t/d)*.3
def tape(d=.35): t=T(d); return (noise(d)-lp(noise(d),1700))*np.sin(np.pi*t/d)*(.7+.3*np.sin(2*np.pi*90*t))*.6
def slam(): return thud(48,.7)*1.1+np.pad(clank(140,.5),(0,len(T(.7))-len(T(.5))))*.6
def down(d=1.3): t=T(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(190*np.exp(-t*2.6)+14)/SR)),900)*np.exp(-t*1.6)*.7
def up(d=.6): t=T(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(20+170*(t/d)**2)/SR)),900)*(t/d)*.5
stop=W(93,.1); bk=W(121,-.25); end=W(131,-.3)
k.bed(rumble(k.D,130),.17,[(0,stop),(bk,end)]); k.bed(lp(np.sign(np.sin(2*np.pi*55*T(k.D))),420),.05,[(0,stop),(bk,end)])
def belt(a,b,per=.28): [p(a+i*per,tick(300+40*(i%2)),.3,(-1)**i*.3) or p(a+i*per+.09,clank(900,.07),.07,(-1)**i*.3) for i in range(int((b-a)/per))]
belt(0,W(20)); belt(W(26,.25),W(29)); belt(W(35,.32),W(38)); belt(W(43,.5),W(66)); belt(W(66),stop,.16)
# hook
p(.02,slam(),.6); p(.02,boom(1.2,44),.6); [p(.25+i*.37,squeak(.06,1500),.1,.2) for i in range(8)]; f=W(3); p(f,boom(1.5,36),1.1); p(f,ding(147,1.8,2),.2); p(W(4),servo(.5),.25); k.whip(W(6,-.1),.35,.5); [p(W(7)+i*.16,pop(520+60*(i%3)),.14) for i in range(6)]
l=W(11,-.12); k.whip(l,.35,.45); p(l+.1,fall(.5,900,500),.14); g=W(13,-.05); k.whip(g,.3,.35); p(g+.05,ring:=ding(330,1.2,4),.2); p(W(17),scratch(.3),.45); p(W(15),boom(.9,50),.55); p(W(17,.1),gasp(.4),.5)
# station 1
a=W(18,-.15); k.whip(a,.35,.5,1600); p(W(20),clank(200,.4),.5); p(W(20,.05),servo(.5,520,240),.5); h=W(23); p(h,squelch(),1.1); p(h,thud(90,.3),.7); p(h+.05,ding(1568,.8,8),.1); [p(h+.2+i*.17,pop(900+120*(i%3)),.16) for i in range(4)]; p(h+.5,servo(.35,240,520),.4)
# station 2
p(W(27),servo(.4,200,300),.25); p(W(29),clank(200,.4),.5); p(W(29,.03),servo(.45,480,200),.5); h=W(32); p(h,thud(55,.5),1.2); [p(h+.02+i*.14,gun(),.95,-.15+.15*i) for i in range(3)]; p(h+.05,gasp(.35),.5); p(h+.55,servo(.35,240,520),.4); p(W(35),breath(.5),.7)
# station 3
p(W(36),servo(.4,200,300),.25); p(W(38),clank(200,.4),.5); p(W(38,.03),servo(.5,620,260),.5); h=W(41); p(h,zap(),.9); p(h,boom(1.,50),.7); m=W(42,-.05); p(m,imp(.7),.55,.2); p(m,pop(700),.3); p(m+.75,imp(.45),.35,.2)
# the box
a=W(44,-.1); k.whip(a,.5,.6,1500); p(a+.3,boom(1.6,32),.8); p(a+.3,ding(131,2.4,1.5),.18); x=W(51,-.1); p(x,slam(),.6); p(x+.08,tape(),.7); p(x+.25,rumble(.7,300),.5); y=W(53,-.1); p(y-.25,fall(.35,900,200),.3); p(y+.12,slam(),1.1); p(y+.12,boom(1.1,42),.8); z=W(58); p(z-.1,whoosh(.15,3000),.4); p(z,slam(),1.2); p(z,boom(1.6,34),1.); p(z,ding(110,2.,2),.2)
n=W(59,-.15); k.whip(n,.35,.5,1500); [p(n+.1+i*.42,heart(),.9) for i in range(5)]
# turn and run
t=W(65,-.05); p(t,squeak(.2,900),.4); p(W(66),riser(W(67)-W(66)),.6); u=W(67); p(u,boom(1.5,38),1.1); p(u,whoosh(.6,3600),.7); k.steps(u,W(68),.13,.42); k.steps(W(68),W(72),.085,.34); [p(W(68)+i*.17,squeak(.07,1700),.13) for i in range(6)]; p(W(71),slip(.4,300,300),.3)
u=W(72); p(u,boom(1.5,36),1.2); p(u,whoosh(.6,3800),.8); p(u+.02,pop(300),.6); p(u+.05,imp(.5),.45,.5); k.steps(u,W(89,.4),.125,.42); s=W(73,-.1); k.whip(s,.3,.5); [p(s+.1+i*.15,gasp(.28),.3,(-1)**i*.5) for i in range(5)]; v=W(75); k.sparkle(v,(523,659,784),.12); k.whip(W(76),.4,.5); [p(W(76)+i*.33,whoosh(.2,1800),.25,(-1)**i*.5) for i in range(5)]
c=W(81,-.05); p(c,scratch(.3),1.); p(c,clank(1200,.3),.5); p(c+.05,whoosh(.6,2200),.7); p(c+.1,gun(),.4); p(c+1.2,slam(),.8,.5); d=W(85); p(d,squelch(),.6); p(d,whoosh(.4,3600),.5); p(d+.72,crash(.9,24,5200),.6,.4)
g=W(89,-.1); k.whip(g,.4,.5); l=W(91,-.05); p(l-.2,whoosh(.4,3200),.7); p(l,clank(300,.5),1.); p(l,thud(80),.6); [p(l+.1+i*.13,hinge(.14),.35) for i in range(4)]; p(W(92),riser(W(93)-W(92)),.9)
q=W(93); p(q,hinge(.3),.6); p(q+.1,slam(),1.5); p(q+.1,boom(2.4,28),1.5); p(q+.12,down(1.4),1.1); p(q+.12,crash(1.2,30,2600),.6); [p(q+.5+i*.06,thud(95,.25),.55,.1+.1*i) for i in range(7)]
# silence
s=W(94); p(s+.1,hiss:=(noise(.9)-lp(noise(.9),2400))*np.exp(-T(.9)*4),.16); [p(W(95,-.1)+i*.5,heart(),1.1) for i in range(3)]; p(W(96,.15),tick(1900),.25,.5); o=W(97,-.1); p(o,hinge(.9),.3); p(o,rumble(1.1,120),.5); c=W(100); p(c,boom(1.6,40),.8); k.sparkle(c,(392,523,659,784,1046,1318),.15,.07); p(c+.2,cheer(1.3),.35)
# build yourself
t=W(103,-.3); k.whip(t,.5,.55); T0=W(109,-.12); k.steps(t+.3,T0-.1,.17,.32)
for i in range(4): c=T0+i*.52; p(c-.16,whoosh(.18,3600),.35); p(c,clank(420+90*i,.3),.5); p(c,thud(110,.2),.6); k.card(c,i); k.steps(c+.14,c+.46,.15,.3)
k.level(T0+1.98); k.steps(T0+2.2,W(118,-.2),.18,.28); b=W(118,-.15); p(b,tape(.4),.35); [p(b+.3+i*.12,pop(600+100*i),.25) for i in range(3)]; y=W(120); p(y,boom(1.3,42),.9); k.sparkle(y,(523,659,784,1046,1318),.14); p(y,cheer(1.),.45)
# break it / the box
k.whip(bk,.5,.6); p(bk+.1,up(.5),.5); h=W(124,-.02); p(h-.45,breath(.3),.6); p(h-.17,whoosh(.2,3000),.9); p(h,slam(),1.5); p(h,boom(2.,32),1.5); p(h+.02,crash(1.5,50,5200),1.1); p(h+.05,zap(.6),.8); [p(h+.3+i*.1,clank(700+300*R.random(),.15),.25,R.random()-.5) for i in range(6)]
o=W(125,-.1); k.whip(o,.5,.7,1500); [p(W(126)+i*.24,lp(np.sign(np.sin(2*np.pi*440*T(.1))),2000)*.5,.3) for i in range(3)]; f=W(129); p(f,boom(1.3,36),1.1); p(f,rumble(W(130)-f,260),.6); x=W(130); p(x,slam(),1.6); p(x,boom(2.2,28),1.4); p(x+.12,tape(.35),.8)
k.whip(end,.6,.8); k.steps(end+.3,W(135,-.1),.15,.32); k.mark2(W(135,-.02)); p(W(135,.1),cheer(1.4),.45); k.save()
