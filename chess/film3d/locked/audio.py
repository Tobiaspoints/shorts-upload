"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   original music for "Locked in a room until you beat Magnus Carlsen" """
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']
CH = [(40, 64, 67, 71), (36, 60, 64, 67), (43, 62, 67, 71), (38, 62, 66, 69)]  # Em C G D
Q = 60 / 108 / 4; K_, S_, H_ = kick(), snare(), hat()
def groove(a, b, drums=1., keys=1., bass=1., up=0):
    t = a; j = 0
    while t < b - .03:
        c = CH[(j // 16) % 4]; st = j % 16
        if keys and st in (0, 3, 6, 10, 12): [add(bed, t, pluck(m2f(m + up)), .24 * keys) for m in c[1:]]
        if bass and st in (0, 3, 8, 11): add(bed, t, rhodes(c[0], Q * 3), .6 * bass)
        if drums:
            if st in (0, 6, 8): add(bed, t, K_, .8 * drums)
            if st in (4, 12): add(bed, t, S_, .5 * drums)
            if st % 2 == 0: add(bed, t, H_, .25 * drums)
        t += Q; j += 1
def tick(a, b, g=.3):
    t = a; j = 0
    while t < b - .05: add(fx, t, noise(.05, 2200 if j % 2 else 3000, 7000, .001, .008), g); t += .5; j += 1
def tap(t, g=1.): add(fx, t, noise(.12, 700, 3800, .001, .018), .9 * g); add(fx, t, tone(240, .14, .001, .035, (1, .4)), .5 * g)
def sad(t): [add(fx, t + k * .14, tone(f, .3, .01, .12, (1, .5, .3)), .13) for k, f in enumerate((330, 294, 247))]
def clunk(t): add(fx, t, thud(), 1.5); add(fx, t + .03, tone(130, .9, .002, .3, (1, .6, .5, .4)), .3); add(fx, t + .22, noise(.2, 1500, 6000, .001, .03), .9)
# keep these times in step with film.py
clunk(.22); add(fx, 0, whoosh(), .4); groove(.75, A(2) - .1, .8, .9, 1); add(fx, W(0, 'Magnus') - .1, thud(), .9); add(fx, W(0, 'and'), whoosh(), .25)
add(fx, W(1, 'best') - .05, ding(1320), .14); add(fx, A(1) - .1, whoosh(), .3); add(fx, W(1, 'horse') - .05, pop(1.2), .6)
tap(W(2, 'one'), 1.7); sad(W(2, 'lose')); groove(W(2, 'But'), A(4) - .15, .7, .8, 1); tap(W(2, 'Gates') + .1); tap(W(2, 'nine') + .3)
tap(W(3, 'h2') + .05, 1.6); add(fx, W(3, 'Checkmate'), thud(), 1.); add(fx, W(3, 'Checkmate'), ding(990), .16)
groove(A(4), A(6) - .05, .9, 1, 1); add(fx, W(4, 'eight') - .1, slide(300, 500, .3), .2); add(fx, W(4, 'two') - .3, slide(300, 1500, .9), .22); add(fx, W(4, 'two') + .6, thud(), .7)
add(fx, A(5) - .1, whoosh(), .3); add(fx, W(5, 'one') - .05, ding(1560), .16); add(fx, W(5, 'hundred') - .05, thud(), .8)
pad(A(6), A(7), (40, 52, 59, 64), .1); tick(A(6), A(7), .35); [add(fx, A(6) + .35 + k * .36, noise(.14, 1500, 6500, .01, .05), .45) for k in range(9)]; add(fx, W(6, 'three') - .05, thud(), .8)
groove(A(7), A(9) - .1, 1, 1, 1); [(tap(W(7, 'lose', k) - .02, 1.3), add(fx, W(7, 'lose', k), slide(420 - 40 * k, 180, .4), .2)) for k in range(3)]
add(fx, W(8, 'year') - .1, whoosh(), .3); add(fx, W(8, 'dangerous') - .05, thud(), .9)
pad(A(9), W(10, 'And', 0), (40, 52, 55, 59), .11); tick(A(9), W(10, 'He', 2), .28); add(fx, W(9, 'Magnus') - .1, thud(), .9); add(fx, W(9, 'locked'), ding(740), .12)
tap(W(10, 'plays') + .55, 1.5); add(fx, W(10, 'resigns') + .05, noise(.3, 500, 3000, .001, .06), 1.); tap(W(10, 'resigns') + .25, 1.2)
groove(A(11), A(12) - .1, .8, .9, 1); add(fx, W(11, 'In') - .05, ding(1320), .14); tap(W(11, 'one') + .05); add(fx, E_(11) - .5, noise(.2, 300, 3000, .001, .05), 1.)
clunk(A(12)); add(fx, A(12) + .1, slide(200, 700, .8), .16); groove(W(12, 'You'), at - .1, 1, 1, 1, 12); add(fx, W(12, 'You'), cheer(2.6, .22)); [add(fx, W(12, 'You') + k * .09, rhodes(m, 1.4), .22) for k, m in enumerate((64, 67, 71, 76))]
add(fx, A(13) - .1, whoosh(), .25); add(fx, E_(13) - .8, ding(1320), .15)
finish(.17)
