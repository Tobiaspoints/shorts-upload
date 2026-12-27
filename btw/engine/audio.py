# Assembles voice + original lute bed + synth sfx. usage: audio.py <voice dir> <lines.txt> <timeline.json> <out.wav>
import sys,json,glob,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly,lfilter,butter,sosfilt
from math import gcd
vd,lt,tj,out=sys.argv[1:5];SR=48000;rg=np.random.default_rng(3);TEMPO=1.0
lines=[l.strip() for l in open(lt) if l.strip()];TL=[];V=[];at=0
gapend={5:.55,13:.6,19:.7,26:.6,32:.9,41:.7,50:.7,56:.9,60:.7,63:1.0,65:.5,67:.9,68:.7,69:1.6,70:2.2}
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def align(script,heard,dur):
    import difflib
    a=script.split();A=[norm(x) for x in a];H=[norm(h[0]) for h in heard];res=[None]*len(a)
    for i,j,n in difflib.SequenceMatcher(None,A,H,autojunk=False).get_matching_blocks():
        for k in range(n):res[i+k]=(heard[j+k][1],heard[j+k][2])
    known=[(-1,(0,0.05))]+[(i,r) for i,r in enumerate(res) if r]+[(len(a),(dur,dur))]
    for (i0,r0),(i1,r1) in zip(known,known[1:]):
        for i in range(i0+1,i1):
            f=(i-i0)/(i1-i0);t=r0[1]+(r1[0]-r0[1])*max(0,(i-i0-1)/(max(1,i1-i0-1)));res[i]=(t,t+.2)
    return [[w,round(r[0],3),round(r[1],3)] for w,r in zip(a,res)]
for i,l in enumerate(lines):
    x,sr=sf.read(f'{vd}/l{i:03d}.wav');x=x if x.ndim==1 else x[:,0];J=json.load(open(f'{vd}/l{i:03d}.json'))
    e=np.abs(x);th=.02*e.max();nz=np.where(e>th)[0];s0=max(0,nz[0]-int(.04*sr));s1=min(len(x),nz[-1]+int(.12*sr));x=x[s0:s1]
    x=x/np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2))*.11
    f=int(.01*sr);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    g=gcd(SR,sr);x=resample_poly(x,SR//g,sr//g);pre=.06;d=pre+len(x)/SR+gapend.get(i,.3)
    w=align(l,[[h[0],max(0,h[1]-s0/sr)+pre,max(0,h[2]-s0/sr)+pre] for h in J['words']],pre+len(x)/SR)
    TL.append(dict(d=d,at=at,words=w));V.append((at+pre,x));at+=d
N=int(at*SR)+SR;voice=np.zeros(N);bed=np.zeros(N);fx=np.zeros(N)
for t,x in V:a=int(t*SR);voice[a:a+len(x)]+=x
def add(buf,t,x,g=1):
    a=int(t*SR)
    if a<0 or a>=N:return
    x=x[:N-a];buf[a:a+len(x)]+=x*g
PC={}
def pluck(f,dur=1.6):
    k=(round(f,1),dur)
    if k in PC:return PC[k]
    n=int(SR/f);b=rg.uniform(-1,1,n);b=np.convolve(b,np.ones(5)/5,'same');L=int(dur*SR);a=np.zeros(n+2);a[0]=1;a[n]=-.4975;a[n+1]=-.4975
    x=lfilter([1],a,np.r_[b,np.zeros(L-n)])*np.exp(-np.arange(L)/SR*1.6);PC[k]=x/np.abs(x).max();return PC[k]
D=[146.83,164.81,174.61,196,220,246.94,261.63];note=lambda s:D[s%7]*2**(s//7)
# original tunes, D dorian (scale steps); -99 rest
T1=[7,9,11,9,10,9,8,7, 6,8,10,8,9,8,7,4, 7,9,11,13,12,11,10,9, 8,10,9,8,7,-99,7,-99]
T2=[4,7,8,9,8,7,6,4, 5,7,6,5,4,-99,4,-99, 4,7,8,9,11,9,8,7, 6,5,6,8,7,-99,7,-99]
T3=[0,4,7,4,3,6,8,6, 0,4,7,9,8,6,4,3, -1,3,6,3,0,4,7,4, 5,4,3,1,0,-99,0,-99]
secs=[(6,'a'),(14,'b'),(20,'a'),(27,'c'),(33,'b'),(42,'c'),(51,'d'),(54,'b'),(57,'d'),(62,'a'),(66,'e'),(71,'')]
start=0
for end,k in secs:
    t=TL[start]['at'];te=TL[end]['at'] if end<len(TL) else at;start=end
    tune={'a':T1,'b':T2,'c':T3,'d':[0,-99,-99,-99,3,-99,-99,-99,1,-99,-99,-99,-3,-99,-99,-99],'e':[7,-99,9,-99,11,-99,14,-99,13,-99,11,-99,9,-99,11,-99]}[k] if k else []
    b={'a':.27,'b':.31,'c':.29,'d':.42,'e':.4}.get(k,.3);j=0
    while t+b<te and tune:
        s=tune[j%len(tune)]
        if s>-90:add(bed,t+rg.uniform(0,.012),pluck(note(s)),.5)
        if j%4==0 and k!='d':
            r=[0,-3,-1,-4][(j//8)%4];add(bed,t,pluck(note(r)/2,2.2),.55)
            if k in'abc':add(bed,t+b*2,pluck(note(r+4)/2,1.2),.3)
        t+=b;j+=1
lp=butter(2,3200,'low',fs=SR,output='sos');bed=sosfilt(lp,bed)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def popx(p=1):n=int(.12*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(420*p*t+1700*p*t*t))*env(n,.003,.03)
def bong():n=int(3*SR);t=np.arange(n)/SR;return sum(a*np.sin(2*np.pi*196*r*t)*np.exp(-t*q) for r,a,q in[(1,.6,1.2),(2,.5,1.6),(2.4,.4,2),(3,.25,2.6),(4.5,.15,4),(.5,.4,.9)])
def noise(d,lo,hi,a,dc):n=int(d*SR);return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(size=n))*env(n,a,dc)
def thud():n=int(.4*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(90*t-60*t*t))*env(n,.002,.09)+noise(.4,100,900,.002,.04)*.6
def whistle():n=int(.9*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(1300*t-480*t*t))*env(n,.05,.5)
def crow():
    o=[]
    for d,f0,f1 in[(.16,520,700),(.14,700,760),(.6,820,560)]:
        n=int(d*SR);f=np.linspace(f0,f1,n);p=np.cumsum(f)/SR*2*np.pi;o+=[sum(np.sin(p*h)/h for h in range(1,7))*np.sin(np.linspace(0,np.pi,n))**.5*(1+.3*np.sin(np.arange(n)/SR*2*np.pi*38)),np.zeros(int(.05*SR))]
    return np.concatenate(o)*.4
W=lambda i,s,k=0:TL[i]['at']+([w[1] for w in TL[i]['words'] if norm(w[0])==norm(s)] or [w[1] for w in TL[i]['words'] if norm(w[0]).startswith(norm(s))])[k]
P=popx();
for i,s,k in[(1,'lights',0),(1,'phone',0),(4,'ended',0),(5,'Wat',0),(5,'peasant',0),(5,'tunic',0),(5,'half',0),(5,'no',0),(7,'expensive',0),(8,'animal',0),(9,'rush',0),(9,'peel',0),(9,'soak',0),(9,'set',0),(10,'fifty',0),(15,'couvre',0),(15,'curfew',0),(16,'technically',0),(20,'twelve',0),(20,'Edward',0),(23,'Just',0),(24,'Welcome',0),(25,'great',0),(25,'respectable',0),(26,'hello',0),(28,'nine',0),(28,'five',0),(29,'did',0),(34,'Wat',0),(34,'wife',0),(34,'children',0),(34,'sausages',0),(35,'straw',0),(35,'wool',0),(35,'feathers',0),(38,'Method',0),(39,'Method',0),(41,'Method',0),(43,'first',0),(43,'woke',0),(43,'second',0),(44,'Chaucer',0),(46,'later',0),(46,'might',0),(47,'maybe',0),(53,'mare',0),(54,'Night',0),(54,'Mare',0),(54,'Sorry',0),(57,'London',0),(57,'January',0),(60,'thirty',0),(70,'Subscribe',0)]:add(fx,W(i,s,k)-.05,popx(.85+rg.uniform(0,.4)),.16)
for i in range(6):add(fx,W(22,'men')+i*.16-.1,popx(.8+i*.09),.12)
for i,s in[(13,'bell'),(48,'bell'),(64,'bell')]:add(fx,W(i,s)-.1,bong(),.11);add(fx,W(i,s)+.55,bong(),.08)
add(fx,W(6,'see'),thud(),.4);add(fx,W(14,'Cover')+.45,thud(),.4);add(fx,TL[21]['at']+2.5,thud(),.45);add(fx,W(31,'boards'),noise(.35,600,5000,.001,.05),.5);add(fx,W(31,'boards'),thud(),.4)
add(fx,TL[32]['at']+.1,whistle(),.07);add(fx,TL[32]['at']+1.05,noise(.8,200,1500,.01,.16),.35);add(fx,TL[61]['at']+.15,whistle(),.07)
add(fx,W(61,'cockerels'),crow(),.12);add(fx,W(63,'toe'),thud(),.3);add(fx,W(17,'basically'),noise(1.6,150,1200,.2,.6),.25)
for s in np.arange(W(55,'grabbed'),TL[56]['at']-.2,.35):add(fx,s,noise(.2,1500,6000,.05,.05),.07)
# ambience: crackle on hearth scenes, crickets outside
def crackle(a,b):
    t=a
    while t<b:add(fx,t,noise(.03,1500,9000,.0005,.006),rg.uniform(.03,.12));t+=rg.exponential(.09)
for a,b in[(3,4),(8,9),(11,14),(18,19),(33,37),(39,42),(64,65)]:crackle(TL[a]['at'],TL[b]['at'])
def crick(a,b):
    t=a
    while t<b:
        for q in range(3):n=int(.03*SR);add(fx,t+q*.045,np.sin(2*np.pi*4300*np.arange(n)/SR)*np.hanning(n),.012)
        t+=rg.uniform(.5,.9)
for a,b in[(0,1),(19,20),(22,24),(25,28),(66,70)]:crick(TL[a]['at'],TL[b]['at'])
e=np.sqrt(np.convolve(voice[::480]**2,np.ones(30)/30,'same'));duck=np.interp(np.arange(N)/480,np.arange(len(e)),1-.45*np.clip(e/.05,0,1))
sos=butter(2,70,'high',fs=SR,output='sos');mix=sosfilt(sos,voice)+bed*.085*duck+fx*.75
fo=int(1.5*SR);end=int(at*SR);mix=mix[:end];mix[-fo:]*=np.linspace(1,0,fo);mix=np.tanh(mix*1.1)
sf.write(out,mix,SR);json.dump({'lines':TL},open(tj,'w'));print('length',round(at,1),'s',int(at//60),'m')
