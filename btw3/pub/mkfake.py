"""stand-in word timings so the pictures can be drawn before the voice is recorded"""
import json
t=0; o=[]
for l in open('script.txt').read().strip().split('\n'):
    l=l.replace('fucking','f***ing').replace('fuck','f***'); w=[]; u=0
    for x in l.split(): d=.13+.028*len(x); w.append([x,round(u,2),round(u+d-.02,2)]); u+=d+(.15 if x[-1] in ',:.?' else 0)
    o.append(dict(who='G',at=round(t,2),d=round(u+.1,2),words=w)); t+=u+.1
json.dump(dict(lines=o),open('tl_fake.json','w')); print(round(t,1))
