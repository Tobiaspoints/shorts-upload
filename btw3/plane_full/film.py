"""The plane with no fuel, the whole story. Opening pictures come from ../plane/film.py; everything after "ten seconds ago" is here. usage as ../plane/film.py"""
import os
HERE0 = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(HERE0, '..', 'plane', 'film.py')
exec(open(__file__).read().split('CUT = [(A(i)')[0])
HP = pi / 2
# ---------------------------------------------------------------- extra bits for the sets we already have
use('KILO'); KP = empty((.0, -.14, -.02)); box((1.25, .03, .62), (0, 0, 0), mat('#f4f1e6', .6), KP, bev=.02); [cyl(.03, .03, (x, -.02, z), mat('#9aa3ad', .3, metal=.8), KP, (HP, 0, 0), bev=.004) for x in (-.56, .56) for z in (-.25, .25)]
text('FUEL GOES IN', (0, -.02, .17), '#161b30', .15, KP, font=FONT, ext=.002); text('KILOS', (0, -.02, -.1), '#c22a1e', .36, KP, font=FONT, ext=.002)
use('TANK'); box((6, .1, 6), (0, 1.2, 0), mat('#4f86a8', .85), bev=0); box((6, 3, .1), (0, 0, -1.02), mat('#3d6c8a', .85), bev=0); cyl(.56, 1.8, (0, 0, -.05), mat('#dff3ff', .05, glass=.16)); [torus(.57, .035, (0, 0, z), mat('#c3ccd6', .3, metal=.6), None) for z in (-.95, .85)]
LIQ = cyl(.52, 1., (0, 0, -.45), mat('#f0a020', .25, .35), bev=.01)
for z, a, c in ((.62, 'NEEDED', '#ffffff'), (-.13, 'YOU', '#ffd92e')): box((.36, .02, .035), (-.4, -.56, z), mat(c, .5, .8), bev=0); text(a, (.12, -.62, z), mat(c, .5, .8), .2, font=FONT, ext=.006)
area((-1.6, -2.6, 2.4), (0, 0, 0), 110, 1.6, '#fff2dc'); area((1.9, -1.6, .4), (0, 0, 0), 35, 1.2, '#cfe6ff')
use('BOOK'); box((5, .1, 5), (0, .5, 0), DARK, bev=0); BK = empty(); box((1.5, .1, 2.0), (0, .07, 0), mat('#a8372c', .7), BK, bev=.03); box((1.36, .05, 1.86), (0, 0, 0), mat('#fbf8ee', .9), BK, bev=.004); text('WHEN THINGS GO WRONG', (0, -.03, .78), '#c22a1e', .105, BK, font=FONT, ext=.001)
ROWS = (('SPILT COFFEE', '4'), ('BIRD IN COCKPIT', '9'), ('TOILET BLOCKED', '12'), ('1 ENGINE STOPS', '17'), ('2 ENGINES STOP', '')); INKB = '#1c2233'
for i, (a, b) in enumerate(ROWS):
    z = .5 - .25 * i; q = text(a, (-.6, -.03, z), INKB if i < 4 else '#c22a1e', .115, BK, font=FONT, ext=.001); q.data.align_x = 'LEFT'; text(b, (.56, -.03, z), INKB, .115, BK, font=FONT, ext=.001); box((1.24, .003, .005), (0, -.027, z - .11), mat('#c9d2dc', .9), BK, bev=0)
QM = text('???', (.5, -.035, -.5), '#c22a1e', .17, BK, font=FONT, ext=.002)
FLP = []
for i in range(6):
    e = empty((-.68, -.05 - .013 * i, 0), BK); box((1.34, .004, 1.84), (.67, 0, 0), mat('#f6f2e4', .9), e, bev=0); [box((1.0 - .2 * ((j * 7 + i) % 3), .004, .03), (.62, -.004, .7 - .13 * j), mat('#9aa6b6', .9), e, bev=0) for j in range(11)]; FLP.append(e)
area((-1.3, -2.4, 1.9), (0, 0, 0), 80, 1.5, '#fff0d8'); area((1.5, -1.8, -.2), (0, 0, 0), 20, 1.4, '#cfe6ff')
# ---------------------------------------------------------------- outdoors light
use('OUT'); sun((.75, .28, .5), 3.6, '#fff0d2', .05); CR2 = random.Random(11)
for i in range(30):
    a, R_ = 2 * pi * i / 30 + CR2.uniform(-.08, .08), CR2.uniform(170, 260); e = empty((R_ * math.cos(a), R_ * math.sin(a), CR2.uniform(38, 150))); z = CR2.uniform(.8, 1.5); [ball((CR2.uniform(9, 15) * z, CR2.uniform(9, 15) * z, CR2.uniform(5, 8) * z), (CR2.uniform(-15, 15), CR2.uniform(-15, 15), CR2.uniform(-1, 4)), mat('#ffffff', .95, .25), e) for _ in range(5)]
use('SKYC'); CLM = mat('#ffffff', .95); CR = random.Random(3); CLD = []
for i in range(26):
    e = empty((CR.uniform(-70, 70), CR.uniform(-30, 120), CR.uniform(-26, 16))); CLD.append(e); [ball((CR.uniform(3, 6), CR.uniform(2.5, 4), CR.uniform(1.6, 2.8)), (CR.uniform(-5, 5), CR.uniform(-2, 2), CR.uniform(-.6, 1)), CLM, e) for _ in range(5)]
# ---------------------------------------------------------------- the plane from outside. PL sits on the ground under the main wheels, nose towards -y
use('PLANE'); WH, STR, TEAL = mat('#f4f1e6', .45), mat('#c8402f', .5), mat('#2f7f78', .5); PL = empty(); PB = empty((0, -1.2, 3.5), PL)
lathe([(0, -13), (.3, -12.6), (.85, -10.8), (1.45, -8), (1.85, -5), (1.9, 0), (1.9, 5.5), (1.66, 8.9), (1.3, 10.9), (.75, 12.35), (0, 13)], (0, 0, 0), WH, PB, (HP, 0, 0), n=48)
for sg in (-1, 1):
    box((.05, 16, .3), (sg * 1.885, -.2, -.25), STR, PB, bev=.02); [ball((.05, .15, .2), (sg * 1.84, -7.2 + .72 * i, .45), mat('#1b2b3c', .15), PB) for i in range(20)]
    w = add(mesh([(sg * 1.5, -2.6, 0), (sg * 13, 3.4, .9), (sg * 13, 5.0, .9), (sg * 1.5, 3.0, 0)], [(0, 1, 2, 3)], WH, False), (0, 0, -.9), par=PB); w.modifiers.new('s', 'SOLIDIFY').thickness = .34; w.modifiers['s'].offset = 0
    w = add(mesh([(sg * .6, 9.6, 0), (sg * 4.6, 11.9, .3), (sg * 4.6, 12.9, .3), (sg * .6, 12.2, 0)], [(0, 1, 2, 3)], WH, False), (0, 0, .5), par=PB); w.modifiers.new('s', 'SOLIDIFY').thickness = .2
w = add(mesh([(0, 7.9, 1.3), (0, 11.3, 6.2), (0, 13.0, 6.2), (0, 12.3, .9)], [(0, 1, 2, 3)], TEAL, False), par=PB); w.modifiers.new('s', 'SOLIDIFY').thickness = .26; w.modifiers['s'].offset = 0
for a in (-.98, -.34, .34, .98): q = ball((.34, .1, .27), (1.27 * math.sin(a), -11.0 + .3 * abs(a), 1.27 * math.cos(a)), mat('#16222f', .12), PB); q.rotation_euler = (Matrix.Rotation(a, 3, 'Y') @ Matrix.Rotation(-.95, 3, 'X')).to_euler()
FAN = []
for sg in (-1, 1):
    e = empty((sg * 5, -1.5, -2.0), PB); lathe([(.96, 1.1), (1.04, 1.5), (1.16, 1.2), (1.2, .2), (1.0, -1.5), (.6, -2.2), (0, -2.2)], (0, 0, 0), WH, e, (HP, 0, 0)); cyl(1.0, .1, (0, -.7, 0), mat('#23272e', .6), e, (HP, 0, 0), bev=0); box((.25, 2.2, .8), (0, .7, 1.25), WH, e, bev=.08)
    k = empty((0, -.95, 0), e); [box((.2, .04, .78), (.5 * math.sin(a), 0, .5 * math.cos(a)), mat('#8f99a5', .35, metal=.5), k, (0, a, .5), bev=.01) for a in [i * pi / 7 for i in range(14)]]; lathe([(.3, 0), (.2, .25), (0, .4)], (0, 0, 0), mat('#3a404a', .4), k, (HP, 0, 0)); FAN.append(k)
TYR = mat('#1a1b20', .9); MG = []; 
for sg in (-1, 1):
    e = empty((sg * 2.1, 1.2, -1.2), PB); cyl(.13, 1.9, (0, 0, -.8), mat('#aeb6bf', .3, metal=.6), e, bev=0)
    for x in (-.3, .3): q = empty((x, 0, -1.72), e); cyl(.58, .34, (0, 0, 0), TYR, q, (0, HP, 0), bev=.1); cyl(.28, .37, (0, 0, 0), mat('#c9ced6', .4, metal=.4), q, (0, HP, 0), bev=.02); MG.append(q)
NG = empty((0, -9.3, -1.0), PB); cyl(.1, 2.0, (0, 0, -1.), mat('#aeb6bf', .3, metal=.6), NG, bev=0)
for x in (-.2, .2): cyl(.45, .24, (x, 0, -2.05), TYR, NG, (0, HP, 0), bev=.07); cyl(.2, .26, (x, 0, -2.05), mat('#c9ced6', .4, metal=.4), NG, (0, HP, 0), bev=.01)
use('PUFF'); PFM = mat('#e9e2d2', .95); PUF = [ball(1, (0, 0, -50), PFM) for _ in range(34)]; SPK = [ball((.05, .05, .05), (0, 0, -50), mat('#ffb020', .4, 9)) for _ in range(40)]; RUB = [box((.3, .12, .2), (0, 0, -50), TYR, bev=.03) for _ in range(14)]
# ---------------------------------------------------------------- the old runway
use('TRACK'); box((500, 700, .2), (0, 0, -.12), mat('#7f9a4e', .95, noise=.14), bev=0); box((15, 420, .1), (0, 0, -.03), mat('#6e6f72', .9, noise=.08), bev=0); [box((.35, 5, .02), (0, -200 + 12 * i, .03), mat('#f2efe2', .8), bev=0) for i in range(34)]; [box((.25, 420, .02), (sg * 6.9, 0, .03), mat('#f2efe2', .8), bev=0) for sg in (-1, 1)]
TR = random.Random(7); 
for i in range(70):
    sg = TR.choice((-1, 1)); x, y, h = sg * TR.uniform(34, 90), TR.uniform(-190, 190), TR.uniform(3, 6); cyl(.35, h, (x, y, h / 2), '#6b4a2e', bev=0); ball((h * .55, h * .55, h * .6), (x, y, h * 1.15), mat(TR.choice(('#4f7a3a', '#5f8a42', '#41692f')), .95, noise=.1))
for y in (-34, -56): w = lathe([(7, 0), (6.6, 2.6), (5, 4.9), (2.6, 6.2), (0, 6.6)], (24, y, 0), mat('#8c9a8e', .7), sc=(1, 1.3, 1))
use('BASE'); SG = empty((3.2, -6, 0)); [cyl(.09, 2.6, (x, .06, 1.3), '#8a8f96', SG, bev=0) for x in (-1.5, 1.5)]; box((3.9, .12, 1.5), (0, 0, 2.5), mat('#2f4a6b', .7), SG, bev=.04); text('AIR FORCE', (0, -.08, 2.78), '#ffffff', .56, SG, font=FONT); text('RUNWAY', (0, -.08, 2.22), '#ffd92e', .56, SG, font=FONT)
WEED = empty((0, 0, .6)); [torus(.5 * (.7 + .3 * (i % 3) / 2), .022, (0, 0, 0), mat('#b08a4a', .95), WEED).__setattr__('rotation_euler', (i * .7, i * 1.3, i)) for i in range(12)]
# ---------------------------------------------------------------- race day
use('RACE')
for sg in (-1, 1):
    for i in range(44): box((.7, 2.4, .22), (sg * 7.9, -100 + 2.4 * i, .08), mat('#d23b2c' if i % 2 else '#f6f3ea', .7), bev=.03)
def arch(y, tx):
    e = empty((0, y, 0)); [cyl(.2, 6.4, (x, 0, 3.2), mat('#f6f3ea', .6), e, bev=0) for x in (-7.4, 7.4)]; box((15.2, .3, 1.9), (0, 0, 5.9), mat('#d23b2c', .7), e, bev=.05); text(tx, (0, -.18, 5.9), '#ffffff', 1.55, e, font=FONT); q = text(tx, (0, .18, 5.9), '#ffffff', 1.55, e, (HP, 0, pi), font=FONT); return e
ARCH = arch(-30, 'RACE DAY')
def car(col, n):
    e = empty(); box((1.7, 4.0, .55), (0, 0, .55), mat(col, .35), e, bev=.2); box((1.35, 1.9, .55), (0, .35, 1.0), mat('#1b2430', .15), e, bev=.2); box((1.3, 1.6, .12), (0, .35, 1.3), mat(col, .35), e, bev=.05); box((1.8, .35, .06), (0, 1.9, 1.15), mat(col, .35), e, bev=.02); [box((.06, .1, .35), (x, 1.9, .95), DARK, e, bev=0) for x in (-.6, .6)]
    [cyl(.38, .3, (x, y, .38), TYR, e, (0, HP, 0), bev=.06) for x in (-.82, .82) for y in (-1.25, 1.3)]; cyl(.42, .02, (0, -1.25, .83), '#ffffff', e, bev=0); text(n, (0, -1.25, .845), '#161b30', .6, e, (0, 0, 0), font=FONT); text(n, (0, .35, 1.37), '#ffffff', .9, e, (0, 0, pi), font=FONT); return e
CARS = [car(c, n) for c, n in (('#e0a526', '7'), ('#2f6fb8', '12'), ('#d23b2c', '3'), ('#3f8f5a', '28'), ('#e07a2c', '5'))]
use('CROWD'); CRW = []; QR = random.Random(21)
def crowd(n, pos):
    for i in range(n):
        kid = QR.random() < .25; c = Guy(SKINS[QR.randrange(6)], TOPS[QR.randrange(10)], QR.choice(('#3c4257', '#6a5a44', '#4a6a8a')), HAIRS[QR.randrange(6)], QR.choice(('short', 'short', 'bob', 'bun')), QR.uniform(.88, 1.15)); k = .68 if kid else QR.uniform(.95, 1.05); c.root.scale = (k,) * 3
        if QR.random() < .2: gspecs(c)
        elif not kid and QR.random() < .2: gtache(c, '#3b2418')
        x, y, rz = pos(i); CRW.append((c, x, y, rz, k))
crowd(16, lambda i: (-9.6 - 1.5 * (i % 4) + .4 * QR.random(), -22 + 1.7 * (i // 4) * 1.3 + .5 * QR.random(), HP))
crowd(9, lambda i: (-4.8 + 1.2 * i, -19.5 - .5 * (i % 2), pi))
for x, y, c in ((-15.5, -13, '#e07a2c'), (-15.5, -21, '#3c6ea8'), (-16, -29, '#d79a2c'), (14, -14, '#b8453c'), (14.5, -23, '#3f7d6b')): lathe([(2.1, 0), (1.95, 1.3), (0, 2.9)], (x, y, 0), mat(c, .9), n=6, sub=1)
for i in range(3): box((1.8, 2.6, .03), (-11.5 + 3.2 * i * 0, -12 + 3.4 * i, .02), mat(('#d23b2c', '#f2efe2', '#3c6ea8')[i], .95), bev=.01); box((.8, .5, .5), (-11.2, -12.6 + 3.4 * i, .27), mat('#f4f1e6', .6), bev=.06); box((.84, .54, .12), (-11.2, -12.6 + 3.4 * i, .55), mat('#2f6fb8', .6), bev=.04)
use('KIDS'); KID = []
def kid(skin, top, hair, style, bc):
    c = Guy(skin, top, '#4a6a8a', hair, style, .9); r = c.root; BM = mat(bc, .4); WL = []
    for y in (-.72, .5): w = empty((0, y, -.2), r); torus(.38, .05, (0, 0, 0), TYR, w).rotation_euler = (0, HP, 0); [tube([(0, 0, 0), (0, .36 * math.cos(a), .36 * math.sin(a))], .009, '#d7dbe0', w) for a in [i * pi / 4 for i in range(8)]]; WL.append(w)
    for a, b in (((0, .5, -.2), (0, .12, .28)), ((0, .12, .28), (0, -.55, .3)), ((0, -.55, .3), (0, -.1, -.22)), ((0, -.1, -.22), (0, .12, .36)), ((0, .5, -.2), (0, -.1, -.22)), ((0, -.72, -.2), (0, -.52, .55))): tube([a, b], .035, BM, r)
    tube([(-.3, -.4, .66), (-.1, -.52, .6), (.1, -.52, .6), (.3, -.4, .66)], .028, '#2b2f38', r); ball((.13, .2, .06), (0, .12, .38), '#2b2f38', r); H = dome(1, mat(bc, .4), c.head, (0, .02, .1)); H.scale = (.225, .225, .2); torus(.222, .018, (0, .02, .11), mat('#ffffff', .6), c.head); k = .72; r.scale = (k,) * 3; KID.append((c, WL, k))
kid('#efc8a0', '#d79a2c', '#8a5a30', 'short', '#d23b2c'); kid('#8d5a3c', '#3c6ea8', '#1a1512', 'short', '#3f8f5a'); kid('#f2cfae', '#c77a8c', '#d8a648', 'bob', '#2f6fb8')
def ride(i, t, x, y, sp, **k):
    c, WL, z = KID[i]; act(c, t, None, 40 + i, loc=(x, y, .58 * z), L=(-.25, -.42, .72), R=(.25, -.42, .72), **{**dict(e=.6, side=.05 * math.sin(t * sp + i), lean=.12), **k}); ph = t * sp + i * 1.7
    for w in WL: w.rotation_euler = (ph * 1.1, 0, 0)
    for j, (lg, ft) in enumerate(c.legs):
        sg = -1 if j == 0 else 1; a = ph + pi * j; hp = Vector((sg * .12, 0, .45)); fo = Vector((sg * .15, -.12 + .15 * math.cos(a), -.2 - .15 * math.sin(a))); kn = (hp + fo) / 2 + Vector((sg * .05, -.3, .08)); P = [hp.lerp(kn, q / 5) for q in range(6)] + [kn.lerp(fo, (q + 1) / 6) for q in range(6)]; P = [P[0]] + [(P[m - 1] + P[m] * 2 + P[m + 1]) / 4 for m in range(1, 11)] + [P[-1]]; set_tube(lg, P, (1.1, .75)); ft.location = fo + Vector((0, -.05, -.05))
use('CREW'); CAP2 = Guy(skin='#dfa67c', top='#f7f7f4', hair='#b9bcc0', style='short', fat=1.16); pcap(CAP2); gtache(CAP2, '#c9ccd0', 1.1); ptie(CAP2, 4)
YOU2 = Guy(skin='#f0c9a2', top='#f7f7f4', hair='#b5582a', fat=.92); q = pcap(YOU2, 1.22); q.location.z = .165; q.rotation_euler = (-.1, .1, 0); ptie(YOU2, 1); B2 = empty((.135, -.2, .98), YOU2.body); B2.rotation_euler = (-.05, .06, .25); box((.17, .014, .1), (0, 0, 0), mat('#ffd92e', .6), B2, bev=.008); text('DAY 1', (0, -.009, 0), '#161b30', .06, B2, font=FONT, ext=.001)
use('YOUNG'); YNG = Guy(skin='#f0c9a2', top='#5f7350', legs='#4c5c40', hair='#b5582a', fat=.88); box((.34, .24, .1), (.02, -.02, .22), mat('#4c5c40', .9), YNG.head, (0, .16, 0), bev=.04)
# ---------------------------------------------------------------- the van
use('ROAD'); box((400, 400, .2), (0, 0, -.12), mat('#8aa256', .95, noise=.14), bev=0); box((400, 7, .1), (0, 0, -.03), mat('#5d5e62', .9, noise=.06), bev=0); [box((3, .22, .02), (-120 + 7 * i, 0, .03), mat('#f2efe2', .8), bev=0) for i in range(36)]
for i in range(60):
    x, y, h = -110 + 3.7 * i, TR.uniform(12, 60), TR.uniform(3, 6); cyl(.35, h, (x, y, h / 2), '#6b4a2e', bev=0); ball((h * .55, h * .55, h * .6), (x, y, h * 1.15), mat(TR.choice(('#4f7a3a', '#5f8a42', '#41692f')), .95, noise=.1))
use('VAN'); VN = empty(); VC = mat('#e0a526', .45)   # front towards -x
box((3.5, 2.2, 2.35), (.95, 0, 1.75), VC, VN, bev=.18); box((1.5, 2.1, .95), (-1.45, 0, 1.05), VC, VN, bev=.16); box((1.2, 2.06, .1), (-1.15, 0, 2.82), VC, VN, bev=.04); [box((.1, .1, 1.35), (-1.72, y, 2.15), VC, VN, (0, .1, 0), bev=.03) for y in (-.97, .97)]; box((.1, 2.0, 1.3), (-.78, 0, 2.15), mat('#3a3326', .9), VN, bev=0)
[cyl(.46, .32, (x, y, .46), TYR, VN, (HP, 0, 0), bev=.08) for x in (-1.45, 1.75) for y in (-.95, .95)]; [cyl(.2, .34, (x, y, .46), mat('#d7dbe0', .4, metal=.4), VN, (HP, 0, 0), bev=.02) for x in (-1.45, 1.75) for y in (-.95, .95)]
[cyl(.2, .08, (-2.2, y, 1.15), mat('#fff6d8', .2, 1.), VN, (0, HP, 0)) for y in (-.72, .72)]; box((.1, 2.1, .2), (-2.22, 0, .68), mat('#c3ccd6', .3, metal=.5), VN, bev=.05); [box((.05, .9, .05), (-2.21, 0, 1.0 + .11 * i), DARK, VN, bev=0) for i in range(4)]
text('PLANE', (.95, -1.12, 2.3), '#161b30', .72, VN, font=FONT, ext=.01); text('REPAIRS', (.95, -1.12, 1.7), '#c22a1e', .62, VN, font=FONT, ext=.01)
MEC = [Guy('#dfa67c', '#3c6ea8', '#3c6ea8', '#3b2418', 'short', 1.15), Guy('#8d5a3c', '#3c6ea8', '#3c6ea8', '#1a1512', 'bald', 1.)]; gtache(MEC[0], '#3b2418', 1.2); [c.root.__setattr__('parent', VN) for c in MEC]; area((-4.5, -1.5, 3.2), (-1, 0, 2), 190, 1.5, '#fff0d8').parent = VN
# ---------------------------------------------------------------- helpers
def plane(x=0, y=0, z=0, pitch=0., roll=0., fan=0., nose=0.): PL.location = (x, y, z); PL.rotation_euler = (pitch, roll, 0); NG.rotation_euler = (-1.45 * nose, 0, 0); [k.__setattr__('rotation_euler', (0, fan, 0)) for k in FAN]
def puffs(t, t0, p, n=12, sz=1., a=0, sp=3., life=1.1):
    R = random.Random(int(t0 * 10)); u = t - t0
    for i in range(a, min(len(PUF), a + n)):
        an, v, d = R.uniform(0, 2 * pi), R.uniform(.5, 1), R.uniform(0, .2); q = (u - d) / life
        if 0 < q < 1: PUF[i].location = Vector(p) + Vector((math.cos(an) * v * sp * q, math.sin(an) * v * sp * q, .2 + 1.3 * q * v)); PUF[i].scale = (sz * v * math.sin(pi * q ** .6),) * 3
def sparks(t, p, back_=6.):
    for i, o in enumerate(SPK): u = (t * 2.3 + i * .137) % 1; R = random.Random(i); o.location = Vector(p) + Vector((R.uniform(-2.2, 2.2) * u, back_ * u * R.uniform(.4, 1), 2.2 * R.uniform(.3, 1) * 4 * u * (1 - u))); o.scale = (.15 * (1 - u) + .02,) * 3
def stand(c, t, sd, x, y, rz=0., k=1., **kw): act(c, t, None, sd, loc=(x, y, .44 * k), rz=rz, sit=False, **{**dict(e=.6, L=(-.33, -.12, .5), R=(.33, -.12, .5)), **kw})
def crew_in(t, cap={}, you={}):
    cap, you = dict(cap), dict(you); act(CAP, t, cap.pop('i', None), 3, **{**dict(loc=(-.6, .05, .1), rz=.1, e=.6, L=(-.25, -.45, .86), R=(.25, -.45, .86)), **cap}); act(YOU, t, you.pop('i', None), 7, **{**dict(loc=(.6, .05, .1), e=.35, L=(-.2, -.5, .84), R=(.2, -.5, .84)), **you})
def cheer(t, up=1., who=None, **k):
    for i, (c, x, y, rz, z) in enumerate(CRW):
        h = up * (.5 + .5 * math.sin(t * 9 + i * 1.9)); stand(c, t, 60 + i, x, y, rz, z, **{**dict(L=lerp(V(-.33, -.12, .5), V(-.38, -.15, 1.75), up * .6 + .4 * h), R=lerp(V(.33, -.12, .5), V(.38, -.15, 1.75), up * .6 + .4 * h), smile=1., mouth=dict(open=.5 * up, smile=1, wide=.15) if up else None, bob=.08 * h), **k})
def sky(e=1.1): world('#3f9fe8', '#d9f0fb', e)
SCR = dict(open=1., wide=.24, smile=-.4)
# ---------------------------------------------------------------- the rest of the story (line numbers = tl.json)
def p7a(t, l, d, u):   # pounds...
    day(.6); scene('CLIP'); PEN.location = (0, 0, -40); HL.off(); HR.off(); TXP.data.body = 'POUNDS'; TXP.data.align_x = 'LEFT'; TXP.location = (-.43, -.014, .1); k = W(7, 'pounds') - .15; CP.rotation_euler = (-.12, .04, 0); [o.__setattr__('hide_render', t > k) for o in SM]; SHAKE[0] = .012 * (1 - ss(t, k, k + .3)) if t > k else 0
    z = ss(t, k - .5, k + .15); pov((.03, lerp(-2.2, -1.15, z), .12), (.02, 0, lerp(.02, .1, z)), 32, -.03, t, f=6, dof=(0, 0, .1))
def p7b(t, l, d, u):   # ...kilos
    day(.5); scene('GAUGE', 'KILO'); blink_(t); pov((.0, lerp(-2.3, -1.55, ss(u)), .05), (0, 0, lerp(.1, -.02, u)), 31, .02, t, f=6, dof=(0, -.15, 0)); SHAKE[0] = .01 * (1 - ss(u, 0, .25)); ND.rotation_euler = (0, -1.27, 0)
def p7c(t, l, d, u):   # half full
    day(.6); scene('TANK'); h = lerp(.02, .8, ss(u, 0, .45)); LIQ.scale = (1, 1, h); LIQ.location.z = -.93 + h / 2 + .006 * math.sin(t * 9); pov((lerp(-.3, .1, u), lerp(-3.3, -2.9, u), .35), (0, 0, -.05), 30, 0, t, f=8)
def p8a(t, l, d, u):   # engines wind down
    sky(); scene('PLANE', 'OUT', 'SKYC'); plane(0, 0, 0, .0, .03 * math.sin(t), fan=-7 * (1 - (1 - min(1, l / 1.7)) ** 3)); [e.__setattr__('location', (e.location.x, e.location.y + 5 * l, e.location.z)) for e in CLD]
    pov((lerp(-8.6, -7.6, u), lerp(-10.5, -8.6, u), lerp(2.0, 2.3, u)), (-3.9, -1.5, 2.9), 27, -.05, t, f=22)
def p8b(t, l, d, u):   # screens off
    day(.5 * (1 - .8 * ss(u, .35, .4))); scene('GAUGE'); k = ss(u, .35, .4); blink_(t, k < .5); LB.inputs['Emission Strength'].default_value *= 1 - k
    for o in bpy.data.collections['GAUGE'].objects:
        if o.type == 'LIGHT' and o is not ALG: o.data.energy *= 1 - .9 * k
    ND.rotation_euler = (0, -1.27, 0); pov((.1, lerp(-2.7, -2.5, u), .1), (0, 0, .1), 29, .03, t, f=8, dof=(0, -.1, 0))
def capt(t, z, look_=(0, 0)): pov((-.6 + look_[0], lerp(-1.75, -1.2, z), 1.5 + look_[1]), (-.6, 0, 1.47), 29, 0, t, f=6, dof=(-.6, -.2, 1.5))
def p8c(t, l, d, u): day(); scene('COCKPIT', 'COCK_L'); blink_(t); capt(t, u * .4); crew_in(t, dict(rz=0, head=(.35 * math.sin(l * 6), .1, 0), look=(.9 * math.sin(l * 6), -.4), brow=(.6, .6), smile=-.6))
def p9(t, l, d, u):   # the captain loses it
    day(); scene('COCKPIT', 'COCK_L'); blink_(t); capt(t, .4 + .6 * ss(u)); SHAKE[0] = .008; crew_in(t, dict(i=9, rz=0, amp=1.9, pop=1.25, brow=(.7, .9), smile=-.5, e=1., L=(-.42, -.45, 1.2 + .05 * math.sin(t * 20)), R=(.42, -.45, 1.2 - .05 * math.sin(t * 20))))
WIN = dict(rz=.25, head=(1.15, .0, 0), look=(0, 0), e=.15)
def p10(t, l, d, u):   # you, staring out of the side window
    day(1.3); scene('COCKPIT', 'COCK_L', 'OUT'); blink_(t); pov((lerp(2.75, 2.5, u), -1.0, 1.55), (.55, 0, 1.45), 30, 0, t, f=7, dof=(.65, -.1, 1.5)); crew_in(t, dict(head=(.75, 0, 0), look=(.6, 0), brow=(.2, .9), smile=-.6), dict(WIN, brow=(.9, -.5), smile=-.1))
def p11(t, l, d, u): 
    day(1.3); scene('COCKPIT', 'COCK_L', 'OUT'); blink_(t); pov((lerp(2.2, 2.0, u), -.75, 1.56), (.62, 0, 1.5), 31, 0, t, f=6, dof=(.65, -.1, 1.5)); q = W(11, 'so') - .1; crew_in(t, dict(head=(.75, 0, 0), look=(.6, 0), brow=(.2, .9), smile=-.6), dict(WIN, i=11, amp=.7, brow=(.5, -.4), smile=.1, look=(.9 * ss(t, q + .5, q + .6), 0)))
def p12a(t, l, d, u):
    day(); scene('COCKPIT', 'COCK_L'); blink_(t); pov((0, lerp(-3.0, -2.75, u), 1.5), (0, 0, 1.28), 29, 0, t, f=8, dof=(0, -.2, 1.4)); crew_in(t, dict(rz=.25, head=(.5, 0, 0), look=(.5, 0), brow=(.0, 1.), mouth=dict(open=.35 + .3 * math.sin(t * 15), wide=.14), L=(-.25, -.45, .86), R=(.55, -.42, 1.15 + .05 * math.sin(t * 9))), dict(brow=(1., -.6), smile=-.2, head=(-.15, 0, 0), look=(-.6, 0)))
def p12b(t, l, d, u):   # flick flick flick
    day(.6); scene('BOOK', 'HANDS'); HL.off(); QM.hide_render = True; n = len(FLP)
    for i, e in enumerate(FLP): q = ss(u, .08 + .13 * (n - 1 - i), .08 + .13 * (n - 1 - i) + .2); e.rotation_euler = (0, 0, -2.9 * q); e.hide_render = q > .97; [c.__setattr__('hide_render', q > .97) for c in e.children]
    pov((.05, lerp(-2.7, -2.5, u), .05), (0, 0, 0), 30, .03, t, f=7, dof=(0, 0, 0)); f = (u * 7) % 1; HR.pose((lerp(.55, -.3, ss(f)), -.35 + .12 * math.sin(pi * f), -1.9), (1.0, .2, .5), (.3, .5, .7, .8), elbow=(.8, -1.3, -.6), k=2.2, thumb=.6)
def p12c(t, l, d, u):   # there isn't one
    day(.6); scene('BOOK', 'HANDS'); HL.off(); [(e.__setattr__('hide_render', True), [c.__setattr__('hide_render', True) for c in e.children]) for e in FLP]; q = W(12, 'isnt') - .1; QM.hide_render = t < q; QM.scale = (back(t, q, q + .25) + .01,) * 3 if t > q else (1, 1, 1)
    z = ss(u, 0, .6); pov((.1, lerp(-2.4, -1.45, z), lerp(-.05, -.32, z)), (.06, 0, lerp(-.1, -.38, z)), 31, .02, t, f=7, dof=(0, 0, -.4)); HR.pose((lerp(-.12, .1, ss(u, .1, .5)), -.42 - .02 * abs(math.sin(t * 8)), -1.25), (1.1, .1, .35), (.03, .9, 1., 1.), elbow=(.7, -1.2, -.5), k=1.9, thumb=.6)
def p12d(t, l, d, u):   # stupid enough to need it... sinks into the seat
    day(); scene('COCKPIT', 'COCK_L'); blink_(t); k = W(12, 'stupid') - .1; q = ss(t, k, k + 1.3); pov((.42, lerp(-2.1, -1.75, u), 1.5), (.42, 0, lerp(1.42, 1.33, q)), 28, 0, t, f=6, dof=(.6, -.2, 1.5)); crew_in(t, dict(rz=.1, head=(.1, .35, 0), look=(0, -.9), brow=(-.3, .9), smile=-.6), dict(bob=-.3 * q, head=(0, .12 * q, 0), look=(-.9 * ss(t, k - .3, k - .2), 0), brow=(1.2, -.8), smile=-.5, pop=1.15))
def p13a(t, l, d, u):   # idea
    day(); scene('COCKPIT', 'COCK_L'); blink_(t); k = .25; q = ss(l, k, k + .15); pov((.6, lerp(-1.6, -1.25, ss(u)), 1.55), (.6, 0, 1.5), 28, 0, t, f=6, dof=(.6, -.2, 1.5)); crew_in(t, {}, dict(look=(.5, .9) if q > .5 else (0, -.5), brow=(1.6 * q, 0), pop=1 + .2 * q, mouth=dict(open=.5 * q, smile=.6, wide=.13) if q > .3 else None, R=lerp(V(.2, -.5, .84), V(.38, -.42, 1.5), q)))
def p13b(t, l, d, u):   # the runway, back then
    sky(1.2); scene('TRACK', 'BASE', 'YOUNG', 'OUT'); WEED.location = (0, 0, -9); q = ss(u, .25, .35); stand(YNG, t, 9, .6, -7.5, .1, 1., smile=.8, brow=(.8, 0), R=lerp(V(.33, -.12, .5), V(.17, -.24, 1.52), q)); pov((lerp(1.0, 1.25, u), lerp(-14.2, -13.2, u), 1.9), (2.0, -6, 1.95), 27, 0, t, f=16, dof=(.8, -7.3, 1.5))
def p13c(t, l, d, u):   # completely empty
    sky(1.2); scene('TRACK', 'BASE', 'OUT'); SG.location = (6.5, 6, 0); WEED.location = (lerp(-5.5, 5, u), lerp(-12, -10, u), .55 + .35 * abs(math.sin(l * 4.2))); WEED.rotation_euler = (0, l * 5, .3); pov((-1, -18, lerp(1.7, 2.1, u)), (0, 0, 2.6), 28, 0, t, f=22)
def p14a(t, l, d, u):   # you're a genius
    day(1.1); scene('COCKPIT', 'COCK_L'); blink_(t, False); ALARM.data.energy = 0; pov((lerp(.28, .2, u), lerp(-1.5, -1.3, u), 1.5), (-.52, 0, 1.47), 29, 0, t, f=5, dof=(-.6, -.15, 1.5)); q = ss(u, .1, .5); crew_in(t, dict(rz=.5, head=(.28, 0, .12 * q), look=(.1, 0), brow=(1.3 * q, -.5), smile=1.3 * q, pop=1 + .18 * q, lid=0, L=lerp(V(-.25, -.45, .86), V(-.03, -.3, 1.05), q), R=lerp(V(.25, -.45, .86), V(.03, -.33, 1.1), q)))
def p14b(t, l, d, u): 
    day(1.1); scene('COCKPIT', 'COCK_L'); blink_(t, False); ALARM.data.energy = 0; pov((.6, lerp(-1.65, -1.3, u), 1.5), (.6, 0, 1.47), 28, 0, t, f=6, dof=(.6, -.2, 1.5)); crew_in(t, {}, dict(head=(-.15, -.12, -.08), lid=.5, brow=(.5, .3), smile=1.3, look=(-.3 if u < .6 else 0, 0), R=(.1, -.33, 1.0 + .03 * math.sin(t * 8)), L=(-.15, -.33, .92)))
def cars(t, y0, sp=16., rz=0): [(c.__setattr__('location', ((-4.2, 3.6, -.6, 4.4, -3.4)[i], y0 + 9 * i - (t * sp * (1 + .06 * i)), .0)), c.__setattr__('rotation_euler', (0, 0, rz + .05 * math.sin(t * 5 + i)))) for i, c in enumerate(CARS)]
def p15a(t, l, d, u):   # the view out of the front, coming in
    sky(1.2); scene('TRACK', 'OUT'); pov((0, lerp(95, 62, u), lerp(24, 15, u)), (0, -20, lerp(4, 2, u)), 24, .05 * math.sin(t * 1.4), t, f=22, hand=.05)
def p15b(t, l, d, u):   # oh. it's a racetrack
    sky(1.2); scene('TRACK', 'RACE', 'CROWD', 'KIDS', 'OUT'); ARCH.location.y = -14; cars(l, 2, 9, pi); cheer(t, .4); [ride(i, t, -2.6 + 2.6 * i, -30 - i, 6) for i in range(3)]; z = ss(u, 0, .3); pov((0, lerp(34, 12, z) - 3 * u, lerp(11, 6.5, z)), (0, -14, lerp(2, 4.2, z)), 24, .04 * math.sin(t * 2), t, f=22, hand=.06); SHAKE[0] = .03 * (1 - z)
def p15c(t, l, d, u):   # cars roar past on race day
    sky(1.2); scene('TRACK', 'RACE', 'CROWD', 'OUT'); ARCH.location.y = -6; cars(l, 2, 26); cheer(t, .8); pov((-1.4, -19, .9), (.3, -6, 2.3), 27, .03, t, f=22, hand=.03)
def p16a(t, l, d, u):   # families everywhere
    sky(1.2); scene('TRACK', 'RACE', 'CROWD', 'OUT'); [c.__setattr__('location', (0, 60, 0)) for c in CARS]; cheer(t, .0, smile=1.); [stand(c, t, 60 + i, x, y, .35 + .5 * (i % 3) / 2, z, smile=1., brow=(.5, 0), R=V(.38, -.15, 1.55 + .2 * math.sin(t * 9 + i)) if i % 3 == 0 else None, L=(-.33, -.12, .5)) for i, (c, x, y, rz, z) in enumerate(CRW[:16])]; pov((lerp(-7.6, -7.0, u), lerp(-26.5, -25.5, u), 1.5), (-11.2, -16, 1.35), 31, 0, t, f=18)
def p16b(t, l, d, u):   # kids on bikes, something very big and very quiet behind them
    sky(1.2); scene('TRACK', 'RACE', 'KIDS', 'PLANE', 'OUT'); ARCH.location.y = -75; [c.__setattr__('location', (0, 160, 0)) for c in CARS]; y = -20 - 2.0 * l; [ride(i, t, -1.25 + 1.2 * i, y + .8 * (i % 2), 7, smile=1.1, brow=(.7, 0), head=(.25 * math.sin(t * 2 + i * 2), 0, 0)) for i in range(3)]
    plane(0, lerp(52, -2, u), lerp(13, 3.2, u), -.05, .03 * math.sin(t * 1.3)); pov((.15, y - 4.0, .9), (-.05, y, 1.75), 26, 0, t, f=20, dof=(0, y, 1.1))
def p17a(t, l, d, u):   # you, screaming
    day(1.2); scene('COCKPIT', 'COCK_L'); blink_(t); SHAKE[0] = .012; pov((.6, lerp(-1.3, -1.05, u), 1.52), (.6, 0, 1.5), 28, .05, t, f=6, dof=(.6, -.2, 1.5)); crew_in(t, {}, dict(mouth=SCR, pop=1.35, brow=(1.5, -.8), e=1., L=(-.24, -.2, 1.48), R=(.24, -.2, 1.48), tremble=.006))
def p17b(t, l, d, u):   # the captain, screaming
    day(1.2); scene('COCKPIT', 'COCK_L'); blink_(t); SHAKE[0] = .012; capt(t, .5 + .5 * u); crew_in(t, dict(rz=0, mouth=SCR, pop=1.35, brow=(1.5, -.8), e=1., L=(-.24, -.5, .95), R=(.24, -.5, .95), tremble=.006))
def p17c(t, l, d, u):   # the kids look up... and pedal
    sky(1.2); scene('TRACK', 'RACE', 'KIDS', 'PLANE', 'OUT'); ARCH.location.y = -75; [c.__setattr__('location', (0, 160, 0)) for c in CARS]; k = W(17, 'start') - .1; q = ss(t, k - .9, k - .7); g = max(0, t - k); y = -24 - 2 * l - 5 * g * g * .5; SHAKE[0] = .015 * ss(t, k, k + .2)
    for i in range(3): ride(i, t, -1.25 + 1.2 * i, y + .8 * (i % 2) + .5 * g * (i == 1), 7 if t < k else 24, head=((2.3 if i < 2 else -2.3) * q * (1 - ss(t, k, k + .2)), -.3 * q * (t < k), 0), pop=1 + .4 * q, brow=(1.5 * q, -.7 * q), lean=.12 + .25 * ss(t, k, k + .3), mouth=SCR if t > k else None, smile=1 - 1.5 * q)
    plane(0, lerp(10, -1, u), lerp(2.6, .5, u), -.06, .02 * math.sin(t * 2)); c = y - 3.9 - .4 * u; pov((.4, c, .85), (-.05, y, 1.75), 25, .04, t, f=20, dof=(0, y, 1.1), hand=.03)
def p18a(t, l, d, u):   # smash
    sky(1.2); scene('TRACK', 'PLANE', 'PUFF', 'OUT'); h = W(18, 'smash') - .02; y = 8 - 20 * (t - h); z = max(0, 9 * (h - t)) if t < h else .5 * abs(math.sin((t - h) * 7)) * math.exp(-(t - h) * 3); plane(0, y, z, -.09 if t < h else lerp(-.09, 0, ss(t, h, h + .5))); SHAKE[0] = .22 * math.exp(-(t - h) * 4) if t > h else 0; [puffs(t, h + .02, (x, 8 - 2, .3), 12, 1.5, a, 4.5) for x, a in ((-2, 0), (2, 12))]; pov((-17, y - 13, .9), (0, y - 3.5, 4.4), 26, 0, t, f=22)
def p18b(t, l, d, u):   # tyres pop
    sky(1.2); scene('TRACK', 'PLANE', 'PUFF', 'OUT'); h = W(18, 'pop') - .05; plane(0, -20 * l + 20, 0, 0); y = 20 - 20 * l; q = ss(t, h, h + .06); SHAKE[0] = .05 + .15 * math.exp(-(t - h) * 6) * (t > h); MG[0].scale = MG[1].scale = (1 + .5 * q, 1 - .25 * q, 1 - .45 * q); [m.__setattr__('rotation_euler', (-l * 25 * (1 - q), 0, 0)) for m in MG]
    if t > h: puffs(t, h, (-2.1, y, .5), 14, .8, 0, 3., .7); [r.__setattr__('location', Vector((-2.1, y, .6)) + Vector((math.cos(i * 2.4) * 6 * (t - h), math.sin(i * 2.4) * 5 * (t - h), (5 + i % 4) * (t - h) - 9 * (t - h) ** 2))) for i, r in enumerate(RUB)]
    pov((-5.4, y + 4.2, 1.0), (-2.0, y, .95), 27, .05, t, f=18)
def p18c(t, l, d, u):   # the front wheel folds
    sky(1.2); scene('TRACK', 'PLANE', 'PUFF', 'OUT'); q = ss(u, .25, .6); y = -16 * l; pi_ = .2 * ss(u, .3, .75); plane(0, y, 0, pi_, nose=q); ny = y - 10.5; SHAKE[0] = .05 + .2 * (ss(u, .7, .75) - ss(u, .8, 1)); pov((-7.5, ny - 6.5, 1.3), (0, ny + .6, 2.0), 27, -.04, t, f=18)
    if u > .72: sparks(t, (0, ny - .5, .15))
def nose(u): return 24 * (1 - (1 - min(1, u / .62)) ** 2)
def p18d(t, l, d, u):   # sliding on its nose towards everyone, and it stops
    sky(1.2); scene('TRACK', 'PLANE', 'PUFF', 'CROWD', 'OUT'); y = 17.6 - nose(u) + 0; m = u < .6; plane(0, y, 0, .2, .0, nose=1); ny = y - 11; SHAKE[0] = .07 * (1 - ss(u, .3, .62))
    if m: sparks(t, (0, ny, .15)); puffs(t, t - .5, (0, ny + 2, .2), 12, 1.0, 0, 3.)
    for i, (c, x, yy, rz, z) in enumerate(CRW): stand(c, t, 60 + i, x + (0 if i < 16 else 1.5 * (1 if x > -.3 else -1)), yy, rz, z, pop=1.3, e=.2, brow=(1.3, -.5), smile=-.4)
    pov((lerp(2.6, 1.6, u), -25.5, lerp(2.5, 2.1, u)), (-.3, -12, 2.5), 24, 0, t, f=20, hand=.02)
def p19(t, l, d, u):   # everyone is fine
    sky(1.2); scene('TRACK', 'PLANE', 'CROWD', 'KIDS', 'OUT'); plane(0, -6.4, 0, .2, nose=1); k = ss(u, .25, .4)
    for i, (c, x, yy, rz, z) in enumerate(CRW[16:]): h = .5 + .5 * math.sin(t * 9 + i * 1.9); stand(c, t, 76 + i, -5.2 + 1.3 * i, -21.0 + .5 * (i % 2), .12 * (4 - i) * .3, z, smile=1.1, brow=(.6, 0), L=lerp(V(-.33, -.12, .5), V(-.38, -.15, 1.75), k * (.6 + .4 * h)), R=lerp(V(.33, -.12, .5), V(.38, -.15, 1.75), k * (.6 + .4 * h)), mouth=dict(open=.5, smile=1, wide=.15) if k > .5 else None, bob=.08 * h * k)
    for c, x, yy, rz, z in CRW[:16]: stand(c, t, 60, x - 30, yy, rz, z)
    [ride(i, 0, -1.8 + 1.9 * i, -22.6, 0, smile=1., e=.3, side=0) for i in range(3)]; pov((lerp(.6, 0, u), lerp(-27.2, -28.0, u), 1.9), (0, -18, 2.3), 26, 0, t, f=20)
def p20a(t, l, d, u):   # the repair van sets off
    sky(1.2); scene('ROAD', 'VAN', 'OUT'); x = 10 - 7 * l; VN.location = (x, -.8, .03 * abs(math.sin(t * 13))); [act(c, t, None, 90 + i, loc=(-1.1, (-.45, .45)[i], 1.06), rz=-HP, e=.6, smile=.6) for i, c in enumerate(MEC)]; pov((x - 2.6 + 1.2 * u, -9.5, 1.8), (x + .3, 0, 1.7), 27, 0, t, f=20)
def p20b(t, l, d, u):   # two very confident mechanics
    sky(1.2); scene('ROAD', 'VAN', 'OUT'); x = 20 - 9 * l; VN.location = (x, -.8, .025 * abs(math.sin(t * 15))); [act(c, t, None, 90 + i, loc=(-1.1, (-.45, .45)[i], 1.06), rz=-HP, e=1., smile=1., head=(.15 * math.sin(t * 6 + i), .12 * math.sin(t * 12), 0), L=(-.2, -.4, .8), R=(.2, -.4, .8)) for i, c in enumerate(MEC)]; pov((x - 5.2, -1.2, 2.2), (x - 1, -.8, 2.05), 29, 0, t, f=14, dof=(x - 1.2, -.8, 2.3))
def p21a(t, l, d, u):   # it stops
    sky(1.2); scene('ROAD', 'VAN', 'OUT'); k = .55; x = 3.0 * (1 - min(1, l / k)) ** 2; VN.location = (x, -.8, 0); VN.rotation_euler = (0, -.05 * math.exp(-max(0, l - k) * 5) * math.cos(max(0, l - k) * 14) * (l > k * .6), 0); q = ss(l, k + .05, k + .3)
    [act(c, t, None, 90 + i, loc=(-1.1, (-.45, .45)[i], 1.06), rz=-HP, e=.15, smile=-.5 * (l > k), brow=(.9, -.3), head=((-.8, .8)[i] * q, 0, 0), look=((-.6, .6)[i] * q, 0), L=(-.2, -.4, .8), R=(.2, -.4, .8)) for i, c in enumerate(MEC)]; pov((-5.4, -1.1, 2.25), (-1, -.8, 2.1), 29, 0, t, f=14, dof=(-1.2, -.8, 2.3))
def p21b(t, l, d, u):   # E
    day(.5); scene('GAUGE'); blink_(t); ND.rotation_euler = (0, -1.27, 0); pov((-.1, lerp(-2.0, -1.5, u), .05), (-.1, 0, .05), 30, 0, t, f=7, dof=(0, -.1, 0))
def p22(t, l, d, u):   # the captain slowly turns round
    sky(1.2); scene('TRACK', 'PLANE', 'CREW', 'OUT'); plane(6.0, 5, 0, .2, nose=1); q = ss(t, W(22, 'slowly') - .2, W(22, 'looks') + .1); z = ss(u, .55, 1); a = ss(u, .78, .82)
    stand(CAP2, t, 3, -.48, -17, 0, 1., e=.12, head=(1.15 * q, 0, 0), look=(.5 * q, 0), brow=(.1 - .5 * q, 1.2 * q), smile=-.7, L=(-.3, -.1, .55), R=(.3, -.1, .55)); stand(YOU2, t, 7, .5, -17, 0, .97, e=.1, head=(0, 0, 0), look=(-.95 * (q > .9) * (1 - a), 0), brow=(1.1 * q, -.8 * q), smile=-.2, pop=1 + .2 * q); pov((.02, lerp(-20.3, -19.2, z), 1.85), (.02, -17, lerp(1.72, 1.85, z)), 29, 0, t, f=9, dof=(0, -17.2, 1.9))
w = lambda i, x, k=0: W(i, x, k) - .06
CUT = [(A(i), globals()[f's{i}']) for i in range(7)] + [(A(7), p7a), (w(7, 'and'), p7b), (w(7, 'so'), p7c), (A(8), p8a), (w(8, 'all'), p8b), (w(8, 'and'), p8c), (A(9), p9), (A(10), p10), (A(11), p11), (A(12), p12a), (w(12, 'page') - .25, p12b), (w(12, 'except'), p12c), (w(12, 'because'), p12d), (A(13), p13a), (w(13, 'old') - .2, p13b), (w(13, 'and'), p13c), (A(14), p14a), (w(14, 'looking') + .35, p14b),
    (A(15), p15a), (w(15, 'and'), p15b), (w(15, 'and', 1), p15c), (A(16), p16a), (w(16, 'and', 2), p16b), (A(17), p17a), (w(17, 'the'), p17b), (w(17, 'the', 1), p17c), (A(18), p18a), (w(18, 'the', 1), p18b), (w(18, 'the', 2), p18c), (w(18, 'and', 1), p18d), (A(19), p19), (A(20), p20a), (w(20, 'to'), p20b), (A(21), p21a), (w(21, 'fing'), p21b), (A(22), p22)]
END = E(22); SUB = [W(2, "you're"), W(6, 'until')]; RESET = freeze()
exec('def frame(f):' + open(os.path.join(HERE, 'film.py')).read().split('def frame(f):')[1].split("if __name__")[0])
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = [c[0] for c in CUT] + [END]
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',') if x] if m[0] in '0123456789' else [int(lerp(a, b, k) * FPS) for a, b in list(zip(pts, pts[1:]))[7:] for k in (.3, .8)]
    if m.startswith('cuts'): fs = fs[int(m[4:] or 0)::4] if len(m) > 4 else fs
    for f in fs: frame(f)
    print('N', N, len(list(fs)))
