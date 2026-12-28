"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   original music for the Finn Askew story"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']
CH = [(47, 62, 66, 69, 73), (43, 59, 62, 66, 69), (40, 59, 62, 67, 71), (45, 61, 64, 69, 71)]  # Bm9 Gmaj7 Em7 A6/9, written for this video
BAR = 60 / 114 * 4; Q = BAR / 16; K_, S_, H_, H2 = kick(), snare(), hat(), hat(1)
def clap(): return sum(np.roll(noise(.25, 900, 6500, .001, .05), int(k * SR)) for k in (0, .011, .022)) * .4
CL = clap()
def saw(m, d, g=1., br=6):
    n = int(d * SR); t = np.arange(n) / SR; f = m2f(m); x = sum(np.sin(2 * np.pi * f * k * t * (1 + det)) / k * np.exp(-k / br) for k in range(1, 13) for det in (-.003, .003)); return x * g * .5 * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .05) * np.exp(-t * 1.2)
def groove(a, b, drums=1., stabs=1., bass=1., lead=0., keys='saw'):
    t = a; j = 0
    while t < b - .03:
        c = CH[(j // 16) % 4]; st = j % 16
        if st in (0, 3, 6, 10, 13) and stabs: [add(bed, t, saw(m, Q * 1.7, .13 * stabs) if keys == 'saw' else rhodes(m, Q * 3, .16 * stabs)) for m in c[1:]]
        if bass and st in (0, 3, 6, 8, 11, 14): add(bed, t, saw(c[0] - 12 + (12 if st in (6, 14) else 0), Q * 1.5, .5 * bass, 3))
        if drums:
            if st % 4 == 0: add(bed, t, K_, .95 * drums)
            if st in (4, 12): add(bed, t, CL, .8 * drums)
            if st % 4 == 2: add(bed, t, H2, .34 * drums)
            elif st % 2 == 0: add(bed, t, H_, .22 * drums)
        if lead and st in (0, 3, 6, 9, 12, 14): add(bed, t, rhodes(c[1 + (st // 3) % 4] + 12, .4), .2 * lead)
        t += Q; j += 1
def arp(a, b, g=.3, step=2, up=0):
    t = a; j = 0
    while t < b - .1: c = CH[(j // (16 // step)) % 4]; add(bed, t, pluck(m2f(c[1 + (j * 3) % 4] + up)), g); t += Q * step; j += 1
def soft(a, b, g=.2):
    t = a; j = 0
    while t < b - .2: c = CH[j % 4]; [add(bed, t + k * .03, rhodes(m, BAR * .98), g) for k, m in enumerate(c)]; t += BAR; j += 1
def birds(a, b, g=.05):
    t = a
    while t < b: f = rg.uniform(2600, 3800); [add(fx, t + k * .09, slide(f, f * rg.uniform(1.1, 1.3), .07), g) for k in range(rg.integers(2, 5))]; t += rg.uniform(.5, 1.1)
def ring(a, b):
    t = a
    while t < b: [add(fx, t + k * .075, tone(f, .3, .003, .12, (1, .3)), .14) for k, f in enumerate((1175, 1480, 1175, 1760, 1480))]; add(fx, t, noise(.35, 90, 260, .02, .3), .25); t += .85
h = W(0, 'And') - .06; groove(0, h, 1, 1, 1, .6); add(fx, 0, cheer(h + .2, .16)); add(fx, h - .05, slide(700, 160, .35), .3); birds(h + .2, A(1) - .2); add(bed, h + .3, rhodes(66, 2.2), .3); add(fx, h + .7, noise(1.0, 120, 420, .5, .5), .2)
add(fx, A(1) - .35, whoosh(), .4); add(fx, A(1), thud(), .7); groove(A(1), A(2) - .1, 1, 1, 1, .6)
arp(A(2), A(3) - .1, .55); birds(A(2), W(2, 'At'), .04); add(fx, W(2, 'At') - .2, whoosh(), .2)
groove(A(3), A(4), .45, .7, .5, 0, 'rh'); add(fx, W(3, 'twenty') - .1, ding(1560), .16); a = W(4, 'He', 1); arp(A(4), a, .5); add(fx, A(4) + .1, pop(1.2), .3); add(fx, a + .75, thud(), .7); add(fx, a + .3, slide(900, 300, .4), .12)
add(fx, A(5) - .3, whoosh(), .3); groove(A(5), W(6, 'But') - .1, .9, .9, .9, 1.); add(fx, A(5), cheer(W(6, 'But') - A(5), .16)); add(fx, W(5, 'In') - .1, thud(), .8); [add(fx, A(6) + .2 + k * .2, pop(.9 + .1 * k), .22) for k in range(6)]
b = W(6, 'But') - .06; add(fx, b - .05, slide(600, 140, .4), .3); [add(bed, b + .5 + k * .62, pluck(m2f(m)), .5) for k, m in enumerate((66, 64, 62, 59, 62))]
soft(A(7), A(8) - .2, .19); add(fx, W(7, 'label'), thud(), .5); birds(A(8), W(8, 'nine') - .4, .045); add(bed, A(8) + .1, rhodes(62, 2.4), .3)
n = W(8, 'nine') - .35; [add(fx, n + k * .055, ding(2100 if k % 2 else 1800)[:int(.09 * SR)], .13) for k in range(16)]
arp(A(9), A(10), .4, 2, 0); g = W(9, 'The') - .1; [add(fx, A(9) + .35 + k * .09, ding(1200 * 1.19 ** k), .06) for k in range(5)]
def four(b): [([add(bed, b + k * .42, saw(m, .9, .34) + rhodes(m, .9, .3)) for m in c]) for k, c in enumerate(CH)]
four(W(10, 'presses')); groove(A(11), A(12) - .1, .8, 1, 1, 0); add(fx, A(11) - .25, whoosh(), .3)
groove(A(12), A(13) - .15, 1.1, 1.1, 1.1, .8); add(fx, A(12), cheer(A(13) - A(12), .1)); add(fx, W(12, 'and') - .1, whoosh(), .25)
p = W(13, 'phone') - .25; groove(A(13), p, .6, .7, .8, .5, 'rh'); add(fx, A(13) + .3, ding(2200), .14); add(fx, A(13) + .5, ding(2200), .12); ring(p + .05, A(14) + .1); pad(p, W(14, 'And'), (47, 59, 62), .05); j = W(14, 'Justin') - .12
add(fx, W(14, 'And') - .3, whoosh(), .3); add(fx, j, kick(), 1.); add(fx, j, cheer(1.4, .14)); groove(j, A(15) - .1, 1, 1, 1, .8)
groove(A(15), A(16) - .05, .8, .9, .9, .2); add(fx, A(15), cheer(E_(15) - A(15), .12)); a = W(16, 'and') - .1; [add(fx, A(16) + k * .12, H_, .5) for k in range(int((a - A(16)) / .12))]; add(fx, a, thud(), 1.); add(fx, a, crowd(1.3, 420, 800, .22)); add(fx, a + .1, cheer(E_(16) - a, .3))
groove(a, A(18) - .1, 1.1, 1.1, 1.1, 1.); add(fx, A(17), cheer(E_(17) - A(17), .13)); [add(fx, W(17, 'and') + k * .13, pop(.8 + .07 * k), .2) for k in range(12)]
c = W(18, 'Finn') - .1; [add(fx, A(18) + k * .07, H_, .4 + .05 * k) for k in range(int((c - A(18)) / .07))]; add(fx, c, thud(), 1.2); add(fx, c, cheer(E_(18) - c, .24)); groove(c, A(20) - .1, 1.1, 1.1, 1.1, 1.); [add(fx, c + .1 + k * .1, ding(1050 * 1.12 ** k), .08) for k in range(5)]; add(fx, A(19), cheer(E_(19) - A(19), .2))
four(W(20, 'four') - .1); n = W(20, 'nine') - .3; [add(fx, n + k * .055, ding(2100 if k % 2 else 1800)[:int(.09 * SR)], .11) for k in range(13)]; b = W(20, 'before'); birds(b, at - .3); add(bed, b, rhodes(66, 2.4), .3); add(fx, at - .32, slide(180, 700, .32), .2)
finish(.17)
