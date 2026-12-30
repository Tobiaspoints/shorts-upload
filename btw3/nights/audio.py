"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voice and light effects only: the real song goes underneath in the YouTube app"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']; G = .55
def f(t, x, g): add(fx, t, x, g * G)
print('flip at', round(A(6), 2), 'of', round(at, 2), 'line lengths', [round(l['d'], 2) for l in TL])
f(W(0, 'And') - .1, pop(1.2), .4); f(A(1) - .3, whoosh(), .4)
for i in range(5): f(W(2, 'copy') - .1 + i * .17, noise(.07, 1500, 7000, .01, .02), .22)
for x in (W(2, 'burger'), W(2, 'insurance')): f(x - .3, whoosh(), .35)
[f(W(2, 'burger') - .02 + i * .16, pop(.7 + .1 * i), .35) for i in range(5)]; t = W(2, 'insurance') + .1
while t < W(2, 'He') - .15: f(t, thud(), .35); t += .45
h = W(2, 'He') - .08; e = E_(2) - h - .5; [f(h + i * e / 11 + .06, pop(.8 + .08 * i), .4) for i in range(11)]
f(W(3, 'years') - .3, noise(.3, 900, 5000, .05, .1), .5); f(W(3, 'years') - .02, thud(), .5); f(W(4, 'Sunny') - .1, pop(1.3), .3)
f(A(5) + .3, slide(500, 900, max(.5, A(6) - A(5) - .5)), .1); f(A(6) - .3, noise(.35, 300, 3500, .25, .3), .9); f(A(6), thud(), 1.4); f(A(6) + .02, tone(52, 1.6, .004, .6, (1, .4)), .8)
s = W(7, 'And') - .1; f(s, sosfilt(butter(2, [400, 5000], 'band', fs=SR, output='sos'), rg.normal(size=int((A(9) - s) * SR))) * np.minimum(1, np.minimum(np.arange(int((A(9) - s) * SR)) / SR / .4, np.arange(int((A(9) - s) * SR))[::-1] / SR / .4)), .05)
for x in (W(7, 'storm') - .1, W(8, 'Hurricane') - .05, W(8, 'It')): f(x, noise(1.5, 40, 260, .02, .5), 2.2)
f(W(8, 'It') + .3, noise(.5, 500, 4000, .02, .12), .5); f(A(10) - .1, pop(1), .3)
al = W(10, 'The') - .1; [f(al + i * .075, pop(1.6), .12) for i in range(20)]; m = W(10, 'middle') - .1; f(m, ding(1320), .14); f(m, thud(), .6)
f(A(11) - .2, whoosh(), .4); [f(W(12, 'back') - .45 + i * .07, pop(.8 + .15 * i), .4) for i in range(5)]; f(W(12, 'back') - .1, cheer(max(.7, E_(12) - W(12, 'back')), .25), .8)
g = W(13, 'Go'); f(g - .05, slide(700, 180, .5), .15); f(at - .55, slide(200, 700, .45), .12); finish(0)
