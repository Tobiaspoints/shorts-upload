"""speech bubbles, stamps and caption colours. writes cap/caps.json"""
import json,re
T=json.load(open('tl.json'))['lines']; n=lambda s:re.sub(r'[^a-z0-9]','',s.lower()); W=lambda i,w,k=0:T[i]['at']+[x[1] for x in T[i]['words'] if n(x[0]).startswith(w)][k]; A=lambda i:T[i]['at']; E=lambda i:A(i)+T[i]['d']
b=lambda t,e,s,x,y,tail,**k:dict(bubble=1,t=round(t,2),d=round(max(.3,e-t),2),s=s,x=x,y=y,tail=tail,**k); g=lambda t,d,s,size,y,**k:dict(t=round(t,2),d=round(d,2),s=s,size=size,y=y,**k)
C=dict(hot=['fing','f','1999','keith','2003','eighty','seven','2027','magician','headbutt'],y=1330,size=124,group=[3,13],base=dict(G='#ffffff',K='#7ff0e0',B='#e9b0ff',M='#ffb0d0'))
h=W(2,'head')+.08; hb=W(16,'headbutt')+.18; p=W(6,'pint')+.12
C['stamps']=[g(h,.7,'BONK!',250,330),b(W(2,'the',1) if 0 else W(2,'and',1)+.5,W(2,'so')-.15,'could kill him',540,280,[20,150],size=74),g(W(4,'until')+.1,W(4,'and',1)-W(4,'until')-.2,'BRRRING!',190,300,col='#7ffff0'),g(p,.6,'PLOP',260,330,col='#8fd4ff'),g(W(7,'watch')+.05,.7,'BEEP',200,330,col='#7dffb0'),g(A(9)+.1,min(1.2,T[9]['d']-.2),'...',260,300,col='#ffffff'),g(hb,.7,'BONK!',270,330)]
json.dump(C,open('cap/caps.json','w'),indent=0)
