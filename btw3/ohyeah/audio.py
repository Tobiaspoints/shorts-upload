"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voice and light effects only: the real song goes underneath in the app"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']; G = .5
def f(t, x, g): add(fx, max(0, t), x, g * G)
def band(a, b, lo, hi, g, fade=.15): n = int((b - a) * SR); f(a, sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / SR / fade), g)
print('length', round(at, 2), 'lines', [round(l['d'], 2) for l in TL])
band(0, W(0, 'But') - .1, 60, 400, .12); f(W(0, 'But') - .3, whoosh(), .4); f(W(0, 'cried') - .1, ding(660), .07); f(A(1) - .1, whoosh(), .35); f(A(2) - .2, whoosh(), .35)
[f(W(2, 'hardly') + i * .19, thud(), .12) for i in range(5)]; f(W(2, 'dies') - .05, ding(440), .1); f(A(3) - .1, pop(1.2), .3); f(W(3, 'He') - .3, whoosh(), .4)
[f(W(3, "He's") + .05 + i * .16, pluck(m2f(m), .5), .2) for i, m in enumerate((64, 65.4, 58.6, 70.5))]; f(A(4) - .2, whoosh(), .35); f(W(4, 'Just') - .15, whoosh(), .3); f(W(4, 'cracked') - .02, noise(.12, 2500, 11000, .001, .03), .6)
f(A(5) - .05, pop(1.3), .35); f(W(5, 'album') - .1, ding(1320), .12); f(W(5, 'album'), cheer(1.6, .12), .5); f(W(5, 'And') - .3, whoosh(), .35); f(W(5, 'museum') - .05, ding(990), .07)
f(W(6, 'number') - .12, ding(1320), .14); f(W(6, 'number') - .1, cheer(1.7, .14), .6); [f(W(6, 'Everyone') + i * .05, pop(1 + .1 * i), .18) for i in range(7)]; f(A(7) - .1, pop(.9), .3)
[f(W(7, 'misses') - .1 + i * .14, thud(), .55) for i in (0, 1)]; [f(W(7, 'misses') + .45 + i * .22, noise(.16, 1500, 8000, .02, .05), .3) for i in range(3)]; f(W(8, 'broken') - .08, noise(.2, 700, 6000, .001, .05), .55); f(W(8, 'broken') - .08, slide(500, 120, .4), .14); band(A(8) - .1, W(8, 'He') - .1, 900, 7000, .05)
f(W(8, 'He') - .3, whoosh(), .3); f(W(8, 'And') - .15, pop(.8), .3); f(W(8, 'happier') - .25, pop(1.5), .35); f(A(9) - .25, whoosh(), .3); f(W(9, 'presses') + .05, noise(.05, 900, 6000, .002, .015), .8); f(W(9, 'about') - .3, whoosh(), .35); f(A(10) - .2, whoosh(), .35); f(W(10, 'Spider') - .05, ding(1320), .08)
f(W(11, 'Oh') - .15, thud(), .5); f(W(11, 'question') - .1, pop(1.5), .4); f(W(11, "hasn't") - .1, pop(.8), .25); k = (W(12, 'every') - .15 - A(12)) / 4; [f(A(12) + i * k - .1, whoosh(), .35) for i in range(5)]; finish(0)
