"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voices, ship sounds and a quiet original score"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
def f(t, x, g): add(fx, max(0, t), x, g)
def S_(i): return TL[i]['at'] + max(w[2] for w in TL[i]['words'])
E_ = lambda i: TL[i]['at'] + TL[i]['d']
def band(a, b, lo, hi, g, fade=.3, wob=0.):
    n = int((b - a) * SR); t = np.arange(n) / SR; x = sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rg.normal(size=n)); x /= np.abs(x).max(); f(a, x * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / SR / fade) * (1 - wob + wob * np.sin(2 * np.pi * .23 * t + 1)), g)
def hum(a, b, g, fade=.6):  # the engines, felt through the mast
    n = int((b - a) * SR); t = np.arange(n) / SR; x = (np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 82.5 * t) + .3 * np.sin(2 * np.pi * 110 * t)) * (1 + .35 * np.sin(2 * np.pi * 1.25 * t)); f(a, x * np.minimum(1, np.minimum(t, b - a - t) / fade), g)
def shipbell(): return sum(g * tone(620 * r, 2.4, .001, dc) for r, g, dc in ((.5, .35, 1.1), (1, .8, .8), (1.19, .35, .7), (2.0, .5, .45), (2.74, .3, .3), (4.1, .16, .15))) + noise(2.4, 2000, 9000, .001, .012) * .4
for i in (10, 12):  # the bridge, down the telephone
    a, b = int(A(i) * SR), int(E_(i) * SR); x = sosfilt(butter(3, [380, 2900], 'band', fs=SR, output='sos'), voice[a:b]); voice[a:b] = np.tanh(x * 9) * .16
for i in (0,):  # echo inside the steel mast
    a, b = int(A(i) * SR), int(E_(i) * SR); x = voice[a:b].copy()
    for d, g in ((.031, .35), (.067, .28), (.113, .2), (.171, .14), (.25, .08)): k = int(d * SR); voice[a + k:b + k] += x[:len(voice[a + k:b + k])] * g
HIT = S_(14) + .55; SEE = A(7) - .1; s1, s17, s20, s21 = A(1), A(17), A(20), A(21)
hum(0, HIT + 1.9, .03, 1.5)
[f(.25 + i * .48, noise(.12, 250, 1800, .002, .03) + tone(330, .12, .001, .03) * .3, .3) for i in range(int(A(1) / .48))]
band(s1 - .2, s17, 200, 900, .09, .5, .4); band(s17, s20, 200, 700, .05, .5, .3)
b, p = W(2, "That's") - .2, W(2, "That's", 1) - .2; f(b + .45, shipbell(), .1); f(p + .1, noise(.05, 900, 6000, .002, .015), .4)
f(A(3) + .1, slide(260, 420, .35) * .4 + noise(.35, 600, 2500, .05, .1), .12); [f(A(3) + .75 + i * .32, noise(.08, 200, 1400, .002, .02), .45) for i in range(3)]
[f(S_(6) + .6 + i * .3, noise(.2, 900, 4500, .05, .06), .13) for i in range(8)]
e = S_(9) + .3; st = (E_(9) - e) / 3; [f(e + .22 + i * st * .93, shipbell(), .42) for i in range(3)]; f(A(10) - .1, noise(.06, 900, 6000, .002, .015), .8)
f(S_(12) + .12, noise(.05, 700, 5000, .002, .012), .9)
band(HIT - .15, HIT + 2.3, 40, 260, .55, .35); band(HIT, HIT + 1.9, 500, 2600, .13, .3); n = int(1.8 * SR); tt = np.arange(n) / SR; f(HIT, np.sin(2 * np.pi * np.cumsum(70 + 14 * np.sin(2 * np.pi * 3.1 * tt) + 9 * rg.normal(size=n).cumsum() / 300) / SR) * np.hanning(n), .2)
[f(HIT + .5 + .11 * i + .05 * rg.random(), thud() * .5 + noise(.4, 1800, 8000, .001, .035), .12 + .14 * rg.random()) for i in range(17)]
band(A(19) - .2, s20, 300, 1600, .11, 1.2, .3)
band(s20 - .1, s21, 150, 1100, .09, .4, .5); [(f(s20 + .3 + i * 1.1, noise(.7, 350, 2600, .18, .2), .2), f(s20 + .1 + i * 1.1, slide(190, 240, .22), .035)) for i in range(int((s21 - s20 - .5) / 1.1))]
o = S_(20) + 1.7; [f(o + k, noise(.05, 1500, 7000, .001, .012), .5) for k in (0, .22, .47, .74)]; f(o + .75, slide(75, 38, 2.0), .3); band(o + .6, s21, 45, 160, .2, .5)
f(s21 - .12, thud(), .25); [f(s21 + .2 + i * .5, noise(.03, 1800, 6000, .001, .006), .16 if i % 2 else .22) for i in range(int((at - s21 - .3) / .5))]
# score: nothing at first, dread from the first sight of the ice, a lament in the lifeboat
pad(max(0, S_(6) + .5), E_(9), (38, 45, 50), .07); pad(E_(9) - .8, A(13), (38, 45, 50, 51), .09); pad(A(13) - .6, HIT + .9, (38, 45, 50, 53, 57), .11)
q = E_(9) - 1.4; i = 0
while q < HIT - .1: add(bed, q, kick(), .32 if i % 2 == 0 else .2); q += .5 - .16 * min(1, max(0, (q - E_(9)) / (HIT - E_(9)))); i += 1
pad(A(19), s20 + .6, (38, 45), .07); pad(s20 - .3, s20 + 3.4, (38, 45, 53, 57), .11); pad(s20 + 2.8, s21 + .4, (34, 46, 50, 53), .12); [add(bed, s20 + .3 + i * .78, rhodes(m, 2.6), .13) for i, m in enumerate((69, 65, 62, 64, 65, 62, 58, 57)) if s20 + .3 + i * .78 < s21 - .4]
pad(A(22) + .2, at - .05, (38, 45, 50), .1); add(bed, S_(22) + .15, rhodes(50, 2.2), .22); add(bed, S_(22) + .15, rhodes(38, 2.2), .25)
finish(1.0)
