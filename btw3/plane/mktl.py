"""Cut the pauses, quicken, and carry the word timings along. usage: mktl.py voice.mp3 words.json lines.txt"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
src,wj,lt=sys.argv[1:4]; SP=1.091; MP=.16
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','48000','/tmp/t.wav'],check=True); x,sr=sf.read('/tmp/t.wav'); h=480
e=np.array([np.sqrt(np.mean(x[k:k+h]**2)) for k in range(0,len(x)-h,h)]); q=e<max(e)*.02; out=[]; A=[(0,0)]; k=0; n0=0
while k<len(q):
    j=k
    while j<len(q) and q[j]==q[k]: j+=1
    s=x[k*h:j*h]
    if q[k] and len(s)>MP*sr:
        n=int(MP*sr/2); f=np.linspace(1,0,n); s=np.concatenate([s[:n]*f,s[-n:]*f[::-1]]); A+=[(k*h+n,n0+n),(j*h-n,n0+n)]
    out.append(s); n0+=len(s); A.append((j*h,n0)); k=j
y=np.concatenate(out); sf.write('/tmp/u.wav',y,sr); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/u.wav','-af',f'atempo={SP},loudnorm=I=-16:TP=-1.5','-ar','48000','voice.wav'],check=True)
m=lambda t: float(np.interp(t*sr,[a for a,_ in A],[b for _,b in A]))/sr/SP
W=[[a,round(m(b),3),round(m(c),3)] for a,b,c in json.load(open(wj))]; L=[l.strip() for l in open(lt) if l.strip()]; T=[]; i=0
for l in L: n=len(l.split()); T.append(W[i:i+n]); i+=n
D=sf.info('voice.wav').duration+.5; r=[]
for k,w in enumerate(T): at=0 if k==0 else w[0][1]-.04; en=T[k+1][0][1]-.04 if k+1<len(T) else D; r.append(dict(who='Y',at=round(at,3),d=round(en-at,3),words=[[a,round(b-at,3),round(c-at,3)] for a,b,c in w]))
json.dump(dict(lines=r),open('tl.json','w')); z,sr=sf.read('voice.wav'); g=sr//24; np.save('env.npy',np.array([min(1,np.sqrt(np.mean(z[i*g:(i+1)*g]**2))/.2) if i*g<len(z)-g else 0 for i in range(int(D*24)+2)])); [print(round(a['at'],2),round(a['d'],2),' '.join(w[0] for w in a['words'])) for a in r]
