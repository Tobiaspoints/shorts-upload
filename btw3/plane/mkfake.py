"""stand-in word timings (5 words a second) so the pictures can be drawn before the voice is picked"""
import json
L=["You're in a plane full of people","and it's just run out of fuel,","and the worst part is you're the one who filled it up.","It's your first day as co-pilot,","and this morning the fuel gauge was broken,","so you worked it out yourself with a pen and paper,","and you were actually pretty proud of that until about ten seconds ago."]
t=0; o=[]
for l in L:
    w=[[x,round(.2*i,2),round(.2*i+.18,2)] for i,x in enumerate(l.split())]; d=round(.2*len(w)+(.15 if l[-1] in ',.' else 0),2); o.append(dict(who='G',at=round(t,2),d=d,words=w)); t+=d
json.dump(dict(lines=o),open('tl_fake.json','w')); print(round(t,2))
