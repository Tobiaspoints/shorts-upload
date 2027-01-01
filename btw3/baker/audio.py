"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voices in real places, ship sounds, a small tune"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
from scipy.signal import fftconvolve
def f(t, x, g): add(fx, max(0, t), x, g)
S_ = lambda i: TL[i]['at'] + max(w[2] for w in TL[i]['words']); E_ = lambda i: TL[i]['at'] + TL[i]['d']
np.save(os.path.join(os.path.dirname(os.path.abspath(tj)), 'env.npy'), np.array([min(1, np.sqrt(np.mean(voice[int(k * SR / FPS):int((k + 1) * SR / FPS)] ** 2)) / .2) for k in range(int(at * FPS) + 2)]))
def band(a, b, lo, hi, g, fade=.3, wob=0., wf=.3):
    n = int((b - a) * SR); t = np.arange(n) / SR; x = sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rg.normal(size=n)); x /= np.abs(x).max(); f(a, x * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / SR / fade) * (1 - wob + wob * np.sin(2 * np.pi * wf * t) ** 2), g)
def room(i, d, g, lo=250, hi=5000, gain=1.):  # the other people are in the scene, you are close to the ear
    a, b = int(A(i) * SR), int(E_(i) * SR); x = voice[a:b].copy(); n = int(d * SR * 3); ir = sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.exp(-np.arange(n) / SR / d); ir /= np.sqrt(np.sum(ir ** 2)); y = fftconvolve(x, ir)[:len(voice) - a]; voice[a:b] *= gain; voice[a:a + len(y)] += y * g
def creak(d=1.2, p=90): n = int(d * SR); t = np.arange(n) / SR; fr = p * (1 + .3 * np.sin(2 * np.pi * .7 * t) + .05 * rg.normal(size=n).cumsum() / 200); x = np.sign(np.sin(2 * np.pi * np.cumsum(fr) / SR)) ; return sosfilt(butter(2, [200, 1400], 'band', fs=SR, output='sos'), x) * np.hanning(n)
def splash(d=.9, g=1.): return (noise(d, 300, 5000, .01, .18) + .6 * noise(d, 120, 700, .005, .1)) * g
def scream(d, p): n = int(d * SR); t = np.arange(n) / SR; fr = p * (1 + .25 * np.sin(np.pi * t / d)) * (1 + .02 * np.sin(2 * np.pi * 6 * t)); x = sum(np.sin(2 * np.pi * np.cumsum(fr) / SR * k) / k for k in (1, 2, 3, 4)); return sosfilt(butter(2, [600, 2600], 'band', fs=SR, output='sos'), x) * np.hanning(n)
def steps(a, b, n, g): [f(a + (b - a) * i / n + .02 * rg.random(), noise(.09, 120, 1500, .002, .022), g * (.7 + .5 * rg.random())) for i in range(n)]
def sea(a, b, g): band(a, b, 180, 1100, g, .25, .5, .23); band(a, b, 60, 260, g * .8, .25, .3, .17)
def lap(a, b): t = a; 
def laps(a, b, g):
    t = a + .2
    while t < b - .4: f(t, noise(.5, 350, 2600, .08, .12), g * (.6 + .6 * rg.random())); t += .55 + .5 * rg.random()
def crowdy(a, b, g): band(a, b, 300, 1400, g, .2, .6, 3.1); band(a, b, 500, 2200, g * .5, .2, .7, 4.7)
def grunt(p, d=.35): n = int(d * SR); t = np.arange(n) / SR; fr = p * (1 - .35 * t / d); return sosfilt(butter(2, [250, 1500], 'band', fs=SR, output='sos'), sum(np.sin(2 * np.pi * np.cumsum(fr) / SR * k) / k for k in range(1, 7))) * np.hanning(n)
live = W(22, 'live') - .15
sea(0, A(1), .15); f(.03, creak(1.9, 70), .07); f(W(0, 'and') - .1, whoosh(), .2)
band(A(1), A(4), 60, 240, .05, .2); [f(A(1) + .3 + 1.25 * i, noise(.9, 200, 900, .35, .3), .1) for i in range(int((A(2) - A(1) - .6) / 1.25))]; f(A(2) - .1, thud(), 1.0); f(A(2) - .08, noise(.3, 300, 3000, .001, .05), .55); f(A(2) - .1, creak(.5, 120), .1); f(A(3) + .02, pop(.7), .12)
sea(A(4), A(9), .07); steps(A(4), W(4, 'nobody') - .1, 9, .24); crowdy(W(4, 'nobody') - .2, A(6) + .4, .05)
y = W(6, 'throw'); f(y + .15, whoosh(), .55); f(y + .2, scream(.8, 620), .11); f(y + .95, thud(), .85); f(y + .95, creak(.5, 130), .1); f(A(6) + .15, grunt(135), .05)
f(W(7, 'Boat'), ding(1320)[:int(.6 * SR)], .07); lo = W(8, 'leave'); [f(A(8) + .8 + .2 * i, thud(), .45) for i in range(3)]; [f(lo + i * .1, noise(.05, 900, 5000, .001, .01), .22) for i in range(int((A(9) - lo) / .1))]; f(lo, slide(520, 170, .9), .08)
c0 = W(10, 'Chairs', 1) - .15; band(A(9), c0, 60, 240, .06, .2); f(A(9) + .3, creak(1.8, 64), .07); dk = W(9, 'drink'); [f(dk + .22 + i * .17, slide(300 - 40 * i, 180, .09), .17) for i in range(3)]; f(W(9, 'have') - .2, ding(2600)[:int(.3 * SR)], .07); f(W(10, 'chairs') - .05, ding(1760)[:int(.8 * SR)], .09)
w0 = W(11, 'throw') - .35; k = 0; sea(c0, A(12), .1)
while w0 + k * .5 < E_(11) - .1:
    f(w0 + k * .5 + .24, whoosh(), .28)
    if w0 + k * .5 + 1.3 < A(12) + .3: f(w0 + k * .5 + 1.3, splash(.7), .24)
    k += 1
h = W(12, 'crack') - .05; f(h, thud(), 1.3); f(h, noise(1.6, 60, 900, .002, .35), .9); f(h + .02, noise(.5, 800, 6000, .001, .07), .55); f(h + .2, creak(2.2, 44), .16); steps(h + .3, A(13), 24, .26); crowdy(h + .3, A(13) + .2, .09); [f(h + .45 + .3 * i, scream(.5, 480 + 90 * (i % 3)), .03) for i in range(5)]
r, u = W(13, 'ride') - .35, A(14); sea(A(13), r, .12); band(r, u + .1, 90, 900, .42, .8); band(r, u, 700, 4000, .12, 1.); f(W(13, 'like'), slide(75, 38, 1.5), .22); f(u - .1, ding(1046)[:int(1. * SR)], .16); f(u + .05, splash(.5), .3)
laps(u, live, .12); band(u, live, 200, 900, .03, .5, .5, .2); [f(A(16) + .4 + .75 * i, splash(.35), .1) for i in range(int((A(17) - A(16) - .4) / .75))]; p_ = W(18, 'push'); f(W(17, 'no'), thud(), .4); f(p_ - .05, splash(1.1), .5); f(p_ - .05, whoosh(), .3)
g_ = W(20, 'grabs') - .05; f(g_, thud(), .9); f(g_, noise(.1, 800, 4000, .001, .02), .5); f(g_ + .05, splash(.5), .2); f(A(23) + .1, ding(1568), .07)
def tune(a, b, seq, st, g):
    t = a; i = 0
    while t < b - .1: add(bed, t, pluck(m2f(seq[i % len(seq)]), .8), g * (1. if i % 4 == 0 else .7)); t += st; i += 1
def beat(a, b, st, g):
    t = a; i = 0
    while t < b - .1: add(bed, t, kick() if i % 2 == 0 else snare(), g if i % 2 == 0 else g * .5); add(bed, t + st / 2, hat(), g * .22); t += st; i += 1
D_, G_ = (50, 57, 62, 57, 53, 57, 62, 57), (48, 55, 60, 55, 46, 53, 58, 53); S = .2
pad(0, A(1) - .05, (38, 45, 50, 53), .07); tune(A(2), A(6), D_ + G_, S, .16); beat(A(2), A(6), .4, .2); tune(y + 1.0, A(9), D_ + G_, S, .16); beat(y + 1.0, A(9), .4, .2); tune(A(9) + .2, W(10, 'chairs') - .2, (50, 53, 57, 53), .4, .14); tune(c0, h - .1, D_ + G_, S, .18); beat(c0, h - .1, .4, .26)
pad(h, r + .2, (38, 39, 45, 50), .09); pad(r, u, (38, 45, 50, 53, 57), .11); beat(A(13), u - .1, .4, .24)
tune(u + .5, A(15), (50, 57, 53, 57), .4, .13); pad(A(15), g_ - .2, (38, 45, 52), .05); [add(bed, A(15) + 1.0 * i, rhodes((62, 57, 53, 52)[i % 4], 2.2), .09) for i in range(int((A(19) - A(15)) / 1.0))]
pad(g_ + .1, live + .2, (41, 48, 53, 57, 60), .1); [add(bed, g_ + .2 + .5 * i, rhodes(m, 2.2), .15) for i, m in enumerate((65, 69, 72, 69, 70, 67, 65, 64, 65, 69, 72, 77)) if g_ + .2 + .5 * i < live]
tune(live, at - .5, (53, 60, 65, 60, 58, 62, 65, 62), S, .17); beat(live, at - .7, .4, .2); pad(live, at - .05, (41, 48, 53, 57), .07)
finish(.5)
