import sys,soundfile as sf,numpy as np
for p in sys.argv[1:]:
    x,sr=sf.read(p); h=int(sr*.03); e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]); f=[]
    for i in range(0,len(x)-3*h,h):
        s=x[i:i+2*h]
        if np.sqrt(np.mean(s**2))<.02: continue
        a=np.correlate(s,s,'full')[len(s)-1:]; lo,hi=sr//350,sr//70; k=lo+np.argmax(a[lo:hi])
        if a[k]/a[0]>.5: f.append(sr/k)
    print(p,round(len(x)/sr,1),'s quiet',round(float(np.mean(e<.015)),2),'pitch',*np.percentile(f,[10,50,90]).round())
