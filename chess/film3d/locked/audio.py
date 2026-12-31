"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   original music for "Locked in a room until you beat Magnus Carlsen" """
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
pi_ = 3.14159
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
clunk(.22); add(fx, 0, whoosh(), .4); groove(.75, A(1) - .1, .8, .9, 1); add(fx, W(0, 'Magnus') - .1, thud(), .9); add(fx, W(0, 'until'), whoosh(), .25)
def card(i): add(fx, A(i) - .12, whoosh(), .3); add(fx, A(i) + .05, ding(1174), .12)
[card(i) for i in (1, 3, 4, 5, 8, 10)]
X = W(1, 'takes') + .1; t0 = W(1, 'Queen') - 1.; dt = (X - .45 - t0) / 7; groove(A(1), A(5) - .1, .7, .9, 1); add(fx, A(1) + .15, pop(1.2), .4); [tap(t0 + (k + 1) * dt, .8) for k in range(7)]; tap(X, 1.6); add(fx, W(1, 'Checkmate'), thud(), 1.); add(fx, W(1, 'Checkmate'), ding(990), .15); sad(W(1, 'in'))
t = A(2) + .55
while t < W(2, 'Ninety', 1): tap(t, .8); t += .55
sad(W(2, 'losses')); add(fx, W(3, "You're"), cheer(.9, .12)); tap(W(3, 'So', 1) + .4, 1.4); add(fx, W(3, 'checkmates') + .2, slide(420, 180, .4), .2)
t1 = W(4, 'the') - .3; d1 = min(.42, (W(4, 'You', 2) - .1 - t1 - .35) / 5); [tap(t1 + (k + 1) * d1) for k in range(5)]; sad(W(4, 'lose'))
groove(A(5), W(6, 'And') - .05, .5, 1, 1); add(fx, W(5, 'gives') - .1, slide(300, 900, .3), .2); add(fx, W(5, 'gives') + .15, shing(), .12); tap(W(5, 'free') - .1, 1.5); tap(W(5, 'take') + .05)
tap(W(6, 'knight') + .25, 1.7); add(fx, W(6, 'checkmates'), thud(), 1.2); add(fx, W(6, 'checkmates'), ding(990), .15); pad(A(6), A(8), (40, 52, 55, 59), .11); [add(fx, W(6, 'own') + .12 * k, pop(.8 + .15 * k), .4) for k in range(3)]; add(fx, E_(6) - .7, slide(420, 160, .5), .2)
[tap(A(7) + (k + .5) * pi_ / 2.1, .7) for k in range(int((A(8) - A(7)) * 2.1 / pi_))]; tick(A(7), A(8), .2)
groove(A(8), W(9, 'But') - .05, .9, 1, 1); add(fx, W(8, 'draw') - .15, cheer(2.4, .2)); add(fx, W(8, 'draw'), ding(1560), .16); add(fx, W(9, 'But'), slide(420, 150, .6), .22); clunk(W(9, "doesn't") - .05)
groove(A(10), A(11) - .1, .7, .8, 1, -5); add(fx, W(10, 'You', 1), slide(300, 1100, .9), .16)
pad(A(11), A(13), (40, 52, 59, 64), .11); [add(bed, A(11) + k * .8, kick(), .55) for k in range(int((A(13) - A(11)) / .8))]; add(fx, W(11, "You've") + .1, ding(1320), .22)
q = E_(12) - 2.9; [add(fx, q + k * .95, ding(880 if k < 3 else 1320), .2) for k in range(3)]; tick(q, E_(12), .4); add(fx, E_(12) - .35, slide(200, 900, .35), .2)
tap(W(13, 'queen'), 1.8); add(fx, W(13, 'queen'), thud(), 1.2); tap(W(13, 'take') + .05, 1.4); groove(A(13), A(14) - .05, .8, .8, 1)
tap(W(14, 'f7') + .1, 1.8); add(fx, W(14, 'Checkmate'), thud(), 1.4); add(fx, W(14, 'Checkmate'), cheer(2., .24)); add(fx, W(14, 'Checkmate'), ding(1320), .16)
pad(A(15), A(16), (43, 55, 59, 62), .12); [add(fx, W(15, 'smiles') + k * .12, rhodes(m, 1.2), .16) for k, m in enumerate((67, 71, 74))]
clunk(A(16)); add(fx, A(16) + .1, slide(200, 700, .8), .16); groove(W(16, 'So'), at - .1, 1, 1, 1, 12); add(fx, W(16, 'So'), cheer(2.4, .22)); [add(fx, W(16, 'So') + k * .09, rhodes(m, 1.4), .22) for k, m in enumerate((64, 67, 71, 76))]
add(fx, E_(16) - .8, ding(1320), .15)
finish(.17)
