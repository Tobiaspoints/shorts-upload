"""Sound for the whole story; the opening's sounds come from ../plane/audio_open.py. usage: audio.py <out.wav>"""
import os
H=os.path.dirname(os.path.abspath(__file__)); S_=open(H+'/../plane/audio_open.py').read().replace("D=os.path.dirname(os.path.abspath(__file__))","D=H+'/../plane'").replace("D+'/tl.json'","H+'/tl.json'").replace('/open.wav','/voice.wav').replace('band(drop,at,','band(drop,E(6),').replace('(at-drop','(E(6)-drop')
head,tail=S_.split('# tuck music'); exec(head)
def hum(a,b,f0,g,f1=None):
    n=int((b-a)*SR); fr=np.linspace(f0,f1 or f0,n); ph=2*np.pi*np.cumsum(fr)/SR; x=(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/SR/.15); f(a,x,g)
def beeps(a,b,g,st=.3): [f(a+st*i,beep(),g) for i in range(int((b-a)/st))]
def scr(a,d,p,g):
    n=int(d*SR); t=np.arange(n)/SR; fr=p*(1+.2*np.sin(np.pi*t/d))*(1+.02*np.sin(2*np.pi*6*t)); x=sum(np.sin(2*np.pi*np.cumsum(fr)/SR*k)/k for k in (1,2,3,4)); f(a,sosfilt(butter(2,[600,2600],'band',fs=SR,output='sos'),x)*np.hanning(n),g)
flat=lambda a,b,m,g: pad(a,b,m,g)
# pounds, kilos, half
f(W(7,'pounds')-.1,thud(),.5); f(W(7,'kilos')-.1,thud(),.5); h=W(7,'so'); band(h,E(7),300,2400,.06); [f(h+.15+.2*i,slide(300+30*i,520+30*i,.09),.09) for i in range(7)]; flat(A(7),A(8)+.2,(38,45,50,53),.05)
# engines wind down, screens die
n=int((W(8,'all')-A(8))*SR); hum(A(8),W(8,'all')-.1,420,.05,50); k=W(8,'gone'); f(k-.05,slide(700,60,.45),.22); f(k,thud(),.3); beeps(W(8,'and'),A(10),.07); f(A(9)-.05,thud(),.5)
band(A(10),A(12),250,800,.03); f(A(10)+.1,pop(.6),.08)
# the manual
b=W(12,'for')-.06; [f(b+.1+.17*i,noise(.16,1200,7000,.03,.05),.2) for i in range(6)]; q=W(12,'isnt')-.05; f(q,ding(520)[:int(.6*SR)],.14); f(q+.18,ding(390)[:int(.7*SR)],.14); f(W(12,'stupid'),slide(420,150,1.2),.07)
tune(A(12),b,(50,57,53,57),.3,.12)
# idea, the empty runway
f(A(13)+.3,ding(1760),.13); R0=W(13,'old')-.2; band(R0,A(14),200,900,.05); tune(A(13)+.35,A(14),S,.25,.15); beat(A(13)+.35,A(14),.5,.15)
[add(bed,A(14)+.35*i,rhodes(m,2.),.16) for i,m in enumerate((65,69,72,77,76,72,69,72,77,81))]; pad(A(14),A(15)-.05,(41,48,53,57,60),.09)
# coming in
band(A(15),W(15,'and'),200,1000,.08); rd=W(15,'and')-.06; f(rd,thud(),.7); f(rd-.05,slide(500,160,.4),.13); rc=W(15,'and',1)-.06; [hum(rc+.2*i,rc+.2*i+.7,150+20*i,.10,90+12*i) for i in range(4)]; band(rd,E(16)-.0,500,2200,.035)
tune(rd,A(17),(50,57,62,57,53,57,62,57),.19,.15); beat(rd,A(17),.38,.22); [f(W(16,'bikes')+.28*i,ding(2093)[:int(.3*SR)],.06) for i in (0,1,4,5)]
wh=W(16,'cant'); band(wh,A(17),120,500,.10,.9)
# screaming
scr(A(17)+.05,1.2,520,.10); scr(W(17,'the')-.05,1.3,300,.13); pk=W(17,'start'); [f(pk+.07*i,noise(.05,1500,6000,.001,.012),.2) for i in range(int((A(18)-pk)/.07))]; beat(A(17),A(18)-.1,.3,.28); band(A(17),A(18),150,900,.12,.4)
# the landing
s_=W(18,'smash')-.02; f(s_,thud(),1.2); f(s_,noise(1.2,60,900,.002,.3),.8); band(s_,W(18,'slide'),90,700,.16); p_=W(18,'pop')-.05; f(p_,noise(.3,500,8000,.001,.05),.9); f(p_,thud(),.8); f(p_+.13,noise(.3,500,7000,.001,.05),.6)
g_=W(18,'folds'); f(g_,slide(260,80,.6),.15); z0=W(18,'up')-.1; f(z0,thud(),.8); z1=W(18,'and',2)+.5
n=int((z1-z0)*SR); sc=sosfilt(butter(2,[1500,6000],'band',fs=SR,output='sos'),rg.normal(size=n)); sc/=np.abs(sc).max(); f(z0,sc*np.linspace(1,0,n)**1.3,.22); f(z1,thud(),.35)
# everyone is fine, the van
cr=A(19)+.6; band(cr,E(19),500,2600,.09,.4); [f(cr+.13*i,noise(.05,900,5000,.001,.012),.12) for i in range(int((E(19)-cr)/.13))]; [add(bed,A(19)+.3*i,rhodes(m,2.),.16) for i,m in enumerate((65,69,72,77,72,77,81,84,81))]; pad(A(19),E(19),(41,48,53,57,60),.09)
tune(A(20),A(21)+.5,S,.2,.16); beat(A(20),A(21)+.5,.4,.2); hum(A(20),A(21)+.1,72,.05); f(A(20)+1.,tone(392,.16,.005,.3,(1,.6,.4)),.12); f(A(20)+1.22,tone(392,.3,.005,.3,(1,.6,.4)),.12)
[f(A(21)+.1+.2*i,thud(),.3-.07*i) for i in range(4)]; hum(A(21)+.1,A(21)+.8,72,.07,25); f(W(21,'f')-.06,thud(),.4); beeps(W(21,'f'),E(21)-.3,.08,.35)
band(A(22),E(22),200,900,.03); t_=W(22,'looks'); [f(W(22,'slowly')+.16*i,noise(.05,300,900,.01,.02),.06) for i in range(5)]; f(E(22)-.55,ding(1046)[:int(1*SR)],.12)
exec('# tuck music'+tail)
