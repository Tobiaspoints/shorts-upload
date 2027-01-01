"""stamps and speech bubbles that follow the word timings. usage: mkcaps.py   reads tl.json, writes caps.json"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(f'{H}/tl.json'))['lines']; n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def W(i, w, k=0): m = [x[1] for x in TL[i]['words'] if n(x[0]).startswith(n(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
E = lambda i: TL[i]['at'] + TL[i]['d']; A = lambda i: TL[i]['at']
b = lambda t, e, s, x, y, tail, **k: dict(bubble=1, t=round(t, 2), d=round(e - t, 2), s=s, x=x, y=y, tail=tail, **k)
g = lambda t, d, s, size, y, **k: dict(t=round(t, 2), d=d, s=s, size=size, y=y, **k)
ST = [g(.1, 1.7, 'TRUE STORY', 110, 250), g(A(1) + .1, 1.25, '11:40 PM', 150, 330), g(A(2) - .05, .5, 'BANG!', 230, 420, col='#ff5a4a'), b(W(2, 'get'), E(2), 'BREAD! LIFEBOATS!\nNOW!', 540, 170, [60, 130]), g(W(3, 'what') - .05, 1.1, '???', 190, 300),
      b(W(4, 'nobody'), E(4), 'no thanks', 330, 430, [-60, 150]), b(W(5, "I'm"), E(5), 'NOT IN THAT!', 540, 190, [60, 140]), g(W(6, 'throw') + .35, .8, 'AAAARGH!', 170, 330, col='#ffffff'), g(W(7, 'Boat'), 1.1, 'BOAT 10', 180, 330), b(W(8, 'without'), E(8), 'BYE!', 400, 330, [-40, 150]), g(W(9, 'drink') + .1, round(A(10) - W(9, 'drink') - .1, 2), 'GLUG', 190, 330),
      b(W(10, 'then'), W(10, 'chairs') - .3, 'hmm...', 800, 190, [-60, 120], size=84), g(W(11, 'fifty'), 1.1, '50 CHAIRS', 170, 300), g(W(12, 'crack') - .03, .7, 'CRACK!', 260, 400, col='#ff5a4a'), g(W(14, 'Your'), 1.1, 'DING!', 200, 300), g(W(15, 'minus') - .05, 1.3, '-2°C', 230, 340, col='#8fd6ff'), g(A(16) + .1, 1.3, '2 HOURS', 190, 330), b(W(17, 'no'), E(17), 'NO ROOM, MATE!', 540, 250, [20, 150]), g(W(22, 'forty') - .1, 1.4, '44 YEARS LATER', 105, 230)]
json.dump(dict(y=1430, size=92, group=[3, 16], hot=['titanic', 'bread'], base=dict(Y='#ffffff'), hold=.35, pill=[[0, W(0, 'and') - .12], [W(13, 'Titanic') - .1, E(13)]], stamps=ST), open(f'{H}/caps.json', 'w'), indent=0)
