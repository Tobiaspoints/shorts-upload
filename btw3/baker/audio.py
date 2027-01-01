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
room(2, .09, .45, gain=1.15); room(4, .09, .45, gain=1.2); room(6, .05, .2, gain=1.05); room(9, .12, .22, gain=1.15); room(17, .2, .22, gain=1.15); room(20, .06, .15)
def creak(d=1.2, p=90): n = int(d * SR); t = np.arange(n) / SR; fr = p * (1 + .3 * np.sin(2 * np.pi * .7 * t) + .05 * rg.normal(size=n).cumsum() / 200); x = np.sign(np.sin(2 * np.pi * np.cumsum(fr) / SR)) ; return sosfilt(butter(2, [200, 1400], 'band', fs=SR, output='sos'), x) * np.hanning(n)
def splash(d=.9, g=1.): return (noise(d, 300, 5000, .01, .18) + .6 * noise(d, 120, 700, .005, .1)) * g
def scream(d, p): n = int(d * SR); t = np.arange(n) / SR; fr = p * (1 + .25 * np.sin(np.pi * t / d)) * (1 + .02 * np.sin(2 * np.pi * 6 * t)); x = sum(np.sin(2 * np.pi * np.cumsum(fr) / SR * k) / k for k in (1, 2, 3, 4)); return sosfilt(butter(2, [600, 2600], 'band', fs=SR, output='sos'), x) * np.hanning(n)
def steps(a, b, n, g): [f(a + (b - a) * i / n + .02 * rg.random(), noise(.09, 120, 1500, .002, .022), g * (.7 + .5 * rg.random())) for i in range(n)]
def sea(a, b, g): band(a, b, 180, 1100, g, .25, .5, .23); band(a, b, 60, 260, g * .8, .25, .3, .17)
def lap(a, b): t = a; 
def laps(a, b, g):
    t = a + .2
    while t < b - .4: f(t, noise(.5, 350, 2600, .08, .12), g * (.6 + .6 * rg.random())); t += .55 + .5 * rg.random()
sea(0, A(1), .16); f(.05, creak(1.9, 70), .07); f(W(0, 'And') - .1, creak(1.4, 52), .05)
f(E_(1) - .3, thud(), .9); f(E_(1) - .28, noise(.3, 300, 3000, .001, .05), .5); band(A(1), A(5), 60, 240, .05, .2)
sea(A(5), A(11), .07); steps(A(5), W(5, 'nobody'), 7, .22); band(A(5), A(8), 300, 1400, .05, .4, .5, .8)
y = W(7, 'Yeah'); f(y + .2, whoosh(), .5); f(y + .3, scream(.75, 620), .1); f(y + 1.0, thud(), .8); f(y + 1.0, creak(.5, 130), .1)
lo = W(9, 'Lower'); [f(lo + .35 + i * .11, noise(.05, 900, 5000, .001, .01), .22) for i in range(int((A(11) - lo - .35) / .11))]; f(lo + .3, creak(2., 110), .06); [f(A(9) + .6 + .28 * i, thud(), .4) for i in range(3)]
band(A(11), W(12, 'Chairs', 1), 60, 240, .06, .2); f(A(11) + .5, creak(1.8, 64), .06); dk = W(11, 'drink'); [f(dk + .25 + i * .2, slide(300 - 40 * i, 180, .09), .16) for i in range(2)]; f(dk - .35, ding(2600)[:int(.3 * SR)], .05)
w0 = W(12, 'So') - .1; k = 0; sea(W(12, 'Chairs', 1), A(13), .1)
while w0 + k * .62 < E_(12) - .1: f(w0 + k * .62 + .3, whoosh(), .28); f(w0 + k * .62 + 1.35, splash(.7), .22) if w0 + k * .62 + 1.35 < A(13) + .3 else 0; k += 1
h = W(13, 'massive') - .1; f(h, thud(), 1.2); f(h, noise(1.6, 60, 900, .002, .35), .9); f(h + .02, noise(.5, 800, 6000, .001, .07), .5); f(h + .2, creak(2.2, 44), .16); steps(h + .7, A(14), 26, .25); band(h + .5, A(14) + .2, 400, 1700, .12, .3, .6, 1.3); [f(h + .8 + .35 * i, scream(.5, 480 + 90 * (i % 3)), .03) for i in range(5)]
r, u = W(14, 'rode') - .35, W(14, 'I', 2) - .15; sea(A(14), r, .12); band(r, u + .1, 90, 900, .42, .8); band(r, u, 700, 4000, .12, 1.); f(W(14, 'Like'), slide(75, 38, 1.5), .22); f(u - .05, splash(1.3), .55)
laps(u, at, .11); band(u, at, 200, 900, .03, .5, .5, .2); f(E_(16) - .4, splash(.6), .2); f(W(17, 'Get') + .1, splash(1.1), .5); f(W(19, 'grabs') + .02, thud(), .8); f(W(19, 'grabs'), noise(.1, 800, 4000, .001, .02), .5); f(W(19, 'grabs') + .05, splash(.5), .2)
# score: a cheeky pulse that stops for the cold, then a warm chord when the hand arrives
def tune(a, b, seq, st, g):
    t = a; i = 0
    while t < b - .1: add(bed, t, pluck(m2f(seq[i % len(seq)]), .8), g * (1. if i % 4 == 0 else .7)); t += st; i += 1
D_ = (38, 50, 53, 57, 50, 53, 45, 53); pad(0, A(1), (38, 45, 50, 53), .07); tune(A(1) + .2, W(13, 'massive') - .3, D_, .27, .2)
t = A(5)
while t < A(10): add(bed, t, kick(), .22); add(bed, t + .54, hat(), .05); t += 1.08
t = W(12, 'Chairs', 1)
while t < h - .3: add(bed, t, kick(), .26); add(bed, t + .27, hat(), .06); t += .54
pad(h, u, (38, 39, 45, 50), .09); t = A(14)
while t < u - .2: add(bed, t, kick(), .3); t += .5
pad(u + .6, A(19), (38, 45, 52), .05); [add(bed, A(15) + 1.2 * i, rhodes((62, 57, 53, 52)[i % 4], 2.4), .08) for i in range(int((A(19) - A(15)) / 1.2))]
g_ = W(19, 'grabs'); pad(g_ + .1, A(22) + .3, (41, 48, 53, 57, 60), .1); pad(A(22), at - .05, (34, 46, 53, 58, 62), .1); [add(bed, g_ + .3 + .62 * i, rhodes(m, 2.6), .15) for i, m in enumerate((65, 69, 72, 69, 70, 67, 65, 64, 65, 69, 72, 77, 74, 72, 70, 69)) if g_ + .3 + .62 * i < at - .6]
finish(.5)
