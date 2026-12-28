"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   original music for the Eminem, Lose Yourself story"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']
CH = [(45, 60, 64, 69), (41, 60, 65, 69), (36, 60, 64, 67), (43, 59, 62, 67)]  # Am F C G, piano-led and ours: nothing taken from the record
BAR = 60 / 92 * 4; Q = BAR / 16; K_, S_, H_, H2 = kick(), snare(), hat(), hat(1)
def piano(m, d, g=1.):
    n = int(d * SR); t = np.arange(n) / SR; f = m2f(m); return g * sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.6 + .9 * k)) / k ** 1.25 for k in range(1, 8)) * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .05)
def sub(m, d, g): n = int(d * SR); t = np.arange(n) / SR; f = m2f(m); return g * (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .2 * np.sin(6 * np.pi * f * t)) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .06) * np.exp(-t * .8)
def groove(a, b, drums=1., keys=1., bass=1., strings=0.):
    t = a; j = 0
    while t < b - .03:
        c = CH[(j // 16) % 4]; st = j % 16
        if keys and st in (0, 2, 5, 8, 10, 13): add(bed, t, piano(c[1 + (st % 3)] + (12 if st in (5, 13) else 0), .8), .42 * keys)
        if keys and st == 0: [add(bed, t, piano(m, 1.8), .26 * keys) for m in c]
        if bass and st in (0, 6, 8, 14): add(bed, t, sub(c[0] - (0 if c[0] < 42 else 12) , Q * 2.6, .62 * bass))
        if strings and st % 2 == 0: [add(bed, t, pluck(m2f(m + 12), .3), .16 * strings) for m in c[1:3]]
        if drums:
            if st in (0, 6, 10): add(bed, t, K_, .95 * drums)
            if st in (4, 12): add(bed, t, S_, .8 * drums)
            if st % 2 == 0: add(bed, t, H2 if st == 14 else H_, .3 * drums)
        t += Q; j += 1
def lull(a, b, g=.3):
    t = a; j = 0
    while t < b - .3: c = CH[(j // 4) % 4]; add(bed, t, piano(c[1 + (0, 1, 2, 1)[j % 4]] + 12, 1.4), g); t += BAR / 4; j += 1
def snore(a, b, g=.2):
    t = a
    while t < b - .5: add(fx, t, noise(.9, 90, 420, .45, .5), g); add(fx, t + 1.1, slide(520, 330, .5), g * .16); t += 2.2
def scrib(a, b, g=.1):
    t = a
    while t < b: add(fx, t, noise(.09, 2500, 7000, .02, .03), g); t += rg.uniform(.09, .17)
def phone(a, b, g=.13):
    """Old bell phone, in step with the picture: rings for .62 of every .8 s."""
    k = int(a * 1.25)
    while k / 1.25 < b:
        t = k / 1.25
        if t >= a - .05: [add(fx, t + q * .042, ding(1900 if q % 2 else 1560)[:int(.12 * SR)], g) for q in range(11)]
        k += 1
m = W(0, 'man') - .22; groove(0, m, 1, 1, 1, 1); add(fx, 0, cheer(m + .15, .24)); add(fx, m - .05, slide(700, 150, .35), .3); snore(m + .25, A(1) - .2, .3); lull(m + .3, A(1) - .1, .22)
add(fx, A(1) - .35, whoosh(), .4); add(fx, A(1), thud(), .8); groove(A(1), A(2) - .1, 1, 1, 1, 1)
groove(A(2), W(2, 'And') - .1, .7, .8, .9); add(fx, A(2) + .82, pop(1.6), .5); add(fx, A(2) + .84, thud(), .5); c = W(2, 'cameras') - .1; lull(W(2, 'And'), A(3), .3); [add(fx, c + k * .165, thud(), .22) for k in range(int((E_(2) - c) / .165))]
lull(A(3), A(4) - .1, .34); scrib(A(3) + .1, A(4) - .3)
groove(A(4), A(5) - .1, .7, .9, .9); [add(fx, x, thud(), .6) for x in (W(4, 'squeezes') + .3, W(4, 'Keyboards') + .1, W(4, 'microphone') + .1)]; [add(fx, x - .1, slide(300, 900, .2), .16) for x in (W(4, 'squeezes'), W(4, 'Keyboards'), W(4, 'microphone'))]
b = W(5, 'But') - .06; t = A(5); j = 0
while t < b - .1: ch = CH[(j // 8) % 4]; [add(bed, t + k * .012, pluck(m2f(x - 12 if k else ch[0]), .5), .5) for k, x in enumerate((ch[0], ch[1], ch[3]))]; t += Q * (2 if j % 3 else 3); j += 1
add(fx, b - .05, slide(520, 140, .45), .3); [add(bed, b + .5 + k * .6, piano(x, 1.2), .4) for k, x in enumerate((69, 67, 64))]
n = W(6, 'And') - .06; lull(A(6), n, .34); scrib(A(6) + .1, n - .2); add(fx, n - .1, whoosh(), .35); add(fx, n, thud(), .8); groove(n, A(7) - .1, 1.1, 1, 1, 1)
h = W(7, 'hears') - .1; lull(A(7), h, .28); add(fx, h, pop(1.2), .3); kn = W(7, 'knows') - .1; groove(h, kn, .5, .7, .8); groove(kn, A(8) - .1, 1, 1, 1, .8); add(fx, kn, thud(), .7); [add(fx, kn + k * .07, ding(900 * 1.12 ** k), .06) for k in range(8)]
a = W(8, 'number') - .1; add(fx, a, slide(200, 800, .4), .25); add(fx, a + .3, thud(), .9); groove(A(8), A(9) - .1, 1.1, 1, 1, 1.2); add(fx, a, cheer(E_(8) - a, .2)); w0 = W(8, 'and') - .05; per = max(.12, (E_(8) - .7 - w0) / 11); [add(fx, w0 + k * per, pop(.8 + .07 * k), .28) for k in range(11)]
b = W(9, 'And') - .06; groove(A(9), b, .7, 1, 1, 1); [add(fx, A(9) + .1 + k * .08, ding(1000 * 1.14 ** k), .07) for k in range(6)]; add(fx, b - .05, slide(500, 130, .4), .25); lull(b + .2, A(10) - .1, .26)
g = W(10, 'So') - .15; lull(A(10), g, .3); add(fx, g + .3, pop(.6), .4); snore(g + 1, A(11) - .2, .28); add(bed, g + .5, rhodes(57, 2.2), .3)
r = W(11, 'And') - .05; [add(fx, A(11) + .1 + k * .07, noise(.05, 150, 900, .002, .03), .2 + .02 * k) for k in range(int((r - A(11) - .1) / .07))]; add(fx, W(11, 'opens'), noise(.35, 2500, 9000, .05, .12), .3); add(fx, r, thud(), 1.1); add(fx, r, cheer(A(12) - r, .32)); groove(r, A(12), 1.1, 1.1, 1.1, 1.2)
j = W(12, 'Just') - .06; add(fx, A(12), crowd(max(.8, j - A(12)), 300, 600, .22)); add(bed, A(12) + .1, piano(57, 1.6), .5); groove(j, A(13) - .1, 1.1, 1.1, 1.1, 1.2); add(fx, j, cheer(A(13) - j, .16)); [add(fx, j + k * .286, thud(), .3) for k in range(int((E_(12) - .4 - j) / .286))]
phone(A(13), A(14) - .05); snore(A(13) + .3, W(13, 'annoyed') - .5, .22); add(fx, W(13, 'annoyed') - .45, slide(420, 210, .35), .25)
add(fx, A(14) + .32, thud(), 1.1); add(bed, A(14) + .32, sum(piano(x, 2.2) for x in (45, 57, 60, 64, 69)), .4); add(fx, W(14, 'Oscar') + .2, ding(1760), .16); add(fx, W(14, 'Oscar') + .32, ding(2217), .14)
a = W(15, 'And') - .05; add(fx, A(15) - .1, whoosh(), .4); groove(A(15), a, 1.1, 1.1, 1.1, 1.4); add(fx, A(15), cheer(a - A(15), .24)); lull(a, A(16) - .1, .36); add(fx, a, cheer(E_(15) - a, .1))
a = W(16, 'And') - .06; groove(A(16), a, 1.1, 1.1, 1.1, 1.2); add(fx, a - .05, slide(700, 150, .35), .3); snore(a + .3, at - .3, .3); lull(a + .2, at - .4, .22); add(fx, at - .3, slide(180, 700, .3), .2)
finish(.135)
