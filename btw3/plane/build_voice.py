"""Pick the best take of every line for its mood and join them up. usage: build_voice.py <takes dir> [override e.g. 7=3,13=5]   writes voice.wav, tl.json, env.npy, picks.json"""
import sys,json,re,glob,os,subprocess,numpy as np,soundfile as sf
d=sys.argv[1]; OV=dict(x.split('=') for x in sys.argv[2].split(',')) if len(sys.argv)>2 and sys.argv[2] else {}; L=json.load(open('tones.json')); WD=json.load(open(d+'/words.json')); SR=48000
nm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ').replace(' 10 ',' ten ').replace('you are','youre').replace('60nine','sixty nine'))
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
        a=np.correlate(s,s,'full')[len(s)-1:]; lo,hi=sr//350,sr//70; k=lo+np.argmax(a[lo:hi])
        if a[k]/a[0]>.5: f.append(sr/k)
    return np.percentile(f,[10,50,90]) if f else np.array([1,1,1])
# mood: weight on (pitch height, pitch movement, speed), loudness dB, tempo
MOOD=dict(worried=(.6,1,.2,0,1),guilty=(-.4,.3,-.5,-.5,1),cheerful=(.5,1,.1,0,1),smug=(0,1,-.4,0,1),deflated=(-1,-.4,-1,-1,1),dread=(-.2,.5,-.3,-.5,1),panic=(1,.9,.6,1.5,1.04),deadpan=(-.8,-.8,-.5,-.5,1),dry=(-.1,.6,0,0,1),hopeful=(.5,1,0,0,1),soft=(-.5,0,-1,-1.5,1))
GAP={1:.28,3:.1,4:.38,5:.3,6:.14,7:.22,8:.16,9:.4,10:.22,12:.35,13:.12,14:.05,15:.06,16:.75,17:.4,18:.42,19:.55}
at=0; out=[]; TL=[]; PK={}
for i,(t,mood,_,_) in enumerate(L):
    C=[]
    for f in sorted(glob.glob(f'{d}/t{i:02d}_*.wav')):
        x,sr=sf.read(f); k=os.path.basename(f)[:-4]; w=WD.get(k,[]); er=lev(nm(t).split(),nm(' '.join(a[0] for a in w)).split()); m=meas(x,sr); nz=np.where(np.abs(x)>.02*np.abs(x).max())[0]; C.append((k,er,m[1],np.log(m[2]/m[0]),len(t)/((nz[-1]-nz[0])/sr)))
    a=np.array([c[2:] for c in C]); z=(a-a.mean(0))/(a.std(0)+1e-6); W=MOOD[mood]; sc=[-3*c[1]-max(0,c[2]-235)*.06-max(0,c[4]-23.5)*.5+float(np.dot(np.clip(z[j],-1.6,1.6),W[:3])) for j,c in enumerate(C)]; b=int(np.argmax(sc))
    if str(i) in OV: b=[c[0] for c in C].index(f't{i:02d}_{OV[str(i)]}')
    k,er,md,rg,sp=C[b]; PK[i]=k; x,sr=sf.read(f'{d}/{k}.wav'); h=int(.01*sr); e=np.array([np.sqrt(np.mean(x[q:q+h]**2)) for q in range(0,len(x)-h,h)]); on=np.where(e>e.max()*.03)[0]; s0=max(0,on[0]*h-int(.03*sr)); s1=min(len(x),(on[-1]+1)*h+int(.07*sr)); x=x[s0:s1]
    low=.93 if i==7 else 1.; tp=W[4]*{3:.86}.get(i,1)/low; sf.write('/tmp/a.wav',x,sr); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-af',f'asetrate={int(sr*low)},atempo={tp:.4f},aresample={SR}','/tmp/b.wav'],check=True); y,_=sf.read('/tmp/b.wav')
    y=y/np.sqrt(np.mean(y[np.abs(y)>.02*np.abs(y).max()]**2))*.11*10**(W[3]/20); n=int(.008*SR); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); D=len(y)/SR; g=GAP.get(i,.1); S=t.split(); hw=WD[k]; sh=s0/sr; r=(len(x)/sr)/D
    H=[]; 
    for w in hw:
        if H and w[0].startswith('-'): H[-1]=[H[-1][0],H[-1][1],w[2]]
        else: H.append(w)
    ws=[[q,round(max(0,(H[j][1]-sh)/r),3),round(max(.05,min(D,(H[j][2]-sh)/r)),3)] for j,q in enumerate(S)] if len(H)==len(S) else [[q,round(D*len(' '.join(S[:j]))/len(t),3),round(D*len(' '.join(S[:j+1]))/len(t),3)] for j,q in enumerate(S)]
    TL.append(dict(who='Y',at=round(at,3),d=round(D+g,3),words=ws)); out+=[y,np.zeros(int(g*SR))]; print(f'{i:2d} {k} {mood:9s} err{er} {md:.0f}Hz move{rg:.2f} {sp:.1f}ch/s at{at:.1f}','' if len(H)==len(S) else 'GUESSED TIMINGS','| '+' '.join(w[0] for w in hw) if er else ''); at+=D+g
y=np.concatenate(out+[np.zeros(int(.5*SR))]); TL[-1]['d']+=.5; sf.write('/tmp/v.wav',y,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v.wav','-af','highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','voice.wav'],check=True)
json.dump(dict(lines=TL),open('tl_full.json','w')); json.dump(PK,open('picks.json','w')); print('total',round(at+.5,1))
