"""Sound for the opening test: voice 13 on top, quiet cabin, warning beeps, a light plucky tune that stops dead on the last bit. usage: audio_open.py <out.wav>"""
import os,sys,json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly,lfilter,butter,sosfilt
D=os.path.dirname(os.path.abspath(__file__)); SR=48000; rg=np.random.default_rng(3); TL=json.load(open(D+'/tl.json'))['lines']; norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
v,_=sf.read(D+'/open.wav'); at=TL[-1]['at']+TL[-1]['d']; N=len(v); voice=v.copy(); bed=np.zeros(N); fx=np.zeros(N)
exec('def add('+open(D+'/../snd.py').read().split('def add(',1)[1].split('def finish',1)[0])
E=lambda i:TL[i]['at']+TL[i]['d']
def f(t,x,g): add(fx,t,x,g)
def band(a,b,lo,hi,g,fade=.15):
    n=int((b-a)*SR); x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(size=n)); x/=np.abs(x).max(); k=np.arange(n); f(a,x*np.minimum(1,np.minimum(k,k[::-1])/SR/fade),g)
beep=lambda:tone(880,.13,.004,.3,(1,.3,.15))
def scribble(a,b,g):
    t=a
    while t<b: f(t,noise(.09,1800,7000,.02,.03),g*(.6+.5*rg.random())); t+=.085+.05*rg.random()
out_=W(1,'out'); drop=W(6,'about')-.05
# before the engines stop: a full cabin. after: only wind
band(0,out_,70,380,.16); f(out_-.05,slide(330,55,.9),.16); band(out_,A(3),300,1200,.022)
[f(out_+.3*i,beep(),.11) for i in range(int((E(1)-out_)/.3)+1)]
f(A(2)-.05,thud(),.3); f(W(2,'youre')-.05,whoosh(),.22); f(W(2,'youre')+.1,thud(),.55)
f(A(3),whoosh(),.2); f(W(3,'first'),pop(1),.2); f(W(3,'first')+.02,ding(1568)[:int(.6*SR)],.06)
s=W(4,'gauge'); f(s-.08,whoosh(),.2); f(s+.04,noise(.16,700,6000,.001,.03),.6); f(s+.04,thud(),.5)
scribble(A(5)+.1,E(5)-.35,.16); f(E(5)-.3,ding(1320)[:int(.8*SR)],.09)
def tune(a,b,seq,st,g):
    t=a;i=0
    while t<b-.05: add(bed,t,pluck(m2f(seq[i%len(seq)]),.8),g*(1 if i%4==0 else .7)); t+=st;i+=1
def beat(a,b,st,g):
    t=a;i=0
    while t<b-.05: add(bed,t,kick() if i%2==0 else snare(),g if i%2==0 else g*.4); add(bed,t+st/2,hat(),g*.2); t+=st;i+=1
S=(53,60,65,60,58,62,65,62); tune(A(3),drop-.1,S,.22,.15); beat(A(3),drop-.1,.44,.2)
c=int(drop*SR); bed[c:]*=np.exp(-np.arange(N-c)/SR/.03); f(drop-.03,slide(600,140,.35),.12)   # music stops dead
band(drop,at,250,900,.03); [f(drop+.5+.75*i,beep(),.06) for i in range(int((at-drop-.5)/.75))]; f(drop+.9,pop(.6),.1)
# tuck music and effects under the voice
e=np.sqrt(np.convolve(voice**2,np.ones(4800)/4800,'same')); duck=1-.55*np.clip(e/.06,0,1); m=voice+(bed*1.7+fx*1.5)*duck; m/=max(1,np.abs(m).max()/.97); sf.write(sys.argv[1],m,SR)
r=lambda x:20*np.log10(np.sqrt(np.mean(x[np.abs(voice)>.02]**2))+1e-9); print('voice',round(r(voice),1),'music',round(r(bed*1.7*duck),1),'effects',round(r(fx*1.5*duck),1),'length',round(N/SR,2),'nan',np.isnan(m).any())
