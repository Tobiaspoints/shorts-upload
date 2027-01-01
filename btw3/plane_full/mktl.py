"""full timeline: the opening's 7 pictures, then the other 16 lines. writes tl.json, env.npy"""
import json,os,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); P=H+'/../plane/'; T=json.load(open(P+'tl_full.json'))['lines']; O=json.load(open(P+'tl.json'))['lines']; O[-1]['d']=round(T[5]['at']-O[-1]['at'],3); L=O+T[5:]
for l in L: l['words']=[[w.replace('fucking','f***ing').replace('fuck','f***'),a,b] for w,a,b in l['words']]
json.dump(dict(lines=L),open(H+'/tl.json','w')); z,sr=sf.read(P+'voice.wav'); g=sr//24; n=int((L[-1]['at']+L[-1]['d'])*24)+2; np.save(H+'/env.npy',np.array([min(1,np.sqrt(np.mean(z[i*g:(i+1)*g]**2))/.2) if (i+1)*g<len(z) else 0 for i in range(n)]))
for i,l in enumerate(L): print(i,l['at'],l['d'],l['words'][0][0])
