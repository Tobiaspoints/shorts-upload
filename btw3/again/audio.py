"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voice and light effects only: the real song goes underneath in the app"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']; G = .5
def f(t, x, g): add(fx, t, x, g * G)
def rumble(a, b, g=1., lo=45, hi=170):
    n = int((b - a) * SR); r = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / SR / .25); f(a, sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rg.normal(size=n)) * r, g * .5)
def passby(t, d=1.5, g=.5): n = int(d * SR); f(t, sosfilt(butter(2, [150, 1100], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.hanning(n) ** 1.5, g)
print('length', round(at, 2), 'lines', [round(l['d'], 2) for l in TL])
rumble(0, A(9) if 0 else A(8), .5); rumble(A(9), at, .5)
f(W(0, 'And') - .1, ding(990), .1); passby(W(0, 'And') + .2, 1.7, .6); f(W(1, "You're") - .1, pop(1.2), .25); f(W(2, 'The') - .3, whoosh(), .35); f(W(2, 'And') - .1, pop(1.4), .35); f(W(3, 'She') - .15, pop(1.1), .25)
f(A(4) - .05, ding(990), .14); passby(W(4, 'She') - .2, 2.0, .9); f(W(5, 'See') - .35, whoosh(), .3); f(W(6, 'Same') + .3, noise(.05, 1500, 7000, .005, .02), .4); passby(W(6, 'Nobody') - .7, 1.6, .45)
a, b = A(7) - .1, W(7, 'And', 1) - .1; n = int((b - a) * SR); f(a, sosfilt(butter(2, [900, 7000], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / SR / .12), .07); passby(A(7), 1.4, .4)
f(W(8, 'Which') - .3, whoosh(), .35); [f(W(8, 'Which') + i * .11, tone(660 * 2 ** (k / 12), .9, .004, .3, (.5, .15)), .1) for i, k in enumerate((0, 4, 7, 11, 14))]; f(W(8, 'might') - .1, noise(.7, 1500, 8000, .1, .2), .35)
f(W(9, 'off') - .02, noise(.05, 900, 6000, .002, .015), .9); f(W(9, 'off'), slide(420, 90, .3), .14); passby(A(11) - .1, 1.8, .8); f(A(11) + .4, ding(1320), .08)
a = A(12) + .15; n = int(.9 * SR); f(a, sosfilt(butter(2, [250, 900], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.hanning(n) * (1 + .4 * np.sin(2 * np.pi * 38 * np.arange(n) / SR)), .3)
f(W(13, 'green') - .1, ding(990), .14); f(W(13, 'Nobody') - .1, ding(1320), .08); k = (W(14, 'She') - A(14)) / 2; [f(x - .12, whoosh(), .4) for x in (A(14), A(14) + k, W(14, 'She') - .1)]; f(E_(14) - .95, pop(1.3), .3); finish(0)
