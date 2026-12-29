"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   original music for Carlsen v Karjakin 2016"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from snd import *
E_ = lambda i: TL[i]['at'] + TL[i]['d']
CH = [(38, 62, 65, 69), (34, 58, 62, 65), (41, 60, 65, 69), (36, 60, 64, 67)]  # Dm Bb F C
Q = 60 / 104 / 4; K_, S_, H_ = kick(), snare(), hat()
def groove(a, b, drums=1., keys=1., bass=1., up=0):
    t = a; j = 0
    while t < b - .03:
        c = CH[(j // 16) % 4]; st = j % 16
        if keys and st in (0, 3, 6, 8, 11, 14): [add(bed, t, pluck(m2f(m + up)), .24 * keys) for m in c[1:]]
        if bass and st in (0, 6, 8, 14): add(bed, t, rhodes(c[0] + 12, Q * 3), .55 * bass)
        if drums:
            if st in (0, 7, 8): add(bed, t, K_, .8 * drums)
            if st in (4, 12): add(bed, t, S_, .55 * drums)
            if st % 2 == 0: add(bed, t, H_, .25 * drums)
        t += Q; j += 1
def tick(a, b, g=.3):
    t = a; j = 0
    while t < b - .05: add(fx, t, noise(.05, 2200 if j % 2 else 3000, 7000, .001, .008), g); t += .5; j += 1
def tap(t, g=1.): add(fx, t, noise(.12, 700, 3800, .001, .018), .9 * g); add(fx, t, tone(240, .14, .001, .035, (1, .4)), .5 * g)
def win(t): [add(fx, t + k * .09, rhodes(m, 1.4), .22) for k, m in enumerate((62, 66, 69, 74))]
# keep these times in step with film.py
groove(0, A(1) - .1); tap(.62, 1.6); add(fx, .62, thud(), 1.); add(fx, .3, whoosh(), .3); add(fx, W(0, 'On') - .1, pop(1.1), .5); add(fx, W(0, 'birthday') - .05, cheer(.9, .22)); add(fx, W(0, 'birthday'), slide(500, 1300, .25), .2)
add(fx, A(1) - .3, whoosh(), .35); groove(A(1), A(4) - .1, .75, .9, 1); add(fx, W(1, 'Magnus') - .15, whoosh(), .25); add(fx, W(1, 'Sergey') - .15, whoosh(), .25)
add(fx, W(2, 'Six') - .05, thud(), .7); add(fx, W(3, 'Four') - .1, ding(), .15); add(fx, W(3, 'one'), ding(1560), .16); add(fx, A(3), crowd(1.2, 180, 420, .06))
pad(A(4), A(8), (38, 50, 57, 62), .09); tick(A(4), A(6)); [add(bed, A(4) + k * .9, kick(), .5) for k in range(int((A(8) - A(4)) / .9))]
add(fx, W(5, 'checkmate') - .1, thud(), .7); add(fx, W(5, 'g2') - .1, tone(220, .9, .01, .4, (1, .5, .3)), .2)
tap(W(6, 'Rook') + .55); tap(W(6, 'The', 0) + .85); add(fx, W(6, 'check') - .05, ding(990), .13)
q = E_(7) - 3.0
[add(fx, q + k * .95, ding(880 if k < 3 else 1320), .2) for k in range(3)]; tick(q, E_(7), .4); add(fx, E_(7) - .35, slide(200, 900, .35), .2)
h = W(8, 'h6'); tap(h, 1.8); add(fx, h, thud(), 1.3); add(fx, h + .05, cheer(1.6, .22)); groove(h, A(11) - .05, .9, 1, 1)
tap(W(9, 'takes')); tap(W(9, 'h8')); add(fx, W(9, 'Checkmate'), thud(), .9); add(fx, W(9, 'Checkmate'), ding(990), .14); add(fx, E_(9) - .55, slide(900, 250, .4), .2)
tap(W(10, 'takes')); tap(W(10, 'f7')); add(fx, W(10, 'Checkmate'), thud(), .9); add(fx, W(10, 'Checkmate'), ding(990), .14)
pad(A(11), A(12), (34, 58, 62, 65), .1); add(fx, W(11, 'Karjakin') + .2, slide(420, 190, .7), .16)
groove(A(12), at - .1, 1, 1, 1); add(fx, A(12), cheer(A(13) - A(12), .2)); win(A(12) + .05); add(fx, W(12, 'on'), pop(1.2), .5); [add(fx, W(12, 'twenty') + k * .11, pop(.9 + .1 * k), .25) for k in range(6)]
add(fx, A(13) - .1, whoosh(), .25); add(fx, E_(13) - .8, ding(1320), .15)
finish(.17)
