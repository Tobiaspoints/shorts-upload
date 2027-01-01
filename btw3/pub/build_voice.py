"""Join the pub story up: opening (take 1 + boss), best storyteller take per line, Keith and mum in their own voices. usage: build_voice.py [line=seed,...] [keith=seed,mum=seed in the same list]
writes voice.wav, tl.json (film), cap/tl.json (captions, one entry per speaker), env.npy, picks.json"""
import sys,json,re,glob,os,subprocess,difflib,numpy as np,soundfile as sf
OV=dict(x.split('=') for x in sys.argv[1].split(',')) if len(sys.argv)>1 and sys.argv[1] else {}; D='takes/'; WD=json.load(open(D+'words.json')); WD.update({k+'n':v for k,v in json.load(open('takes2/words.json')).items()}); SR=48000
TX=[l.replace('"','') for l in open('script.txt').read().strip().split('\n')]; TN=json.load(open('tones.json')); R7='../voices/r7/'; W7=json.load(open(R7+'words.json'))
nm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')); N2={'2003':'two thousand and three','2027':'twenty twenty seven','27':'twenty seven','1999':'nineteen ninety nine','180':'one pound eighty'}
spell=lambda s:' '.join(N2.get(w,w) for w in nm(s.replace('.80','80').replace('£','')).replace('head butt','headbutt').split())
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def meas(x,sr):
    h=int(sr*.03); f=[]
    for i in range(0,len(x)-3*h,h):
        s=x[i:i+2*h]
        if np.sqrt(np.mean(s**2))<.02: continue
        a=np.correlate(s,s,'full')[len(s)-1:]; lo,hi=sr//380,sr//90; k=lo+np.argmax(a[lo:hi])
        if a[k]/a[0]>.5: f.append(sr/k)
    return np.percentile(f,[10,50,90]) if f else np.array([1,1,1])
def align(S,hw):   # script words -> [start,end] using whichever words were recognised
    a=[spell(w).replace(' ','') for w in S]; b=[spell(w[0]).replace(' ','') for w in hw]; T=[None]*len(S)
    for o in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
        if o[0]=='equal':
            for k in range(o[2]-o[1]): T[o[1]+k]=list(hw[o[3]+k][1:])
        elif o[0]=='replace':
            s,e=hw[o[3]][1],hw[o[4]-1][2]; L=[len(S[q])+1 for q in range(o[1],o[2])]; c=0
            for q,l in zip(range(o[1],o[2]),L): T[q]=[s+(e-s)*c/sum(L),s+(e-s)*(c+l)/sum(L)]; c+=l
    for q in range(len(T)):
        if T[q] is None: p=T[q-1][1] if q else 0.; T[q]=[p,p+.05]
    return T
def rd(f):
    x,sr=sf.read(f); x=x if x.ndim==1 else x[:,0]; from math import gcd; from scipy.signal import resample_poly; g=gcd(sr,SR); return resample_poly(x,SR//g,sr//g)
def quiet(x,t,r=.16):   # the quietest moment near t, so cuts never clip a word
    h=int(.01*SR); c=range(max(0,int((t-r)*SR)),min(len(x)-2*h,int((t+r)*SR)),h//2); return min(c,key=lambda i:float(np.mean(x[i:i+2*h]**2)))/SR
def trim(x,hd=.02,tl=.06):
    h=int(.01*SR); e=np.array([np.sqrt(np.mean(x[q:q+h]**2)) for q in range(0,len(x)-h,h)]); on=np.where(e>e.max()*.03)[0]; a=max(0,on[0]*h-int(hd*SR)); b=min(len(x),(on[-1]+1)*h+int(tl*SR)); y=x[a:b].copy(); n=int(.006*SR); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); return y,a/SR
def level(y,db=0): return y/np.sqrt(np.mean(y[np.abs(y)>.02*np.abs(y).max()]**2))*.11*10**(db/20)
def sos(x,lo,hi): from scipy.signal import butter,sosfilt; return sosfilt(butter(4,[lo,hi],'band',fs=SR,output='sos'),x)
MOOD=dict(storytell=(.1,1,0),worried=(.5,1,.2),panic=(1,1,.5),deadpan=(-.6,-.4,-.4),dread=(-.4,.5,-.5)); DB=dict(panic=1.,deadpan=-.5,dread=-.5)
GAP={0:.28,1:.3,2:.22,3:.3,4:.16,5:.25,6:.55,7:.22,8:.1,9:.75,10:.4,11:.3,12:.25,13:.45,14:.35,15:.5,16:.3}
CAST={4:('what','K'),5:('hiya','M'),11:('keep','K'),13:('one','K')}; PK={}
def take(i):
    C=[]; t,mood,_,_=TN[i-2]
    for f in sorted(glob.glob(f'takes2/t{i:02d}_*.wav')) or sorted(glob.glob(f'{D}t{i:02d}_*.wav')):
        k=os.path.basename(f)[:-4]+('n' if 'takes2' in f else ''); x,sr=sf.read(f); w=WD[k]; er=lev(spell(t).split(),spell(' '.join(q[0] for q in w)).split()); m=meas(x,sr); C.append((k,er,m[1],np.log(m[2]/m[0]),len(t)/(w[-1][2]-w[0][1]) if w else 99,abs(m[1]-192)))
    a=np.array([c[2:5] for c in C]); z=np.clip((a-a.mean(0))/(a.std(0)+1e-6),-1.5,1.5); sc=[-3*c[1]-max(0,c[5]-45)*.05-max(0,c[4]-21)*.5+float(np.dot(z[j],MOOD[mood])) for j,c in enumerate(C)]; b=int(np.argmax(sc))
    if str(i) in OV: b=[c[0] for c in C].index(f't{i:02d}_{OV[str(i)]}')
    print(f'{i:2d}',C[b][0],mood,'err',C[b][1],round(C[b][2]),'Hz move',round(C[b][3],2),round(C[b][4],1),'ch/s','| '+' '.join(q[0] for q in WD[C[b][0]]) if C[b][1] else ''); PK[i]=C[b][0]; return C[b][0],mood
def voice(name,n):   # best of the cast takes: right words
    R=[]
    for s in range(1,7):
        k=f'{name}_{s}'; R.append((lev(spell(n).split(),spell(' '.join(q[0] for q in WD[k])).split()),s)); 
    s=int(OV.get(name,min(R)[1])); print(name,R,'->',s); PK[name]=s; return rd(f'{D}{name}_{s}.wav'),WD[f'{name}_{s}']
out=[]; TL=[]; CP=[]; at=0.
def put(segs,i):
    """segs = [(who, audio, script words, times inside that audio)]"""
    global at; line=dict(who='G',at=round(at,3),words=[]); t=0.
    for q,(who,y,S,T) in enumerate(segs):
        gap=GAP[i] if q==len(segs)-1 else .1; cw=[[w.replace('fucking','f***ing').replace('fuck','f***'),round(max(0,a),3),round(min(len(y)/SR,b),3)] for w,(a,b) in zip(S,T)]
        CP.append(dict(who=who,at=round(at+t,3),d=round(len(y)/SR+gap,3),words=cw)); line['words']+=[[w,round(a+t,3),round(b+t,3)] for w,a,b in cw]; out.extend([y,np.zeros(int(gap*SR))]); t+=(len(y)+int(gap*SR))/SR
    line['d']=round(t,3); TL.append(line); at+=t
# lines 0-1: the approved opening
x=rd(R7+'f_chat_8_8.wav'); w=W7['f_chat_8_8']; c=quiet(x,6.35,.14); S0,S1=TX[0].split(),TX[1].split(); k=[nm(q) for q in S1].index('because')
y,o=trim(x[:int(c*SR)]); put([('G',level(y),S0,[[a-o,b-o] for a,b in align(S0,[q for q in w if q[1]<c])])],0)
y,o=trim(x[int(c*SR):int(8.87*SR)]); o+=c; b_=rd(R7+'f_qwen_1_31.wav'); z,o2=trim(b_[int(9.44*SR):]); o2+=9.44
put([('G',level(y),S1[:k],[[a-o,b-o] for a,b in align(S1[:k],[q for q in w if c<q[1]<8.9])]),('B',level(z,.8),S1[k:],[[a-o2,b-o2] for a,b in align(S1[k:],[q for q in W7['f_qwen_1_31'] if q[1]>9.5])])],1)
KX,KW=voice('keith',"What the fuck is that Keep your voice down I've known since two thousand and three One pound eighty"); MX,MW=voice('mum',"Hiya love it's your mum"); kn=[nm(q[0]) for q in KW]; ix=lambda *w: next(j for j,q in enumerate(kn) if q in w)
c1=quiet(KX,(KW[ix('keep')-1][2]+KW[ix('keep')][1])/2,.25); one=max(j for j,q in enumerate(kn) if q in ('one','180')); c2=quiet(KX,(KW[one-1][2]+KW[one][1])/2,.25); KP={4:(0,c1),11:(c1,c2),13:(c2,len(KX)/SR)}
for i in range(2,17):
    k,mood=take(i); x=rd(f'takes2/{k[:-1]}.wav' if k[-1]=='n' else f'{D}{k}.wav'); hw=WD[k]; S=TX[i].split(); T=align(S,hw)
    if i not in CAST: y,o=trim(x); put([('G',level(y,DB.get(mood,0)),S,[[a-o,b-o] for a,b in T])],i); continue
    w0,who=CAST[i]; j=max(q for q,s_ in enumerate(S) if nm(s_)==w0); cut=quiet(x,(T[j-1][1]+T[j][0])/2,.14); y,o=trim(x[:int(cut*SR)]); segs=[('G',level(y,DB.get(mood,0)),S[:j],[[a-o,b-o] for a,b in T[:j]])]
    if who=='K': a_,b_=KP[i]; z,o2=trim(KX[int(a_*SR):int(b_*SR)]); o2+=a_; hw2=[q for q in KW if a_-.05<=q[1]<b_]; z=level(z,1.5 if i==4 else .3)
    else: z,o2=trim(MX); hw2=MW; z=level(sos(z,380,3400),1.)
    segs.append((who,z,S[j:],[[a-o2,b-o2] for a,b in align(S[j:],hw2)])); put(segs,i)
y=np.concatenate(out+[np.zeros(int(2*SR))]); sf.write('/tmp/pv.wav',y,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/pv.wav','-af','highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','voice.wav'],check=True)
os.makedirs('cap',exist_ok=True); json.dump(dict(lines=TL),open('tl.json','w')); json.dump(dict(lines=CP),open('cap/tl.json','w')); json.dump(PK,open('picks.json','w'))
z,_=sf.read('voice.wav'); g=SR//24; n=len(z)//g; np.save('env.npy',np.array([min(1,np.sqrt(np.mean(z[i*g:(i+1)*g]**2))/.2) for i in range(n)])); print('total',round(at+2,1))
