import json
L=[l.strip() for l in open('/home/user/shorts-upload/btw/night/lines.txt')];o=[];at=0
for l in L:
    w=l.split();d=len(w)/2.5+.6;o.append(dict(d=d,at=at,words=[[x,i/2.5+.1,i/2.5+.4] for i,x in enumerate(w)]));at+=d
json.dump({'lines':o},open('fake.json','w'))
