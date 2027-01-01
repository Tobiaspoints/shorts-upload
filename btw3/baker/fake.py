import json
L=[l.strip().split('|',1) for l in open('lines.txt') if l.strip()]; at=0; T=[]
for w,l in L:
    q=[];u=0
    for x in l.split(): d=.12+.045*len(x); q.append([x,round(u,3),round(u+d,3)]); u+=d+(.3 if x[-1] in '.?!,' else .03)
    T.append(dict(who=w,at=round(at,3),d=round(u+.25,3),words=q)); at+=u+.25
json.dump(dict(lines=T),open('tl_fake.json','w')); print(at)
