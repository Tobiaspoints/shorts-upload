"""the opening only: cut the full timeline into one line per picture. writes tl.json, env.npy, open.wav"""
import json,numpy as np,soundfile as sf
T=json.load(open('tl_full.json'))['lines']; W=[[w,a+l['at'],b+l['at']] for l in T[:5] for w,a,b in l['words']]; N=[7,7,0,7,8,10,0]; L=[l.split() for l in open('mkfake.py').read().split('L=[')[1].split(']\n')[0].strip('"').split('","')]
n0=len(T[0]['words']); cut=[0,7,n0,n0+len(T[1]['words'])]; cut+=[cut[-1]+6,cut[-1]+14,cut[-1]+25]; END=T[5]['at']+.35; r=[]
for i,c in enumerate(cut):
    e=cut[i+1] if i+1<len(cut) else len(W); w=W[c:e]; at=0 if i==0 else w[0][1]-.05; en=W[e][1]-.05 if i+1<len(cut) else END; r.append(dict(who='Y',at=round(at,3),d=round(en-at,3),words=[[a.replace('fucking','f***ing').replace('fuck','f***'),round(b-at,3),round(q-at,3)] for a,b,q in w])); print(round(at,2),round(en-at,2),' '.join(x[0] for x in w))
json.dump(dict(lines=r),open('tl.json','w')); z,sr=sf.read('voice.wav'); n=int(END*sr); z=z[:n]; z[-2400:]*=np.linspace(1,0,2400); sf.write('open.wav',z,sr); g=sr//24; np.save('env.npy',np.array([min(1,np.sqrt(np.mean(z[i*g:(i+1)*g]**2))/.2) if (i+1)*g<len(z) else 0 for i in range(int(END*24)+2)]))
