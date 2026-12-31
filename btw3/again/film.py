"""Song story: See You Again (Tyler, the Creator). Two cars at a red light. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from music import *
TJ = json.load(open(sys.argv[1])); TL = TJ['lines']; FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 9); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s.view_settings.exposure = 1.25
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
YEL, BLU, GOLD = '#ffe02a', '#3d62e0', '#e8b84a'
rnd = random.Random(5)

# ---------------------------------------------------------------- people
def boy():
    c = Char(skin='#b97a52', top='#7a55e0', legs='#2b2f4a', eye='#3a2416', nose=1.05); h = '#20130f'; c.hair = h
    cap_hair(c.head, h).scale = (.49, .465, .54); R = random.Random(4); ball((.41, .28, .37), (0, .2, -.13), mat(h, .7), c.head)
    tufts(c.head, h, [(.44 * math.sin(a) * math.cos(e), .02 - .43 * math.cos(a) * math.cos(e), .05 + .52 * math.sin(e), .85 + .3 * R.random()) for e in (.62, .95, 1.3) for a in [2 * pi * i / 9 + e for i in range(9)] if .02 - .43 * math.cos(a) * math.cos(e) > -.36])
    lathe([(.24, -.07), (.3, -.02), (.27, .07), (.2, .06)], (0, .02, c.nz - .1), mat('#6a47cc', .9, noise=.08), c.body); [tube([(x, -.27, c.nz - .1), (x * 1.1, -.31, c.nz - .32)], .013, '#ffffff', c.body) for x in (-.07, .07)]
    for b in c.brows: b.data.materials[0] = mat(h, .7)
    return c
def girl():
    c = Char(skin='#9a5f3e', top='#ff6f91', legs='#2b2f4a', eye='#4a2a14', nose=.85, fat=.92, jaw=.93); h = '#1d1110'; c.hair = h; m = mat(h, .5)
    cap_hair(c.head, h).scale = (.5, .475, .545); ball((.47, .27, .62), (0, .25, -.18), m, c.head)
    for x in (-1, 1):
        ball((.13, .22, .5), (x * .46, .1, -.22), m, c.head, (0, x * .06, 0)); ball((.27, .1, .11), (x * .19, -.25, .4), m, c.head, (.55, x * .5, 0))
        tube([(x * .53 + .0, -.12 + .085 * math.cos(a), -.27 + .085 * math.sin(a)) for a in [2 * pi * i / 20 for i in range(21)]], .013, mat(GOLD, .25, .3, metal=.8), c.head)
    for b in c.brows: b.data.materials[0] = mat(h, .7)
    return c
def flower(k=1., par=None, loc=(0, 0, 0)):
    e = empty(loc, par); e.scale = (k, k, k); cyl(.1, .15, (0, 0, .075), mat('#e8643a', .6), e, r2=.13); st = empty((0, 0, .14), e); tube(bez((0, 0, 0), (.03, 0, .15), (0, -.02, .3), 8), .02, '#3f9a4a', st); ball((.09, .02, .04), (.08, 0, .1), '#3f9a4a', st, (0, -.4, 0)); hd = empty((0, -.03, .36), st)
    for i in range(14): a = 2 * pi * i / 14; ball((.035, .014, .09), (.15 * math.sin(a), .0, .15 * math.cos(a)), mat('#ffd21e', .5, .35), hd, (0, a, 0))
    cyl(.105, .05, (0, -.01, 0), mat('#4a2414', .8), hd, (pi / 2, 0, 0)); return e, st

# ---------------------------------------------------------------- cars: they drive toward -Y, the driver on the left of the picture (UK)
def car(col):
    e = empty(); C = mat(col, .22); D = mat('#15131f', .5)
    box((1.96, 3.7, .56), (0, 0, .62), C, e, bev=.2, seg=5); box((1.78, 1.25, .26), (0, -1.12, .92), C, e, bev=.12, seg=4); box((1.78, .8, .26), (0, 1.35, .92), C, e, bev=.12, seg=4)
    box((1.6, 1.25, .13), (0, .3, 2.2), C, e, bev=.06, seg=4); box((1.72, 1.6, .06), (0, .22, .91), D, e, bev=.01)
    for x in (-1, 1):
        tube([(x * .85, -.62, .95), (x * .79, -.4, 1.75), (x * .74, -.26, 2.17)], .05, C, e); tube([(x * .85, 1.12, .95), (x * .79, .98, 1.75), (x * .74, .86, 2.17)], .065, C, e); tube([(x * .74, -.26, 2.17), (x * .74, .86, 2.17)], .05, C, e)
        for y in (-1.15, 1.15): cyl(.38, .26, (x * .9, y, .38), mat('#14121a', .7), e, (0, pi / 2, 0), .05); cyl(.2, .28, (x * .9, y, .38), mat('#c8ccd8', .3, metal=.7), e, (0, pi / 2, 0), .03)
        cyl(.185, .1, (x * .68, -1.84, .74), mat('#d8dce8', .25, metal=.6), e, (pi / 2, 0, 0)); ball((.15, .06, .15), (x * .68, -1.88, .74), mat('#fff0c4', .3, 5), e); box((.34, .06, .14), (x * .66, 1.84, .76), mat('#ff2a3a', .3, 5), e, bev=.03)
        ball((.13, .07, .1), (x * 1.06, -.55, 1.08), C, e); box((.03, .22, .045), (x * .985, .35, .76), mat('#d8dce8', .3, metal=.7), e, bev=.01); box((.62, .16, .62), (x * .38, .62, 1.12), mat('#3a3350', .8), e, bev=.06); ball((.17, .08, .12), (x * .38, .62, 1.5), mat('#3a3350', .8), e)
    box((.85, .05, .2), (0, -1.85, .68), D, e, bev=.04); box((.5, .04, .13), (0, -1.88, .47), '#fff6e0', e, bev=.01); box((.5, .04, .13), (0, 1.86, .6), '#ffe28a', e, bev=.01); box((1.7, .1, .12), (0, -1.86, .42), mat('#c8ccd8', .3, metal=.6), e, bev=.04)
    box((1.62, .3, .16), (0, -.55, 1.0), mat('#2a2440', .7), e, bev=.05); q = empty((-.38, -.42, 1.12), e); q.rotation_euler = (-.45, 0, 0); tube([(.2 * math.cos(a), 0, .2 * math.sin(a)) for a in [2 * pi * i / 24 for i in range(25)]], .024, '#15131f', q); return e
use('YOU'); CY_ = car(BLU); YU = boy(); YU.root.parent = CY_; YU.root.scale = [.82] * 3; IL = area((0, 0, 0), (0, 0, -1), 0, .5, '#c8b0ff'); IL.parent = CY_; IL.location = (-.1, -.95, 1.5); IL.rotation_euler = (1.45, 0, 0)
use('HER'); CH = car(YEL); HR = girl(); HR.root.parent = CH; HR.root.scale = [.82] * 3; FLW, FST = flower(1.0, CH, (.36, -.55, 1.07)); PANE = box((.02, 1.45, 1.1), (-.8, .28, 1.5), mat('#9fc0ff', glass=.2), CH, bev=0); IH = area((0, 0, 0), (0, 0, -1), 0, .5, '#ffd0a0'); IH.parent = CH; IH.location = (-.1, -.95, 1.5); IH.rotation_euler = (1.45, 0, 0)
use('MINI'); MC = car(YEL); IM = area((0, 0, 0), (0, 0, -1), 22, .5, '#ffd0a0'); IM.parent = MC; IM.location = (-.1, -.95, 1.5); IM.rotation_euler = (1.45, 0, 0); MH = girl(); MH.root.parent = MC; MH.root.scale = [.82] * 3; MH.pose(loc=(-.38, .15, .15), rz=0, L=(-.2, -.6, 1.05), R=(.2, -.6, 1.05), mouth=dict(open=.4, smile=.6))
def drv(c, **k):
    if c is HR:
        for q in ('brow', 'brow2'):
            if k.get(q): k[q] = (k[q][0] * .3 - .45, k[q][1] * .6)
    k.setdefault('L', (-.22, -.66, 1.16)); k.setdefault('R', (.22, -.66, 1.16)); c.pose(**{**dict(loc=(-.38, .15, .15), rz=0), **k})
def sing(t, sp=9., k=1., ph=0.): m = .5 + .5 * math.sin(t * sp + ph); return dict(head=(.1 * math.sin(t * 2.3 + ph), -.14 - .06 * math.sin(t * 4.6), .14 * math.sin(t * 2.3 + ph)), lid=.72 if math.sin(t * 1.3 + ph) > -.4 else .15, brow=(1.0, -.7), mouth=dict(open=(.35 + .75 * m) * k, wide=.12 + .03 * m, smile=.35))
def put(e, x, y=0., rz=0., z=0.): e.location = (x, y, z); e.rotation_euler = (0, 0, rz)

# ---------------------------------------------------------------- the junction, seen from the front
def lit(x, y, w, h, d=2., col='#2a2358', n=.55, seed=1, fy=-1, par=None):
    R = random.Random(seed); box((w, d, h), (x, y, h / 2), mat(col, .9), par, bev=.03)
    for a in range(int(w / .42)):
        for b in range(int(h / .62)):
            if R.random() < n: box((.2, .03, .3), (x - w / 2 + .3 + a * .42, y + fy * (d / 2 + .01), .5 + b * .62), mat(R.choice(('#ffcf7a', '#ffb066', '#ff9ad0', '#9fb8ff', '#ffe2a8')), .5, 2.4), par, bev=0)
def lamp(par, x, side):
    cyl(.045, 3.9, (x, 0, 1.95), '#1a1730', par, bev=0); tube(bez((x, 0, 3.85), (x, 0, 4.25), (x - side * .8, 0, 4.2), 8), .04, '#1a1730', par); ball((.24, .13, .07), (x - side * .85, 0, 4.15), mat('#ffc46a', .4, 9), par)
def street():
    box((90, 90, .1), (0, 0, -.05), mat('#1f1b38', .28), bev=0)
    for x in (-1, 1): box((3, 80, .14), (x * 4.1, 0, .05), mat('#3a3360', .7), bev=.03)
use('ROAD'); street()
for i in range(13): lit(-13 + i * 2.2, 22 + (i % 3) * 2, 1.9, 5 + 5.5 * rnd.random(), col=('#2f2566', '#3a2a70', '#261f55')[i % 3], seed=i)
for k, (y, w) in enumerate(((3.5, 2.4), (9.5, 2.6), (13, 3))): lit(-5.6, y, w, 3.6 + k * .9, col='#3a2a70', seed=30 + k); lit(5.9, y + 3, w, 3.2 + k, col='#33286a', seed=40 + k)
SH = empty((4.9, 5.2, 0)); box((2.6, 1.6, 2.9), (0, .8, 1.45), mat('#4a2f78', .8), SH, bev=.05); box((2.0, .05, 1.2), (0, -.02, 1.05), mat('#ffd9a0', .5, 1.7), SH, bev=.02); box((2.4, .6, .1), (0, -.3, 1.85), mat('#ff5f8a', .6), SH, bev=.03); text('LATE SHOP', (0, -.06, 2.35), mat('#ff8ad0', .5, 5), .42, SH, font=FONT, ext=.02)
MO = ball((1.5, .1, 1.5), (-3.6, 33, 15.5), mat('#fff0cc', .6, 1.7)); STARS = [ball(.05 + .05 * rnd.random(), (rnd.uniform(-14, 14), 34, rnd.uniform(11, 30)), mat('#ffffff', .5, 5)) for _ in range(70)]
BOK = [ball(.1 + .06 * rnd.random(), (rnd.uniform(-5, 5), rnd.uniform(14, 19), rnd.uniform(.5, 3.2)), mat(rnd.choice(('#ff5a6a', '#ffc46a', '#ff8ad0', '#7ab0ff', '#fff0c4')), .5, 7)) for _ in range(34)]
LP = [empty() for _ in range(5)]; [(lamp(e, -2.95, -1), lamp(e, 2.95, 1)) for e in LP]; DSH = [box((.1, 1.1, .02), (0, 0, .011), '#fff0d8', bev=0) for _ in range(9)]; STL = box((4.6, .3, .02), (0, -2.6, .012), '#fff0d8', bev=0)
KEY = area((-3.4, -5.5, 5), (0, 0, 1.3), 150, 2.5, '#a99aff'); RIM = area((2.6, 4.5, 4.6), (0, 0, 1.4), 260, 2, '#ff8ac0'); RIM2 = area((-3, 4, 4.4), (0, 0, 1.4), 170, 1.6, '#ffc07a'); SIG = area((0, -5.6, 3.4), (0, 0, 1.3), 0, 1.6, '#ff2a3a')
RN = [cyl(.007, .34, (0, 0, 0), mat('#c8d4ff', .3, .9), bev=0) for _ in range(110)]; NT = [note(c) for c in ('#ff8ad0', '#ffd21e', '#9fb8ff', '#ff8ad0', '#ffd21e', '#ffffff', '#9fb8ff', '#ff8ad0')]
[ball(.13 + .12 * rnd.random(), (x * rnd.uniform(8, 10), rnd.uniform(-5, 5), rnd.uniform(.4, 4.2)), mat(rnd.choice(('#ff5a6a', '#ffc46a', '#ff8ad0', '#7ab0ff', '#fff0c4')), .5, 6)) for x in (-1, 1) for _ in range(26)]
FILL = area((0, -1.7, 2.3), (0, 0, 1.4), 0, .9, '#ffd8c8')
GLOW = area((1.12, 4, 1.4), (0, -1, 1.2), 0, 1.0, '#ffe2a0')

# ---------------------------------------------------------------- the junction, seen from behind: traffic light ahead
use('BACK'); street()
for i in range(15): lit(-15 + i * 2.2, -26 - (i % 3) * 2, 1.9, 4.5 + 5 * rnd.random(), col=('#2f2566', '#3a2a70', '#261f55')[i % 3], seed=60 + i, fy=1)
for k, y in enumerate((2, -3)): lit(-5.4, y, 2.4, 4 + k, d=3.5, col='#3a2a70', seed=70 + k, fy=1); lit(5.4, y, 2.4, 3.6 + k, d=3.5, col='#33286a', seed=80 + k, fy=1)
box((80, 5, .012), (0, -8.6, .006), mat('#272245', .3), bev=0); box((4.6, .3, .02), (0, -2.6, .012), '#fff0d8', bev=0); [box((.1, 1.1, .02), (0, y, .011), '#fff0d8', bev=0) for y in (0, 2.4, 4.8, 7.2)]
for y in (4.2, -4.6): e = empty((0, y, 0)); lamp(e, -2.95, -1); lamp(e, 2.95, 1)
TP = empty((0, -4.6, 0)); cyl(.07, 4.7, (-2.5, 0, 2.35), '#15131f', TP, bev=0); tube([(-2.5, 0, 4.62), (0, 0, 4.62)], .06, '#15131f', TP); box((.62, .3, 1.62), (0, .05, 3.85), mat('#15131f', .5), TP, bev=.08)
LMP = {}
for n_, z, c in (('r', 4.36, '#ff2a3a'), ('a', 3.85, '#ffb02a'), ('g', 3.34, '#2aff8a')): LMP[n_] = (ball((.2, .08, .2), (0, .2, z), mat(c, .4, 9), TP), ball((.2, .08, .2), (0, .2, z), mat(shade(c, .22), .5), TP))
BKEY = area((-2.5, 7, 5), (0, 0, 1), 210, 2.5, '#a99aff'); BSIG = area((0, -4.2, 3.6), (0, 0, .6), 0, 1.0, '#ff2a3a'); BRIM = area((3, -3, 4), (0, 0, 1.2), 150, 1.5, '#ff8ac0'); MO2 = ball((1.7, .1, 1.7), (4.2, -36, 14), mat('#fff0cc', .6, 1.7)); [ball(.05 + .05 * rnd.random(), (rnd.uniform(-14, 14), -37, rnd.uniform(9, 28)), mat('#ffffff', .5, 5)) for _ in range(60)]

# ---------------------------------------------------------------- the radio
use('RADIO')
box((8, .3, 5), (0, .3, 1), mat('#3d3170', .75, noise=.05), bev=.05); box((2.5, .22, 1.5), (0, .08, 1.35), mat('#15131f', .4), bev=.1); SCR = box((2.2, .05, 1.0), (0, -.06, 1.48), mat('#5a2f9a', .4, .8), bev=.04); OFFS = box((2.2, .05, 1.0), (0, -.055, 1.48), mat('#0d0b16', .2), bev=.04)
TX = [text('SEE YOU AGAIN', (0, -.1, 1.76), mat('#ffffff', .5, 2.2), .25, font=FONT, ext=.004), text('Tyler, the Creator', (0, -.1, 1.53), mat('#ffd21e', .5, 1.8), .165, font=FONT, ext=.004)]; EQ = [box((.075, .03, 1), (-.88 + i * .11, -.1, 1.1), mat('#ff8ad0', .5, 2), bev=0) for i in range(17)]
KN = [empty((x, -.12, .8)) for x in (-.85, .85)]; [(cyl(.16, .2, (0, 0, 0), mat('#c8ccd8', .3, metal=.6), k, (pi / 2, 0, 0), .03), box((.025, .03, .11), (0, -.11, .07), '#ff5f8a', k, bev=.005)) for k in KN]; BTS = [box((.2, .1, .12), (-.36 + i * .24, -.06, .79), mat('#4a4270', .5), bev=.03) for i in range(4)]
HA = empty(); sk = mat('#b97a52', .55); ball((.13, .16, .11), (0, 0, 0), sk, HA); HA.scale = [1.45] * 3; tube(bez((.02, -.02, -.06), (.05, -.5, -.12), (.5, -.95, -.95), 14), .125, mat('#7a55e0', .85), HA); lathe([(.12, -.05), (.15, 0), (.12, .05)], (.02, -.12, -.075), mat('#6a47cc', .9), HA, (pi / 2, 0, 0)); tube([(-.02, .06, .03), (-.04, .3, .06)], .045, sk, HA); [ball((.045, .09, .045), (x, .1, -.04), sk, HA) for x in (.05, .1)]
RA = area((-1.6, -3, 3), (0, 0, 1.3), 190, 1.2, '#c8b8ff'); RB = area((2.0, -2, .4), (0, 0, 1.2), 80, 1, '#ff8ac0'); RS = area((0, -1.4, 3), (0, 0, 1.3), 0, 1, '#ffc46a')

# ---------------------------------------------------------------- the chip shop, with the street outside
use('CAFE')
box((9, .12, 1.0), (0, 1.5, .5), mat('#c0486a', .7), bev=0); box((9, .12, 2.4), (0, 1.5, 4.4), mat('#7a3a8a', .8), bev=0); [box((.16, .16, 2.4), (x, 1.48, 2.1), '#ffe8d0', bev=.02) for x in (-2.4, 0, 2.4)]; box((9, .2, .12), (0, 1.45, 1.02), '#ffe8d0', bev=.02); box((9, .2, .12), (0, 1.45, 3.2), '#ffe8d0', bev=.02); box((9, 6, .1), (0, -1, -.05), mat('#4a3060', .4), bev=0)
box((40, .1, 14), (0, 14, 6), mat('#2c2160', 1, .5), bev=0); box((40, 12, .1), (0, 8, -.05), mat('#241f42', .3), bev=0); [lit(-8 + i * 2.1, 12, 1.8, 3 + 3 * rnd.random(), col='#3a2a70', seed=90 + i) for i in range(9)]; text('CHIPS', (0, 1.36, 3.85), mat('#ff8ad0', .5, 5), .75, font=FONT, ext=.03)
box((2.7, .95, .09), (0, -.35, .98), mat('#ffe8d0', .35), bev=.03); cyl(.09, .95, (0, -.35, .48), '#c8ccd8', bev=0); [box((1.2, .5, 1.5), (x * 1.9, .55, .75), mat('#e85a7a', .5), bev=.12) for x in (-1, 1)]
CHB = empty((.05, -.5, 1.04)); box((.44, .26, .2), (0, 0, .1), mat('#ff5f5a', .6), CHB, bev=.04); [box((.045, .045, .3), (rnd.uniform(-.17, .17), rnd.uniform(-.07, .07), .26), mat('#ffcf5a', .6), CHB, (rnd.uniform(-.3, .3), rnd.uniform(-.4, .4), 0), .012) for _ in range(18)]
mascot((-2.05, 1.3, 1.2), .15); CB = boy(); CM = Char(skin='#f0b48c', top='#2fb58a', legs='#2b2f4a', eye='#3a6a8a', nose=1.1, fat=1.12); CM.hair = '#c8642a'; cap_hair(CM.head, '#c8642a'); tufts(CM.head, '#c8642a', [(x * .16, -.3 + .06 * abs(x), .5 - .03 * abs(x), 1.1) for x in (-2, -1, 0, 1, 2)]); [b.data.materials.__setitem__(0, mat('#a8501e', .7)) for b in CM.brows]
area((0, -3.4, 4.2), (0, 0, 1.3), 190, 2, '#ffe0c0'); area((2.6, -1.4, 3.6), (0, 0, 1.4), 90, 1.4, '#ff8ac0'); area((-2.6, .9, 3.4), (0, 0, 1.4), 90, 1.2, '#a99aff'); area((0, 4, 5), (0, 5.5, .8), 200, 3, '#ffc07a')

# ---------------------------------------------------------------- the dream: a sunflower field under a pink sky
use('DREAM')
box((90, .1, 60), (0, 40, 10), mat('#ff9ac0', 1, .55), bev=0); box((90, 70, .1), (0, 20, -.05), mat('#5a9a5a', .9, noise=.1), bev=0); ball((4.4, .1, 4.4), (0, 38, 7.5), mat('#ffe0a0', .6, 1.9))
SF = []
for i in range(70):
    R = random.Random(i); y = R.uniform(-1.2, 11); x = R.choice((-1, 1)) * (R.uniform(.75, 2.2) + y * R.uniform(0, .5)) if y < 4.5 else R.uniform(-6, 6); e, st = flower(R.uniform(1.9, 2.6), None, (x, y, -.3)); SF.append((st, R.uniform(0, 6)))
for x, y, z, k in ((-5.5, 32, 13, 2.2), (5.8, 33, 17, 2.6), (-4, 34, 22, 1.8), (6, 31, 9, 1.5)):
    for a, b, r in ((0, 0, 1), (-.9, -.15, .7), (.9, -.12, .75), (.35, .32, .7)): ball((r * k, .3, r * k * .7), (x + a * k, y, z + b * k), mat('#ffe6f0', 1, .7))
DG = girl(); DB = boy(); PET = [ball((.05, .012, .1), (0, 0, 0), mat('#ffd21e', .5, .6)) for _ in range(46)]; area((-3, -4, 4.5), (0, 0, 1.4), 210, 2, '#ffe6d0'); area((2.5, 4, 4), (0, 0, 1.6), 330, 2, '#ffd08a'); area((3, -2, 2.6), (0, 0, 1.4), 90, 1.4, '#ff9ad0')

# ---------------------------------------------------------------- shots
def notes(t, c, r=.6, k=1., h=1.1, on=1.):
    for i, n in enumerate(NT):
        u = (t * .4 + i / len(NT)) % 1; a = i * 2.4 + t * .8; n.location = V(*c) + V((r + .5 * u) * math.cos(a), .2 * math.sin(a), h * u); q = max(.001, .34 * k * on * math.sin(pi * u) ** .5); n.scale = (q, q, q); n.rotation_euler = (0, .3 * math.sin(t * 3 + i), 0)
def rainy(t, on):
    for i, o in enumerate(RN): R = random.Random(i); f = (t * (1.6 + .5 * R.random()) + R.random()) % 1; o.location = (R.uniform(-4, 4) - .8 * (f - .5), R.uniform(-3.5, 6), 6 * (1 - f)); o.rotation_euler = (0, .13, 0); o.hide_render = not on
def road(t, red=1., green=0., drive=0., rain=False, her=False, mini=False, stop=True, note_=False):
    """drive = metres travelled: lamps and road lines slide past."""
    show('ROAD', 'YOU', *(['HER'] if her else []), *(['MINI'] if mini else [])); world('#2a1c5e', '#8a3f8a', .55)
    for i, e in enumerate(LP): e.location = (0, -6 + (i * 6.2 + 5 + drive) % 31, 0)
    for i, o in enumerate(DSH): o.location = (0, -7 + (i * 2.6 + drive) % 23.4, .011)
    vis(STL, stop); rainy(t, rain); SIG.data.energy = 140 * red + 170 * green; SIG.data.color = lin('#ff2a3a' if red >= green else '#2aff8a')[:3]; IL.data.energy = 15; IH.data.energy = 15; IH.data.color = lin('#ffd0a0')[:3]; GLOW.data.energy = 0
    [vis(n, note_) for n in NT]; FST.rotation_euler = (0, .16 * math.sin(t * 6), 0); put(CY_, -1.12); put(CH, 1.12)
def hum(t, k=1.): return .012 * math.sin(t * 38) * k
LX = 1.12
def two(t, y=-8.6, u=0., x=0., z=1.75, tz=1.95): look(cam, (x + .25 * math.sin(t * .4), y + .9 + .7 * u, z), (x * .5, 0, tz - .22), 34, t=t, dof=(0, -.4, 1.4))
def s0(t, l, d, u):
    n = W(0, 'And') - .1
    if t < n:
        road(t, her=True, note_=True); drv(YU, t=t, **sing(t)); drv(HR, t=t, **sing(t, 9, 1, .4)); PANE.location.z = .4; notes(t, (0, -.4, 1.7), .9, 1.2, 1.7); two(t, -8.9, u * 1.3)
    else:
        q = t - n; back_(t, 0, 1); put(CH, LX, -1.2 - 5.6 * q ** 1.5, .9 * ss(q, .5, 1.6)); CH.location.x = LX + 3.8 * ss(q, .7, 2.2); drv(HR, t=t); drv(YU, t=t, head=(.5, 0, 0), R=(.45, -.6, 1.7 + .08 * math.sin(t * 11))); look(cam, (-.6, 8.2 - .4 * q, 2.1), (.2, -1, 1.9), 34, t=t, dof=(-1, 0, 1.4))
def back_(t, red, green, her=True):
    show('BACK', 'YOU', *(['HER'] if her else [])); world('#2a1c5e', '#8a3f8a', .55); BSIG.data.energy = 300; BSIG.data.color = lin('#ff2a3a' if red else '#2aff8a')[:3]; IL.data.energy = 5; IH.data.energy = 5
    for k, on in (('r', red), ('a', 0), ('g', green)): vis(LMP[k][0], on); vis(LMP[k][1], not on)
    put(CY_, -LX); put(CH, LX)
def s1(t, l, d, u):
    road(t, note_=True); m = W(1, "You're") - .08; put(CY_, -LX, 0, .02 * math.sin(t * 4.6), .03 * abs(math.sin(t * 4.6)))
    k = sing(t, 10, 1.15); 
    if t > m: k['R'] = (.12, -.62, 1.36 + .03 * math.sin(t * 9)); k['L'] = (-.5, -.55, 1.45 + .18 * math.sin(t * 4.6))
    drv(YU, t=t, **k); notes(t, (-LX, -.6, 1.7), .75, 1, 1.1); look(cam, V(-LX + .25, -5.6, 1.6).lerp(V(-LX - .25, -3.9, 1.62), ss(l, 0, d)), (-LX - .2, 0, 1.55), 34, t=t, dof=(-LX - .38, -.2, 1.5))
def fromhim(t, a=0., push=0., lens=40):
    """from his seat, through her open window"""
    put(CY_, -LX - 30); FILL.location = (-.9, -1.9, 2.0); FILL.rotation_euler = (V(LX - .4, 0, 1.4) - V(-.9, -1.9, 2.0)).to_track_quat('-Z', 'Y').to_euler(); FILL.data.energy = 42; look(cam, (-1.75 + push, -.42 + .06 * math.sin(t * .5), 1.6), (LX - .35, -.06, 1.5 + a), lens, t=t, dof=(LX - .5, -.05, 1.5))
def fromher(t, push=0.):
    FILL.location = (.9, -1.9, 2.0); FILL.rotation_euler = (V(-LX - .4, 0, 1.4) - V(.9, -1.9, 2.0)).to_track_quat('-Z', 'Y').to_euler(); FILL.data.energy = 42
    put(CH, LX + 30); look(cam, (1.75 - push, -.42, 1.6), (-LX - .35, -.06, 1.5), 40, t=t, dof=(-LX - .3, 0, 1.5))
def s2(t, l, d, u):
    n = W(2, 'The') - .12; w = W(2, 'And') - .08; road(t, her=True, note_=True); PANE.location.z = .4
    if t < n: k = ss(l, .05, .5); drv(YU, t=t, head=(.95 * k, 0, 0), look=(.5 * k, 0), lid=.05, brow=(1.1, 0), mouth=dict(open=.3 * (1 - k), smile=.3, wide=.1)); drv(HR, t=t, **sing(t)); notes(t, (LX, -.5, 1.7), .8, 1); look(cam, (-.35, -4.9 + .5 * u, 1.65), (-.35 + .3 * k, 0, 1.55), 34, t=t, dof=(-LX, -.2, 1.5))
    elif t < w: drv(HR, t=t, **sing(t, 9)); notes(t, (LX - .3, -.6, 1.6), .7, .8); fromhim(t, 0, .35 * (t - n) / (w - n))
    else:
        q = t - w; k = sing(t, 13, 1.35); k['head'] = (-.35 + .3 * math.sin(t * 3), -.32 + .1 * math.sin(t * 6), .2 * math.sin(t * 3)); k['lid'] = .95; k['R'] = (.1, -.6, 1.4); k['L'] = (-.45, -.6, 1.5 + .15 * math.sin(t * 6)); drv(HR, t=t, **k); notes(t, (LX - .3, -.6, 1.6), .7, .8); look(cam, (LX - .1, -3.5 + .3 * q, 1.6), (LX - .28, 0, 1.55), 36, t=t, dof=(LX - .38, -.2, 1.5))
def s3(t, l, d, u):
    a, b = W(3, 'She') - .1, W(3, "You're") - .1; road(t, her=True); PANE.location.z = .4
    if t < a: drv(HR, t=t, **sing(t, 9, .7)); FST.rotation_euler = (0, .3 * math.sin(t * 6), 0); look(cam, V(LX + .75, -2.75, 1.62).lerp(V(LX + .5, -2.35, 1.5), u * 1.4), (LX + .2, -.4, 1.4), 40, t=t, dof=(LX + .36, -.6, 1.4))
    elif t < b: k = ss(t, a, a + .3); drv(HR, t=t, head=(-.95 * k, .06 * math.sin(t * 14), .1), look=(-.35, 0), lid=.5, low=.5, brow=(.8, -.3), mouth=dict(open=.55 + .15 * math.sin(t * 14), smile=1, wide=.15), R=(.16, -.5, 1.22)); fromhim(t, .02, .2)
    else: k = ss(t, b, b + .4); drv(YU, t=t, head=(.95, -.03, .08), look=(.35, .05), lid=.12, brow=(1.0, -.3), mouth=dict(open=.25 * ss(t, b + .5, b + .8), smile=.9, wide=.12), R=(.66, -.42, 1.1 + .4 * k + .05 * math.sin(t * 9) * k)); fromher(t, .3 * (t - b))
def s4(t, l, d, u):
    g = W(4, 'And') - .1
    if t < g:
        back_(t, 0, 1); m = W(4, 'She') - .25; q = max(0, t - m); put(CH, LX, -1.9 * q ** 1.7, 0); CH.rotation_euler = (0, 0, 1.2 * ss(q, .45, 1.5)); CH.location.x = LX + 4.2 * ss(q, .7, 1.9) ** 1.3; drv(HR, t=t); drv(YU, t=t, head=(.7, 0, 0), R=(.5, -.55, 1.6)); look(cam, V(0, 8.4, 2.3).lerp(V(0, 7.4, 2.1), u), (0, -1.5, 2.5), 34, t=t, dof=(0, -1, 1.6))
    else: q = t - g; road(t, 0, 1); drv(YU, t=t, head=(lerp(.95, .7, ss(q, 0, .6)), .1 * ss(q, 0, .6), 0), look=(.3, 0), lid=.2, brow=(.9, .9), mouth=dict(open=.0, smile=-.6, wide=.09), R=(.5, -.55, lerp(1.6, 1.2, ss(q, .1, .9)))); two(t, -6.6, -.6 * u, -.1, 1.65, 1.75)
def radio(t, off=99., press=0.):
    show('RADIO'); world('#1c1440', '#3a2060', .35); on = t < off; vis(SCR, on); vis(OFFS, not on); [vis(o, on) for o in TX]
    for i, o in enumerate(EQ): h = .06 + .2 * abs(math.sin(t * (5 + i * .37) + i * 1.3)) * abs(math.sin(t * 1.9 + i)); vis(o, on); o.scale = (1, 1, h); o.location.z = 1.06 + h / 2
    RS.data.energy = 60 * max(0, math.sin(t * 2.6)) ** 3; RS.location.x = -3 + 6 * ((t * .41) % 1); RA.data.energy = 190 if on else 110
def s5(t, l, d, u):
    n = W(5, 'See') - .15
    if t < n: road(t, 0, 0, drive=l * 9, stop=False, note_=True); notes(t, (-LX, -.6, 1.7), .7, .8); drv(YU, t=t, head=(.12, .03, .1), look=(.3, .1), lid=.18, brow=(.9, .2), mouth=dict(smile=.7, wide=.1)); put(CY_, -LX, 0, 0, hum(t)); look(cam, (-.7, -4.4, 1.6), (-LX - .15, 0, 1.55), 34, t=t, dof=(-LX - .38, -.2, 1.5))
    else: radio(t); HA.location = (0, 0, -40); k = (t - n) / (E(5) - n); look(cam, V(-.5, -4.7, 1.75).lerp(V(.12, -3.9, 1.5), k), (0, 0, 1.4), 34, t=t, dof=(0, -.1, 1.45))
def cross(t, t0, v=5.2, y=6.4, x0=-7.): IM.data.energy = 0; put(MC, x0 + v * (t - t0), y, pi / 2); MH.pose(loc=(-.38, .15, .15), rz=0, t=t, L=(-.2, -.6, 1.05), R=(.2, -.6, 1.05), **sing(t))
def s6(t, l, d, u, find=False):
    sm = W(6, 'Same', 1) - .1; nb = W(6, 'Nobody') - .12
    if t < W(6, 'Same') - .1: road(t, 0, 0, drive=l * 10, stop=False); drv(YU, t=t, head=(.1 * math.sin(t * 2), 0, 0), lid=.15, brow=(.8, 0), mouth=dict(smile=.7, wide=.11)); put(CY_, -LX, 0, 0, hum(t)); look(cam, (.5 - .8 * u, -7.2, 1.9), (-.75, 0, 1.75), 34, t=t, dof=(-LX, -.4, 1.4))
    elif t < sm: radio(t); q = t - W(6, 'Same'); HA.location = (.85, -.42 , .72); HA.rotation_euler = (0, .5 * ss(q, 0, .5), 0); KN[1].rotation_euler = (0, 1.4 * ss(q, 0, .5), 0); look(cam, (.75, -3.5 + .3 * q, 1.35), (.35, 0, 1.22), 34, t=t, dof=(.3, -.1, 1.4))
    else:
        road(t, mini=True); cross(t, nb - .95); q = ss(t, sm + .35, sm + .8); k = ss(t, nb, nb + .3); drv(YU, t=t, head=(.95 * q, .02 + .08 * k, 0), look=(.4 * q, 0), lid=.12 + .2 * k, brow=(1.0 - .3 * k, .8 * k), mouth=dict(smile=lerp(.7, -.6, k), wide=.1))
        if find: IM.data.energy = 26; put(CY_, 0, z=-40); look(cam, (MC.location.x * .55, -1.8, 1.7), (MC.location.x, 6.4, 1.25), 40, t=t, dof=(MC.location.x, 6, 1.4))
        else: two(t, -7.9, (t - sm) * .25, 0, 1.75, 1.9)
def s7(t, l, d, u, find=False):
    m = W(7, 'And', 1) - .1; drv(YU, t=t, head=(.6 + .3 * math.sin(t * 2.4), .05, .05), look=(.4, 0), lid=.3, brow=(.8, .7), mouth=dict(smile=-.5, wide=.09), L=(-.3, -.6, 1.32), R=(.26, -.66, 1.16))
    if t < m: road(t, rain=True, mini=True); cross(t, A(7) - .25, 4.6, 7.6); IM.data.energy = 26 * find; find and put(CY_, 0, z=-40); (look(cam, (MC.location.x * .5, -1.6, 1.7), (MC.location.x, 7.6, 1.25), 42, t=t, dof=(MC.location.x, 7, 1.4)) if find else two(t, -7.2, .4 * u, .1))
    else:
        road(t, mini=True); put(MC, 3.5, 3.6, .25); MH.pose(loc=(-.38, .15, .15), rz=0, t=t, head=(-.5 + .5 * math.sin(t * 2), 0, 0), look=(-.3, 0), lid=.1, L=(-.2, -.6, 1.05), R=(.2, -.6, 1.05)); drv(YU, t=t, head=(-.15, .3, .22), lid=.85, brow=(.6, .5), mouth=dict(smile=-.3, wide=.08), L=(-.3, -.6, 1.3), R=(.2, -.6, 1.2))
        find and put(CY_, 0, z=-40); (look(cam, (1.9, -2.2, 1.7), (3.2, 3.6, 1.3), 40, t=t, dof=(3.2, 3, 1.4)) if find else two(t, -7.6, .4 * u, .45))
def s8(t, l, d, u, find=False):
    w = W(8, 'Which') - .12; m = W(8, 'Missing') - .1
    if t < w or find:
        show('CAFE', 'MINI'); world('#2a1c5e', '#8a3f8a', .5); MC.scale = [.8] * 3; put(MC, -5.2 + 3.7 * (l - .1), 4.6, pi / 2); MH.pose(loc=(-.38, .15, .15), rz=0, t=t, L=(-.2, -.6, 1.05), R=(.2, -.6, 1.05), **sing(t)); q = t * 7
        CM.pose(loc=(.92, .15, 0), rz=-.5, t=t, head=(-.25, .05, .1 * math.sin(q)), look=(-.4, 0), lid=.3, brow=(1.0, -.5), brow2=(.4, .5), mouth=dict(open=.3 + .25 * math.sin(t * 13), smile=.6, wide=.12), L=(-.42, -.62, 1.12), R=(.56, -.3, 1.75 + .05 * math.sin(t * 12)))
        CB.pose(loc=(-.92, .15, 0), rz=.5, t=t, head=(.15, .16, -.12), look=(.4, .15), lid=.35, brow=(.6, .9), mouth=dict(smile=-.6, wide=.09), L=(-.4, -.62, 1.12), R=(.36, -.62, 1.12))
        (look(cam, (MC.location.x * .6, -.9, 1.9), (MC.location.x, 4.6, 1.2), 40, t=t, dof=(MC.location.x, 4.2, 1.2)) if find else look(cam, (.2 - .3 * u, -5.4 + .8 * l / 2.5, 1.95), (0, 0, 1.85), 34, t=t, dof=(0, -.1, 1.5)))
    else:
        show('DREAM'); world('#ffb0c8', '#ffd0a0', .6); [setattr(st, 'rotation_euler', (0, .1 * math.sin(t * 1.6 + p), 0)) for st, p in SF]; f = W(8, 'might') - .1; k = ss(t, f, f + .45); a = t * 2.2; [vis(p, False) for p in PET]
        DG.root.scale = [max(.001, 1 - k)] * 3; DG.pose(loc=(.0, 1.6 if t < m else 1.9, .0 + .05 * abs(math.sin(a)) + .7 * k), rz=.35 * math.sin(t * 1.1) + 2.5 * k, side=.07 * math.sin(a), t=t, head=(.1 * math.sin(t), -.05, .12 * math.sin(a)), lid=.7, low=.2, brow=(.9, -.4), mouth=dict(smile=1, wide=.12), L=(-.62, -.25, 1.15 + .3 * math.sin(a)), R=(.62, -.25, 1.15 - .3 * math.sin(a)))
        if t < m: DB.pose(loc=(0, 0, -40)); look(cam, V(.4, -4.6, 1.35).lerp(V(-.2, -3.4, 1.5), (t - w) / (m - w)), (0, 1.5, 1.7), 34, t=t, dof=(0, 1.3, 1.5))
        else:
            DB.pose(loc=(-.15, -1.5, 0), rz=pi - .12, t=t, head=(0, -.05, 0), R=(-.2, -.6, 1.1 + .35 * k), L=(-.4, .0, .7), feet=None)
            for i, p in enumerate(PET):
                q = t - f - .12; vis(p, q > 0); R = random.Random(i); an = R.uniform(0, 6.3); z = R.uniform(.4, 2.1)
                if q > 0: r = R.uniform(.5, 1.5) * (1 - math.exp(-q * 2.6)); p.location = (r * math.cos(an + q), 1.9 + r * .5 * math.sin(an + q), z + .7 * q * R.uniform(.3, 1.2)); p.rotation_euler = (q * 4 + i, q * 3, i)
            look(cam, (.95, -5.1 + .3 * (t - m), 1.95), (.0, 1.2, 1.75), 34, t=t, dof=(0, 1.7, 1.5))
def s9(t, l, d, u):
    a, b = W(9, 'Music') - .15, W(9, 'Straight') - .1
    if t < a: road(t, 0, 0, drive=l * 9, stop=False); put(CY_, -LX, 0, 0, hum(t)); drv(YU, t=t, head=(0, .14, .12), look=(0, -.1), lid=.5, brow=(.5, .9), mouth=dict(smile=-.7, wide=.1)); look(cam, (-.9 - .2 * u, -4.3, 1.55), (-LX - .2, 0, 1.52), 34, t=t, dof=(-LX - .38, -.2, 1.5))
    elif t < b: o = W(9, 'off'); k = ss(t, a, o - .02) * (1 - .5 * ss(t, o + .15, o + .5)); radio(t, o); HA.location = (.36 + .3 * (1 - k), -.5 - .5 * (1 - k), .8 - .25 * (1 - k)); look(cam, (.4, -3.7, 1.45), (.15, 0, 1.25), 34, t=t, dof=(.2, -.1, 1.3))
    else: q = t - b; road(t, 0, 0, drive=20 + q * 12, stop=False); put(CY_, -LX, 0, 0, hum(t)); drv(YU, t=t, head=(0, .08, .05), lid=.4, brow=(.5, .7), mouth=dict(smile=-.4, wide=.1)); two(t, -8.2, 0, -.2)
def s10(t, l, d, u): road(t); drv(YU, t=t, head=(-.1 + .05 * math.sin(t), .16, .1), look=(-.1, -.2), lid=.5, brow=(.5, .8), mouth=dict(smile=-.5, wide=.09)); two(t, -7.6, u * .6, 0, 1.75, 1.85)
def s11(t, l, d, u):
    k = 1 - (1 - cl(l / max(.6, d - .15))) ** 2.2; road(t, her=True, note_=l > .2); PANE.location.z = 1.5; put(CH, LX, lerp(15, 0, k)); GLOW.location.y = CH.location.y - 2.6; GLOW.data.energy = 160 * (1 - ss(k, .8, 1)); h = ss(l, .35, .8); notes(t, (LX, CH.location.y - .5, 1.7), .8, 1.1, 1.3, ss(l, .2, .6)); drv(HR, t=t, **sing(t)); drv(YU, t=t, head=(.95 * h, .1 * (1 - h), 0), look=(.4 * h, 0), lid=lerp(.5, -.1, h), brow=(.6 + .9 * h, .3 * (1 - h)), mouth=dict(open=.3 * h, smile=.2, wide=.08)); two(t, -7.0, u * .5, 0, 1.75, 1.8)
def s12(t, l, d, u):
    i_, g = W(12, "I've") - .15, W(12, 'looking') - .1; a = W(12, 'And') - .1; PZ = lerp(1.5, .4, ss(l, .15, max(1.0, a - A(12) - .1))); road(t, her=True); PANE.location.z = PZ; tk = dict(open=.12 + .4 * abs(math.sin(t * 8.5)) * abs(math.sin(t * 3.1 + .5)), smile=.8, wide=.11)
    if t < i_: k = ss(l, .1, .5); drv(HR, t=t, head=(-.95 * k, 0, .05), look=(-.35 * k, 0), lid=.12, brow=(1.1, -.3), mouth=dict(smile=.9, wide=.12)); fromhim(t, 0, .1 * l)
    elif t < g:
        m = lerp(i_, g, .5)
        if t < m: drv(HR, t=t, head=(-.95, .03 * math.sin(t * 5), .06 * math.sin(t * 3)), look=(-.35, 0), lid=.15, brow=(1.0, -.2), brow2=(1.2, -.5), mouth=tk, R=(.4, -.5, 1.2 + .12 * math.sin(t * 5))); fromhim(t, .0, .35 + .2 * (t - i_))
        else: drv(YU, t=t, head=(.95, 0, .05), look=(.35, 0), lid=-.12, brow=(1.5, -.4), mouth=dict(open=.35, smile=.3, wide=.08)); fromher(t, .3 * (t - m))
    else: drv(HR, t=t, head=(-.95, .06, .14), look=(-.35, .05), lid=.3, low=.35, brow=(.9, -.6), mouth=tk if t < E(12) - .5 else dict(smile=1.1, wide=.13)); fromhim(t, .0, .62 + .15 * (t - g), 44)
def s13(t, l, d, u):
    n = W(13, 'Nobody') - .1; gt = W(13, 'green') - .1
    if t < n: back_(t, t < gt, t >= gt); drv(YU, t=t, head=(.9, 0, 0)); drv(HR, t=t, head=(-.9, 0, 0)); PANE.location.z = .4; look(cam, (0, 8.0 - .5 * u, 2.2), (0, -1.5, 2.6), 34, t=t, dof=(0, 0, 1.6))
    else: q = t - n; road(t, 0, 1, her=True, note_=True); PANE.location.z = .4; drv(YU, t=t, head=(.85, .02, .08), look=(.4, 0), lid=.3, low=.3, brow=(1, -.4), mouth=dict(smile=1.1, wide=.13)); drv(HR, t=t, head=(-.95, .02, -.08), look=(-.4, 0), lid=.3, low=.3, brow=(1, -.4), mouth=dict(smile=1.1, wide=.13)); notes(t, (0, -.4, 1.7), .7, 1.1, 1.6); two(t, -7.6, .5 * q)
def s14(t, l, d, u):
    """three quick looks back at the yellow car, then the opening picture again"""
    a = W(14, 'She') - .1; e = E(14); k = (a - A(14))
    p = [A(14), A(14) + k * .5, a, a + .45 * (e - a)]
    if t < p[1]: q = W(6, 'Nobody') + .55 + (t - p[0]); s6(q, q - A(6), TL[6]['d'], .5, True)
    elif t < p[2]: q = A(7) + .8 + (t - p[1]); s7(q, q - A(7), TL[7]['d'], .5, True)
    elif t < p[3]: q = W(7, 'And', 1) + .1 + (t - p[2]); s7(q, q - A(7), TL[7]['d'], .5, True)
    else: v = t - p[3]; road(v, her=True, note_=True); drv(YU, t=v, **sing(v)); drv(HR, t=v, **sing(v, 9, 1, .4)); PANE.location.z = .4; notes(v, (0, -.4, 1.7), .9, 1.2, 1.7); two(v, -8.3, -.6 * v / (e - p[3]))
L_ = len(TL); END = E(L_ - 1)
CUT = [(A(i) if i else 0, globals()[f's{i}']) for i in range(L_)]
SUB = [W(0, 'And'), W(2, 'The'), W(2, 'And'), W(3, 'She'), W(3, "You're"), W(4, 'And'), W(5, 'See'), W(6, 'Same'), W(6, 'Same', 1), W(6, 'Nobody'), W(7, 'And', 1), W(8, 'Which'), W(8, 'Missing'), W(8, 'might'), W(9, 'Music'), W(9, 'Straight'), W(12, "I've"), W(12, 'looking'), W(13, 'Nobody'), W(14, 'She')]
RESET = freeze()
def frame(f):
    RESET()
    t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .6) * FPS) for a, b in zip(pts, pts[1:])]
    if m == 'list': print(','.join(map(str, fs))); fs = []
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
