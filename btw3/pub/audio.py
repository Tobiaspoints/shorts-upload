"""Pub sounds and music under the voices. usage: audio.py <out.wav>"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); S_=open(D+'/../plane/audio_open.py').read().replace("D=os.path.dirname(os.path.abspath(__file__))","pass").replace("/open.wav","/voice.wav")
head,tail=S_.split('# tuck music'); exec(head.split('out_=W(1')[0]); t_=head[head.index('def tune('):head.index('S=(53')]; exec(t_)
w=lambda i,x,k=0: W(i,x,k)-.06
STOP=w(9,'and') if 0 else A(9)-.02; BACK=A(13)
def murmur(a,b,g):   # pub chatter: lots of soft wobbly vowels
    n=int((b-a)*SR); x=np.zeros(n); tt=np.arange(n)/SR
    for k in range(14):
        p=95+12*k+rg.uniform(-5,5); m=np.clip(np.sin(2*np.pi*rg.uniform(2.2,4.2)*tt+rg.uniform(0,6))+np.sin(2*np.pi*rg.uniform(.15,.5)*tt+rg.uniform(0,6)),0,None); ph=2*np.pi*np.cumsum(p*(1+.06*np.sin(2*np.pi*rg.uniform(.4,1.1)*tt+k)))/SR; x+=m*sum(np.sin(h*ph)/h for h in (1,2,3,4,5))
    x=sosfilt(butter(2,[260,1100],'band',fs=SR,output='sos'),x); x/=np.abs(x).max(); k=np.arange(n); f(a,x*np.minimum(1,np.minimum(k,k[::-1])/SR/.06),g)
murmur(0,STOP,.07); murmur(A(14),W(16,'headbutt'),.05); band(0,E(16),90,400,.03)
def clink(t,g=.12): f(t,ding(2637)[:int(.35*SR)],g); f(t+.03,ding(3520)[:int(.25*SR)],g*.6)
# opening: a plucky pub shuffle, hits on the hook words
S=(53,57,60,62,60,57,58,55); tune(A(1),w(1,'because'),S,.2,.13); f(w(0,'do'),whoosh(),.2); f(w(0,'what'),thud(),.5); f(W(0,'fing')-.03,thud(),.4); f(w(1,'1999') if 0 else w(1,'its'),thud(),.6); f(w(1,'its')+.05,ding(784)[:int(.9*SR)],.1)
tune(A(2),A(4)-.05,S,.2,.13); beat(A(2),A(4)-.05,.4,.16); h=W(2,'head')+.08; f(h,thud(),1.1); f(h,noise(.25,200,2500,.001,.05),.5); [f(h+.15+.09*i,ding(1046*2**(i/6))[:int(.3*SR)],.06) for i in range(7)]
f(w(2,'so'),slide(300,120,.5),.08); [f(A(3)+.05+.13*i,noise(.05,900,5000,.001,.01),.1) for i in range(2)]; f(w(3,'theyve',1),thud(),.25); [f(w(3,'and')+.05*i,noise(.14,1500,7000,.02,.04),.14) for i in range(4)]
# the phone
tune(A(4),w(4,'until'),S,.2,.14); r0=w(4,'until')+.05
def ring(a,b,g):
    t=a
    while t<b: [f(t+.05*j,tone((1318,1568)[j%2],.05,.003,.05,(1,.4,.2)),g) for j in range(10)]; t+=.85
ring(r0,w(4,'and',1),.16); f(W(4,'what') -.02,thud(),.35)
beat(A(5),w(5,'and',2),.25,.2); f(w(5,'its'),pop(1),.15); f(w(5,'and',2),thud(),.3); clk=W(5,'hiya'); band(clk-.05,E(5)-.1,900,3000,.012)
p=W(6,'pint')+.12; f(p-.35,slide(900,300,.32),.1); f(p,noise(.4,250,2600,.002,.1),.7); [f(p+.12+.1*i,pop(.5+.1*i),.14) for i in range(5)]
# the watch
tune(A(7),w(7,'and',1),S,.2,.13); k=W(7,'watch')+.05; f(k,tone(1760,.1,.003,.12,(1,.3)),.16); f(k+.13,tone(2349,.16,.003,.15,(1,.3)),.16); band(w(7,'and',1),w(7,'and',2),150,500,.05); f(w(7,'hes'),ding(1568)[:int(.8*SR)],.1); [f(w(7,'hes')+.07*i,ding(1046*2**(i*2/12))[:int(.25*SR)],.05) for i in range(6)]
# the telly
tune(A(8),w(8,'and',1),S,.24,.12); q=W(8,'remote')+.12; f(q,thud(),.5); f(q+.05,tone(1200,.06,.002,.06),.2); tv=w(8,'and',2)+.22; f(tv,noise(.3,300,6000,.002,.08),.3); ty=W(8,'happy')-.05; [f(ty+.13*i,tone(m,.16,.005,.15,(1,.6,.4,.3)),.11) for i,m in enumerate((523,659,784,1046,1046))]; [f(ty+.5+.33*i,noise(.35,400,5000,.002,.09),.2) for i in range(4)]
# dead silence, then the walk
f(STOP,slide(420,60,.5),.2); f(STOP,thud(),.6); band(A(9),A(12),60,200,.05); cl=ding(3000)[:int(.05*SR)]; [f(A(9)+.35+.7*i,cl,.05) for i in range(int((A(11)-A(9))/.7))]
st=w(10,'and',1); [f(st+.15+.75*i,thud(),.55) for i in range(int((w(10,'and',2)-st)/.75)+1)]; g_=w(10,'and',3); f(g_,tone(98,1.6,.01,1.2,(1,.7,.5,.4)),.35)
pad(A(10),A(11),(38,41,45),.06); f(W(11,'2003')-.05,thud(),.5); f(A(12),thud(),.3); f(W(12,'f')-.05,thud(),.5)
clink(W(13,'pint'),.12); f(W(13,'one')-.05,ding(1046)[:int(1.2*SR)],.12); f(W(13,'eighty') if 'eighty' in [norm(x[0]) for x in TL[13]['words']] else E(13)-.5,ding(1568)[:int(.8*SR)],.06)
f(w(14,'and',1),whoosh(),.18); f(W(14,'seven')-.03,thud(),.55); f(W(14,'seven'),tone(98,1.,.01,.6,(1,.7,.5)),.2); [f(A(15)+.25+.5*i,cl,.1) for i in range(int((E(15)-A(15))/.5)+1)]
tune(A(16),W(16,'headbutt')-.15,S,.2,.14); hb=W(16,'headbutt')+.18; c=int(hb*SR); bed[c:]*=np.exp(-np.arange(N-c)/SR/.03) if c<N else 1
f(hb,thud(),1.3); f(hb,noise(.3,150,2500,.001,.06),.7); [f(hb+.06+.05*i,tone(700+60*(i%4),.04,.002,.04),.07) for i in range(8)]; [f(hb+.45+.22*i,thud(),.35) or f(hb+.45+.22*i,ding(1318)[:int(.3*SR)],.1) for i in range(4)]; [f(hb+1.25+.06*i,ding((1568,2093)[i%2])[:int(.2*SR)],.07) for i in range(6)]
exec('# tuck music'+tail)
