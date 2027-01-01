"""Shorten pauses and quicken to the pace of the videos Johnathan likes. usage: tight.py in out [max_pause=.2] [speed=1.12]"""
import sys,subprocess,numpy as np,soundfile as sf
i,o=sys.argv[1:3]; mp=float(sys.argv[3]) if len(sys.argv)>3 else .2; sp=float(sys.argv[4]) if len(sys.argv)>4 else 1.12
subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-ac','1','-ar','48000','/tmp/t.wav'],check=True); x,sr=sf.read('/tmp/t.wav'); h=480
e=np.array([np.sqrt(np.mean(x[k:k+h]**2)) for k in range(0,len(x)-h,h)]); q=e<max(e)*.02; out=[];k=0
while k<len(q):
    j=k
    while j<len(q) and q[j]==q[k]: j+=1
    s=x[k*h:j*h]
    if q[k] and len(s)>mp*sr:
        n=int(mp*sr/2); f=np.linspace(1,0,n); s=s[:n]*f+0*f; s=np.concatenate([s,x[j*h-n:j*h]*f[::-1]]) if 0<k and j<len(q) else s[:n]
    out.append(s); k=j
y=np.concatenate(out); sf.write('/tmp/u.wav',y,sr)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/u.wav','-af',f'atempo={sp},loudnorm=I=-15:TP=-1.5','-ar','48000','-b:a','192k',o],check=True)
print(o,round(len(x)/sr,2),'->',round(len(y)/sr/sp,2))
