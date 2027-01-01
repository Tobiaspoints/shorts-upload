"""First Day Gone Wrong: the pub where it's still 1999. usage: film.py <timeline.json> <outdir> <mode: cuts|all|k:n|1,2,3> [scale%] [samples]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); BK_ = os.path.join(HERE, '..', 'baker'); __file__ = os.path.join(BK_, 'base.py')
exec(open(__file__).read().split('# ---------------------------------------------------------------- night outside')[0].replace("'#f0b48c'", "'#f0c9a2'").replace('#f4efe4', '#2f7f78').replace("mat('#ffffff', .95)", "mat('#24635d', .95)"))
import numpy as np
_e = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'env.npy'); ENV = np.load(_e) if os.path.exists(_e) else None
NZ = lambda t, sd, f=1.: mn.noise(Vector((t * f + sd * 3.7, sd * 7.31, sd * 1.93 + .5))) * 1.4
_f = open(os.path.join(BK_, 'film.py')).read(); exec(_f[_f.index('DART ='):_f.index('# ------------------------------------------------------------ props')])
FONT = os.path.join(HERE, '..', 'fonts', 'title.ttf'); exec(open(os.path.join(HERE, '..', 'plane', 'guy.py')).read())
HP = pi / 2; WOOD, DWOOD = mat('#8a5230', .5, noise=.14), mat('#4f2d1c', .5, noise=.12); GOLD = mat('#d9a441', .3, metal=.8); CREAM = mat('#ecd9ae', .85); GRN = mat('#2f5d4a', .6)
AMB, FOAM, GLS = mat('#e88a0a', .2, .35), mat('#fff6df', .9), mat('#e9f6ff', .05, glass=.07); INKB = '#1c2233'
def pint(loc=(0, 0, 0), par=None, full=1., k=1.):
    e = empty(loc, par); e.scale = (k,) * 3; h = .19 * full
    lathe([(0, .012), (.04, .012), (.043, .06), (.05, .012 + h * .7), (.053, .012 + h)], (0, 0, 0), AMB, e, n=24); cyl(.054, .028, (0, 0, .026 + h), FOAM, e, bev=.008); lathe([(.045, 0), (.05, .1), (.062, .17), (.06, .24)], (0, 0, 0), GLS, e, n=24); return e
# ---------------------------------------------------------------- the room: bar on the left (x=-5), Keith's corner on the right (x=1.6)
use('PUB'); box((16, 9, .1), (-2.5, -1.2, -.05), mat('#9c2530', .95, noise=.1), bev=0)
v, f, v2, f2 = [], [], [], []
for i in range(38):
    for j in range(21):
        x, y = -10.3 + .42 * i, -5.5 + .42 * j; q = .15 if (i + j) % 2 else .06; V_, F_ = (v, f) if (i + j) % 2 else (v2, f2); n = len(V_); V_ += [(x - q, y, .003), (x, y - q, .003), (x + q, y, .003), (x, y + q, .003)]; F_.append((n, n + 1, n + 2, n + 3))
        if (i + j) % 2: q = .07; n = len(v2); v2 += [(x - q, y, .005), (x, y - q, .005), (x + q, y, .005), (x, y + q, .005)]; f2.append((n, n + 1, n + 2, n + 3))
add(mesh(v, f, mat('#d9a032', .95), False)); add(mesh(v2, f2, mat('#2c4a7c', .95), False))
box((16, .1, 2.2), (-2.5, 2.75, 2.2), CREAM, bev=0); box((16, .14, 1.15), (-2.5, 2.72, .57), GRN, bev=0); box((16, .2, .09), (-2.5, 2.66, 1.17), DWOOD, bev=.02); [box((.05, .03, .95), (-10 + .5 * i, 2.64, .55), mat('#264c3c', .6), bev=.01) for i in range(31)]
box((.1, 9, 2.2), (3.75, -1.2, 2.2), CREAM, bev=0); box((.14, 9, 1.15), (3.72, -1.2, .57), GRN, bev=0); box((.2, 9, .09), (3.66, -1.2, 1.17), DWOOD, bev=.02)
box((16, 9, .1), (-2.5, -1.2, 3.35), mat('#e3cfa0', .9), bev=0); [box((.24, 9, .2), (x, -1.2, 3.22), DWOOD, bev=.03) for x in (-8.5, -6.2, -3.9, -1.6, .7, 3.0)]
# decorations nobody is allowed to take down
TC = ('#e8402f', '#ffd24a', '#3fa66a', '#4a8fe0')
for j, (a, b) in enumerate(((-3.3, -.9), (-.9, 1.5), (1.5, 3.6))): P = [(lerp(a, b, k / 14), 2.6, 2.98 - .28 * math.sin(pi * k / 14)) for k in range(15)]; tube(P, .035, mat(TC[j], .35, .15, metal=.5)); [ball(.035, (p[0], 2.56, p[2] - .05), mat(TC[(j + k) % 4], .3, .9)) for k, p in enumerate(P) if k % 3 == 1]
def frame_(x, z, w, h, col): box((w, .05, h), (x, 2.66, z), GOLD, bev=.015); box((w - .09, .03, h - .09), (x, 2.63, z), mat(col, .7), bev=0)
frame_(-.55, 1.95, .62, .5, '#6a8fa0'); ball((.14, .01, .07), (-.55, 2.61, 1.9), '#3b2b22'); box((.02, .01, .2), (-.5, 2.61, 1.98), '#f0e6c8', bev=0); frame_(.35, 2.0, .42, .55, '#7d9a5a'); ball((.09, .01, .13), (.35, 2.61, 1.98), '#a8642e')
CAL = empty((1.18, 2.62, 1.98)); box((.46, .02, .6), (0, 0, 0), mat('#f6eed2', .9), CAL, bev=.004); box((.46, .024, .24), (0, 0, .18), mat('#c22a1e', .8), CAL, bev=.004); text('1999', (0, -.018, .18), '#ffffff', .18, CAL, font=FONT, ext=.002); [box((.045, .004, .035), (-.165 + .055 * i, -.012, .0 - .06 * j), mat('#7d7768', .9), CAL, bev=0) for i in range(7) for j in range(4)]
tube([(.13 + .034 * math.cos(a), -.018, -.18 + .03 * math.sin(a)) for a in [k * pi / 8 for k in range(17)]], .006, '#c22a1e', CAL)
# Keith's corner
for x in (.55, 1.6): box((1.1, .6, .12), (x + .1, 2.2, .44), mat('#8d2a35', .7, noise=.08), bev=.05); box((1.1, .16, .7), (x + .1, 2.52, .84), mat('#8d2a35', .7, noise=.08), bev=.06); [ball(.02, (x + .1 + .27 * (k - 1.5), 2.43, .9), GOLD) for k in range(4)]
box((2.2, .55, .38), (1.15, 2.22, .19), DWOOD, bev=.02)
def table(x, y, r=.46): cyl(r, .05, (x, y, .74), WOOD, bev=.015); cyl(.045, .7, (x, y, .36), mat('#23232a', .4), bev=0); cyl(.24, .04, (x, y, .03), mat('#23232a', .4), bev=.01)
def stool(x, y): cyl(.19, .09, (x, y, .45), mat('#8d2a35', .7), bev=.03); cyl(.17, .03, (x, y, .4), WOOD, bev=.01); [cyl(.02, .42, (x + .11 * math.cos(a), y + .11 * math.sin(a), .2), DWOOD, rot=(.18 * math.sin(a), -.18 * math.cos(a), 0), bev=0) for a in (.8, 2.9, 5)]
table(1.6, 1.25); table(-1.3, .3); table(-.2, 2.0, .36); [stool(*p) for p in ((-1.95, .55), (-.7, .75), (-.95, 2.0))]; cyl(.07, .012, (1.45, 1.1, .772), mat('#3a6ea8', .9), bev=.003)
KP = pint((1.82, 1.1, .775), full=.75)
# telly, still on its 1999 bracket
TV = empty((2.95, 2.15, 2.5)); TV.rotation_euler = (.22, 0, -.42); box((1.0, .7, .78), (0, .2, 0), mat('#3a3b42', .5), TV, bev=.06); box((1.04, .1, .82), (0, -.15, 0), mat('#2b2c33', .45), TV, bev=.04); box((.1, .6, .1), (.1, .6, .25), mat('#23232a', .4), TV)
SCR0 = ball((.43, .05, .32), (0, -.18, .02), mat('#1c2a2c', .12), TV); SCR1 = box((.86, .03, .62), (0, -.215, .02), mat('#1430b8', .4, 1.5), TV, bev=.02); TXT = [text('HAPPY NEW YEAR', (0, -.24, .2), mat('#ffffff', .5, 3), .095, TV, font=FONT, ext=.003), text('2027', (0, -.24, -.07), mat('#ffe22e', .5, 4), .36, TV, font=FONT, ext=.004)]
FWK = []; FR = random.Random(3)
for i in range(3): cx, cz = ((-.3, .17), (.32, .12), (-.33, -.2))[i]; FWK += [tube([(cx + .03 * math.cos(a), -.236, cz + .03 * math.sin(a)), (cx + .09 * math.cos(a), -.236, cz + .09 * math.sin(a))], .005, mat(('#ff5a7a', '#7dffb0', '#ffb04a')[i], .5, 4), TV) for a in [k * pi / 4 for k in range(8)]]
TVL = area((2.7, 1.5, 2.35), (1.3, -.6, .9), 0, .8, '#7f9dff')
# fruit machine on the right wall, side on to us
FM = empty((3.28, .15, 0)); FM.rotation_euler = (0, 0, -HP); box((.8, .6, 1.0), (0, 0, .5), mat('#b3202c', .35), FM, bev=.05); box((.8, .52, .86), (0, .04, 1.4), mat('#b3202c', .35), FM, bev=.06); box((.9, .56, .3), (0, .03, 1.95), mat('#ffd24a', .4, .7), FM, bev=.1); text('LUCKY', (0, -.27, 1.95), '#b3202c', .2, FM, font=FONT, ext=.006)
box((.68, .06, .42), (0, -.21, 1.42), mat('#1b1b22', .4), FM, bev=.02); box((.74, .24, .08), (0, -.33, 1.03), mat('#d8dce2', .25, metal=.7), FM, (.35, 0, 0), bev=.02); RL, RT = [], []
for i in range(4): x = -.24 + .16 * i; RL.append(box((.145, .05, .33), (x, -.225, 1.42), mat('#fdf8ea', .5, .35), FM, bev=.02)); RT.append(text('7', (x, -.256, 1.42), mat('#d01f2b', .5, .3), .2, FM, font=FONT, ext=.002))
BTN = [ball((.045, .035, .03), (-.24 + .16 * i, -.36, 1.08), mat(('#ff4a3a', '#ffe22e', '#4ad06a', '#4aa0ff')[i], .3, 1.5), FM) for i in range(4)]; BUL = [ball(.022, (sg * .37, -.24, 1.1 + .1 * i), mat('#fff0b0', .4, 2.5), FM) for sg in (-1, 1) for i in range(7)]; box((.5, .05, .16), (0, -.31, .45), mat('#1b1b22', .4), FM, bev=.02); FML = area((2.6, .1, 1.6), (3.2, .15, 1.3), 9, .5, '#ffd080')
# the bar
box((5.4, .6, 1.12), (-5, .9, .56), DWOOD, bev=.02); [box((.72, .05, .8), (-7.1 + .84 * i, .59, .55), WOOD, bev=.03) for i in range(6)]; box((5.7, .82, .09), (-5, .88, 1.16), WOOD, bev=.03); tube([(-7.6, .42, .2), (-2.4, .42, .2)], .03, GOLD)
def pump(x, col, n): e = empty((x, .98, 1.2)); cyl(.055, .3, (0, 0, .13), GOLD, e, bev=.02); cyl(.02, .36, (0, .02, .42), mat('#1d1d22', .3), e, r2=.032); ball((.035, .035, .045), (0, .02, .6), mat('#1d1d22', .3), e); box((.15, .03, .17), (0, -.06, .33), mat(col, .5), e, bev=.04); text(n, (0, -.08, .33), '#ffffff', .055, e, font=FONT, ext=.002); tube([(0, -.04, .22), (0, -.13, .2), (0, -.14, .1)], .014, GOLD, e)
[pump(*p) for p in ((-6.35, '#b3202c', 'BEST'), (-6.1, '#2f5d4a', 'MILD'), (-3.75, '#2c4a7c', 'LAGER'))]; box((5.4, .4, .9), (-5, 2.45, .45), DWOOD, bev=.02); BR = random.Random(9)
for z in (1.25, 1.75): box((5.4, .28, .05), (-5, 2.5, z - .03), WOOD, bev=.01)
for z, a, b in ((1.25, -7.5, -2.5), (1.75, -7.5, -5.9), (1.75, -4.05, -2.5), (.92, -7.5, -2.5)):
    x = a
    while x < b: h = BR.uniform(.19, .27); c = BR.choice(('#3f7d4b', '#8a4a1e', '#c9a24a', '#e6ecef', '#7a1f2b', '#2c4a7c')); lathe([(0, 0), (.042, .005), (.043, h * .6), (.017, h * .78), (.016, h), (0, h)], (x, 2.45, z), mat(c, .12), n=16, sub=3); box((.05, .01, .07), (x, 2.405, z + h * .3), mat('#f4ead0', .8), bev=0); x += BR.uniform(.11, .19)
def board(x, rows):
    e = empty((x, 2.38, 2.35)); box((1.75, .06, 1.0), (0, 0, 0), DWOOD, e, bev=.03); box((1.62, .03, .87), (0, -.03, 0), mat('#20302b', .9), e, bev=0); [text(a, (px, -.055, z), c, k, e, font=FONT, ext=.002) for a, px, z, c, k in rows]
board(-5, (('PIE OF THE DAY', 0, .22, '#f6f2e4', .19), ('PIE', 0, -.13, '#ffe22e', .36))); board(-7.05, (('PINT', -.36, .2, '#f6f2e4', .25), ('£7.00', .38, .2, '#ffe22e', .27), ('KEITH', -.36, -.2, '#f6f2e4', .22), ('£1.80', .38, -.2, '#ffe22e', .24)))
P2 = [pint((x, y, 1.205)) for x, y in ((-4.35, .75), (-5.75, .72))]
# warm pub light
use('LIT')
for x, y in ((-5, -.1), (1.5, .5), (-1.7, -.3)): cyl(.16, .2, (x, y, 2.72), mat('#2f7f58', .4), r2=.05, bev=0); ball(.07, (x, y, 2.62), mat('#ffe2a0', .4, 8)); cyl(.01, .5, (x, y, 3.0), '#222222', bev=0)
area((-5, -2.2, 2.9), (-5, 1.2, 1.5), 150, 1.8, '#ffeed6'); area((1.2, -1.9, 2.9), (1.7, 1.6, 1.1), 150, 1.8, '#ffeed4'); area((-2, -3.5, 2.8), (-2, 0, .8), 110, 2.4, '#fff0dc'); area((-3.1, -2.4, 1.7), (-4.9, 1.5, 1.5), 30, 1.5, '#a9c8ff'); area((3.2, -2.6, 1.6), (1.6, 1.7, 1.3), 30, 1.5, '#a9c8ff'); area((-5, 2.2, 3.1), (-5, 1.4, 1.5), 30, 1.2, '#ffcf8a'); area((1.6, 2.5, 3.1), (1.6, 1.5, 1.2), 25, 1., '#ffcf8a')
# ---------------------------------------------------------------- people
def mk(n, **k): use(n); return Guy(**k)
YOU = mk('YOU', skin='#f0c9a2', top='#2f7f78', hair='#b5582a', fat=.92); q = lathe([(.262, .5), (.27, .68), (.268, .84), (.25, .93)], (0, 0, 0), mat('#23262e', .9), YOU.body, sc=(1.06, .74, 1)); BDG = empty((.135, -.205, 1.0), YOU.body); BDG.rotation_euler = (-.05, .06, .25); box((.17, .014, .1), (0, 0, 0), mat('#ffd92e', .6), BDG, bev=.008); text('DAY 1', (0, -.009, 0), '#161b30', .06, BDG, font=FONT, ext=.001); SW = [ball((.011, .008, .018), (0, 0, 0), mat('#bfe8ff', .05, .25), YOU.head) for _ in range(3)]
BOSS = mk('BOSS', skin='#e9b893', top='#8a2f6b', hair='#2b1d16', fat=1.12)
gtache(BOSS, '#2b1d16', 1.05); [tube([(x * .12, -.11, BOSS.nz), (x * .03, -.15, BOSS.nz - .08)], .024, mat('#a64a86', .9), BOSS.body) for x in (-1, 1)]
def hat(c, tip=.34): cyl(.1, tip, (0, .02, .2 + tip / 2), mat('#4a3fb0', .5), c.head, r2=.004, bev=0); ball(.035, (0, .02, .2 + tip), mat('#ffe22e', .8), c.head); [ball(.02, (.1 * (1 - z / tip) * math.sin(a), .02 - .1 * (1 - z / tip) * math.cos(a), .2 + z), mat('#ffe22e', .6), c.head) for z, a in ((.05, -.5), (.08, .5), (.15, -.1), (.2, .4), (.05, 1.3))]
def shell(c):   # his lovely shell suit
    f = c.fat; lathe([(.3 * f, .7), (.318 * f, .84), (.322 * f, .97), (.308, 1.06)], (0, 0, 0), mat('#e84a8a', .4), c.body, sc=(1, .67, 1)); box((.02, .02, .55), (0, -.207 * f, .8), mat('#ffe22e', .5), c.body, (-.05, 0, 0), bev=.005); torus(.1, .035, (0, 0, c.nz - .02), mat('#1f9e9a', .45), c.body)
KEITH = mk('KEITH', skin='#e3a580', top='#1f9e9a', legs='#1f9e9a', hair='#b9b6b0', fat=1.14, shoe='#f4f4f4'); shell(KEITH); hat(KEITH); gtache(KEITH, '#a9a6a0', 1.15); PL = box((.1, .012, .032), (.09, -.172, .175), mat('#f3cfa8', .9), KEITH.head, (-.45, .5, .4), bev=.006)
KY = mk('KEITHY', skin='#e9b18c', top='#1f9e9a', legs='#1f9e9a', hair='#5a3320', fat=1.0, shoe='#f4f4f4'); shell(KY); hat(KY); gtache(KY, '#4a2a1a', 1.1)
STAR = [lathe([(0, -.05), (.03, 0), (0, .05)], (0, 0, 0), mat('#ffe22e', .4, 2), KY.head, n=4, sub=1) for _ in range(5)]
DOC = mk('DOC', skin='#9a6242', top='#f4f6f8', hair='#1a1512', fat=1.); gspecs(DOC); tube([(-.1, -.1, DOC.nz - .02), (-.11, -.205, 1.0), (0, -.225, .86), (.11, -.205, 1.0), (.1, -.1, DOC.nz - .02)], .014, mat('#2b2f38', .4), DOC.body); cyl(.035, .02, (0, -.23, .83), mat('#c9ced6', .3, metal=.7), DOC.body, (HP, 0, 0), bev=.004)
REG = []
for i, (sk, tp, hr, st, ft, x) in enumerate((('#efc8a0', '#c9743a', '#c9c6c0', 'short', 1.15, 'tache'), ('#8d5a3c', '#5f8a45', '#1a1512', 'bob', .95, ''), ('#f2cfae', '#3c6ea8', '#d8a648', 'short', 1.2, ''), ('#e3b288', '#d79a2c', '#8a5a30', 'bun', .9, 'specs'), ('#6e4630', '#6a5a9c', '#3a3a3a', 'short', 1.05, 'specs'), ('#efc8a0', '#4a4f5c', '#e8e4dc', 'short', 1.0, 'tache'))):
    c = mk(f'R{i}', skin=sk, top=tp, hair=hr, style=st, fat=ft); REG.append(c); [gtache(c, hr, 1.1) if x == 'tache' else gspecs(c) if x else None]
WB = mk('WATCH', skin='#c98a62', top='#e9ecef', hair='#1a1512', fat=.95); WT = empty((0, 0, .035), WB.hands[1]); cyl(.062, .05, (0, 0, 0), mat('#15171c', .3), WT, bev=.008); [box((.07, .012, .055), (0, sg * .066, 0), mat('#7dffb0', .4, 4), WT, bev=.008) for sg in (-1, 1)]; [box((.012, .07, .055), (sg * .066, 0, 0), mat('#7dffb0', .4, 4), WT, bev=.008) for sg in (-1, 1)]
RP = [pint((0, -.045, -.15), c.hands[1]) for c in REG[:5]]; 
use('CARD'); CM = empty((-4.9, .72, 1.28)); CM.rotation_euler = (-.7, 0, 0); box((.13, .04, .2), (0, 0, 0), mat('#2b2f38', .4), CM, bev=.015); box((.1, .01, .06), (0, -.022, .05), mat('#7dffb0', .4, 3), CM, bev=.004)
# ---------------------------------------------------------------- things
use('PAPER'); PP = empty(); [(box((.44, .008, .62), (x * .22, 0, 0), mat('#efe9d6', .95), PP, (0, 0, x * .12), bev=0), [box((.34, .004, .012), (x * .22, -.012 + .02 * 0, .02 - .045 * i), mat('#8e897c', .9), PP, (0, 0, x * .12), bev=0) for i in range(7)]) for x in (-1, 1)]
text('DAILY NEWS', (0, -.05, .25), INKB, .1, PP, font=FONT, ext=.001); text('IT IS DEFINITELY', (0, -.05, .165), INKB, .068, PP, font=FONT, ext=.001); text('1999', (0, -.05, .065), '#c22a1e', .155, PP, font=FONT, ext=.001)
use('PHONE'); PH = empty(); box((.16, .018, .32), (0, 0, 0), mat('#15171c', .25), PH, bev=.02); PS = box((.142, .006, .295), (0, -.008, 0), mat('#123a6a', .3, 1.2), PH, bev=.006); text('MUM', (0, -.013, .07), mat('#ffffff', .5, 3), .065, PH, font=FONT, ext=.001); ball((.035, .004, .035), (0, -.013, -.01), mat('#ff9ac0', .5, 1.5), PH); [ball((.022, .004, .022), (x * .038, -.013, -.1), mat(c, .5, 3), PH) for x, c in ((-1, '#ff4a3a'), (1, '#4ad06a'))]; PHL = area((0, -.3, 0), (0, -1, 0), 2, .3, '#9ac4ff'); PHL.parent = PH
use('GLASSCU'); BP = pint((-1.3, -.0, .775), k=1.9); DRP = [ball((.012, .012, .018), (0, 0, -9), AMB) for _ in range(26)]
use('REMOTE'); RM = empty((-.7, .72, .512)); box((.07, .2, .035), (0, 0, 0), mat('#1d1f26', .4), RM, bev=.01); [ball((.011, .011, .008), (-.018 + .018 * i, -.05 + .035 * j, .018), mat('#ff4a3a' if j == 3 and i == 0 else '#c9ced6', .4, .5), RM) for i in range(3) for j in range(4)]
use('GRAVE'); box((30, 30, .1), (0, 8, -.05), mat('#5d7a45', .95, noise=.2), bev=0); GS = empty((0, 0, 0)); box((1.2, .24, 1.1), (0, 0, .55), mat('#a9aaa8', .9, noise=.12), GS, bev=.04); c = cyl(.6, .24, (0, .006, 1.1), mat('#a9aaa8', .9, noise=.12), GS, (HP, 0, 0), bev=.03); [text(s_, (0, -.128, z), '#33343a', k, GS, font=FONT, ext=.004) for s_, z, k in (('KEITH', 1.28, .27), ('DIED OF', .98, .15), ('FINDING OUT', .8, .15), ('(YOUR FAULT)', .5, .125))]; box((1.1, 1.5, .12), (0, -.95, .02), mat('#6b4a2e', .95, noise=.25), bev=.05)
GH = empty((0, .0, 1.68)); cyl(.1, .3, (0, 0, .13), mat('#4a3fb0', .5), GH, r2=.004, bev=0); ball(.035, (0, 0, .29), mat('#ffe22e', .8), GH); area((-2, -3, 3), (0, 0, .8), 160, 2, '#dfe8ff'); area((2.5, -2, 1.5), (0, 0, .8), 40, 1.5, '#ffdcb0')
[(cyl(.03, 1.6, (x, 3, .8), '#3b3b40', bev=0)) for x in [-4 + .4 * i for i in range(21)]]; box((9, .04, .05), (0, 3, 1.45), '#3b3b40', bev=0)
# ---------------------------------------------------------------- shots
ALLR = ['R0', 'R1', 'R2', 'R3', 'R4', 'R5']
def scene(*n): show(*n)
def room(*n): world('#8f8378', '#8f8378', .75); show('PUB', 'LIT', *n); [setattr(o, 'hide_render', True) for o in [SCR1] + TXT + FWK]
def pov(p, tgt, lens, roll, t, f=6., dof=None, hand=.010): look(cam, p, tgt, lens, roll, t, hand, dof); cam.data.dof.aperture_fstop = f
def stand(c, t, sd, x, y, rz=0., i=None, **kw): act(c, t, i, sd, loc=(x, y, .44 + kw.pop('z', 0)), rz=rz, sit=False, **{**dict(e=.5, L=(-.33, -.12, .5), R=(.33, -.12, .5)), **kw})
def sit(c, t, sd, x, y, rz=0., i=None, **kw): act(c, t, i, sd, loc=(x, y, .05), rz=rz, sit=True, **{**dict(e=.4, L=(-.2, -.45, .78), R=(.2, -.45, .78)), **kw})
def sweat(t, n=3):
    for k, o in enumerate(SW): u = (t * .55 + k * .37) % 1; x = (-.13, .135, .1)[k]; z = lerp(.1, -.14, u); o.location = (x, YOU.surf(x, z) - .004, z) if k < n else (0, .05, 0)
def dry(): [setattr(o, 'location', (0, .05, 0)) for o in SW]
_kp = KEITH.pose
def _kpose(*a, brow=(0, 0), **k): _kp(*a, brow=(min(brow[0], .3), cl(brow[1], -1, 1.5)), **k)
KEITH.pose = _kpose
def keith(t, **k): sit(KEITH, t, 3, 1.6, 2.02, **{**dict(look=(0, -.3), lid=.25, brow=(0, .1), smile=-.2), **k})
def regs(t, tgt=None, who=range(6), shush=False, pop=1., freeze_=False, **k):
    """the locals, all over the place; tgt = where everybody is looking"""
    PL_ = ((-1.95, .55, .9, 1), (-.7, .75, -.6, 1), (-3.2, -.05, 2.6, 0), (-.95, 2.05, 0, 1), (-2.55, .1, .3, 0), (.0, -.6, 1.3, 0))
    for i in who:
        x, y, rz, st = PL_[i]; c = REG[i]; h = (0, 0, 0); lk = (0, 0)
        if tgt:
            a = math.atan2(tgt[0] - x, -(tgt[1] - y)); d = (a - rz + pi) % (2 * pi) - pi
            if abs(d) > 1.2: rz += d - math.copysign(1.0, d); d = math.copysign(1.0, d)
            h = (d * .8, 0, 0); lk = (d * .5, 0)
        hands = dict(L=(-.2, -.4, .8), R=(.2, -.43, .95))
        if shush: hands['L'] = (-.03, -.33, c.nz + .06)
        (sit if st else stand)(c, t, 20 + i, x, y, rz, **{**dict(e=.05 if freeze_ else .4, head=h, look=lk, pop=pop, smile=-.3, lid=0 if freeze_ or shush else .2), **hands, **k})
def you_bar(t, x=-5., rz=0., **k): stand(YOU, t, 7, x, 1.55, rz, **{**dict(L=(-.25, -.42, .86), R=(.25, -.42, .86)), **k})
def boss_bar(t, x=-5.62, rz=0., i=None, **k): stand(BOSS, t, 5, x, 1.6, rz, i, **{**dict(L=(-.25, -.4, .86), R=(.25, -.4, .86)), **k})
def p0a(t, l, d, u):   # first picture: the landlord has got you by the face
    room('YOU', 'BOSS'); dry(); z = ss(u); pov((-5.25, lerp(-.62, -.3, z), 1.86), (-5.25, 1.5, 1.72), 31, .03 * (1 - z), t, f=7, dof=(-5.2, 1.3, 1.85))
    boss_bar(t, -5.6, .42, brow=(-1.2, 1.5), lid=.05, smile=-.6, look=(.75, 0), head=(.35, .04, .1), R=(.42, -.42, 1.28), L=(-.25, -.38, .9)); you_bar(t, -4.95, -.2, head=(-.28, 0, -.06), look=(-.8, .1), pop=1.22, brow=(1.3, -.7), smile=-.35, e=.25)
def p0b(t, l, d, u):   # do not tell... the bloke in the corner
    room('KEITH', 'R3'); z = ss(l / max(.1, d), 0, .75); keith(t, L=(-.2, -.45, .8), R=(.2, -.42, .84), look=(0, 0), lid=.2); regs(t, who=[3]); pov((lerp(.2, 1.5, z), lerp(-3.2, .0, z), lerp(1.9, 1.5, z)), (1.6, 2, lerp(1.35, 1.42, z)), lerp(28, 30, z), 0, t, f=7, dof=(1.6, 1.8, 1.45))
def p0c(t, l, d, u):   # what f year it is
    room('BOSS'); k = W(0, 'fing'); q = ss(t, k - .08, k + .06); SHAKE[0] = .012 * q; pov((-5.55, lerp(.52, .36, q), 1.86), (-5.6, 1.5, 1.83), lerp(30, 34, q), -.03, t, f=7, dof=(-5.6, 1.3, 1.85)); boss_bar(t, -5.6, .1, 0, amp=1.5, brow=(-1.4, 1.9), lid=0, pop=1. + .25 * q, look=(0, 0), head=(0, .06, 0), R=(.1, -.5, 1.28))
def p1a(t, l, d, u):   # why?
    room('YOU'); dry(); pov((-4.95, lerp(-.0, .18, u), 1.84), (-4.95, 1.5, 1.76), 30, 0, t, f=7, dof=(-4.95, 1.3, 1.85)); you_bar(t, -4.95, 0, head=(0, 0, .2), look=(-.5, 0), brow=(.9, .9), mouth=dict(open=.28 if t > W(1, 'why') - .05 else 0, smile=0, wide=.1), R=(.34, -.42, 1.12), L=(-.34, -.42, 1.12), Rr=(0, 0, 0))
def p1b(t, l, d, u):   # because he thinks
    room('BOSS'); pov((-5.6, lerp(.1, .25, u), 1.85), (-5.6, 1.5, 1.78), 30, 0, t, f=7, dof=(-5.6, 1.3, 1.85)); boss_bar(t, -5.6, .12, 1, fr=W(1, 'because') - .05, brow=(.2, 0), lid=.4, smile=-.5, look=(.3, 0), head=(.12, 0, 0))
def p1c(t, l, d, u):   # it's 1999
    room(); q = back(l, 0, .25); pov((1.18 + .25 * (1 - u), lerp(1.55, 1.75, u), 2.0), (1.18, 2.6, 1.99), 29, -.06, t, f=8, dof=(1.18, 2.6, 2)); CAL.rotation_euler = (0, .12 * math.exp(-l * 3) * math.sin(l * 14), 0)
def p2a(t, l, d, u):   # his name's Keith
    room('KEITH'); k = ss(t, W(2, 'one') - .5, W(2, 'one')); keith(t, look=(0, 0), R=tuple(lerp(V(.24, -.5, .9), V(.1, -.42, 1.2), k)), L=(-.24, -.45, .8), lid=.3, smile=.2, brow=(.4, 0)); KP.location = KEITH.root.matrix_basis @ Vector((.1, -.5, .0)) ; KP.location = (1.6 + lerp(.24, .1, k), 2.02 - lerp(.55, .47, k), .05 + lerp(.82, 1.1, k)); pov((1.55, lerp(.05, .35, u), 1.5), (1.6, 2, 1.36), 29, 0, t, f=7, dof=(1.6, 1.8, 1.5))
def bonk(c, t, hit, sd=3, rest=.45, **k):   # head first into the fruit machine; x = where the feet are
    a = ss(t, hit - .5, hit - .12); b = cl((t - hit + .12) / .12) ** 2; r = ss(t, hit + .03, hit + .5); ln = -.22 * a * (1 - b) + .42 * b * (1 - rest * r); act(c, t, None, sd, loc=(2.28, .15, .44), rz=HP, sit=False, lean=ln, head=(0, -.25 * a * (1 - b) + .3 * b * (1 - r), 0), **{**dict(e=.1, L=(-.3, -.1, .5), R=(.3, -.1, .5)), **k}); FM.rotation_euler = (0, .05 * math.exp(-max(0, t - hit) * 5) * math.sin((t - hit) * 30) if t > hit else 0, -HP); SHAKE[0] = .05 * math.exp(-(t - hit) * 7) if t > hit else 0
def reels(t, hit, final='1999', stop=.45):
    for i, o in enumerate(RT): s_ = hit + stop + .22 * i; sp = t > hit and t < s_; o.data.body = str(int(t * 24 + i * 3) % 10) if sp else (final[i] if t >= s_ else '7'); o.location.z = 1.42 + (.06 * math.sin(t * 60 + i) if sp else .05 * math.exp(-max(0, t - s_) * 12) if t >= s_ else 0)
def p2b(t, l, d, u):   # New Year's Eve: bang
    room('KEITHY'); hit = W(2, 'head') + .08; bonk(KY, t, hit, lid=.0 if t < hit else .5, smile=1. if t < hit else -.2, brow=(.6, 0), R=(.5, -.2, 1.35) if t < hit else (.35, -.1, .5)); pov((1.55, lerp(-2.6, -2.3, u), 1.75), (2.62, .15, 1.45), 30, .03, t, f=8, dof=(2.6, .15, 1.6))
    for i, o in enumerate(STAR): a = t * 5 + i * 2 * pi / 5; o.location = (.3 * math.cos(a), .3 * math.sin(a), .34) if t > hit else (0, 0, 0); o.scale = (1.3,) * 3 if t > hit else (.01,) * 3; o.rotation_euler = (0, 0, t * 6)
def p2c(t, l, d, u):   # the doctor
    room('DOC'); pov((-1.55, lerp(-1.9, -1.55, u), 1.82), (-1.6, 0, 1.66), 29, 0, t, f=6, dof=(-1.6, -.2, 1.8)); stand(DOC, t, 9, -1.6, 0, 0, brow=(-.3, .9), smile=-.8, head=(.25 * math.sin(l * 5), .05, 0), look=(0, 0), L=(-.16, -.34, .95), R=(.16 + .03 * math.sin(l * 7), -.38, 1.1), mouth=dict(open=.35 + .3 * math.sin(l * 17), smile=-.3, wide=.11))
def gang(t, cam_, **k):
    """four locals packed round Keith's table"""
    for i, x, y, st in ((1, .5, .62, 0), (3, .62, 2.0, 1), (5, 2.5, .95, 0), (0, -.35, 1.5, 0)):
        rz = math.atan2(cam_[0] - x, -(cam_[1] - y)); (sit if st else stand)(REG[i], t, 20 + i, x, y, rz * .75, **{**dict(head=(rz * .25, 0, 0), lid=0), **k})
    for q in (2, 4): REG[q].root.location = (0, 0, -30)
def p2d(t, l, d, u):   # nobody's said a word
    room('KEITH', *ALLR); keith(t, look=(.3, -.4)); gang(t, (1.2, -2.6), pop=1.15, e=.15, smile=-.3, brow=(.6, .5), L=(-.03, -.33, 1.3), R=(.2, -.43, .95)); pov((lerp(1.1, 1.2, u), lerp(-2.5, -2.1, u), 1.85), (1.25, 1.2, 1.38), 23, 0, t, f=11, dof=(1.3, 1., 1.4))
def p3a(t, l, d, u):   # the same carpet
    room('YOU'); stand(YOU, t, 7, -.9, -1.55, 0); pov((lerp(-1.15, -.75, u), -2.7, 1.25), (-.9, -1.5, .1), 27, .05, t, f=8, dof=(-.9, -1.6, .1))
def p3b(t, l, d, u):   # the same telly
    room(); pov((lerp(2.1, 2.3, u), lerp(.3, .6, u), 2.1), (2.93, 2.1, 2.45), 30, .03, t, f=8, dof=(2.9, 2, 2.5))
def p3c(t, l, d, u):   # his own newspaper
    room('KEITH', 'PAPER'); k = ss(t, E(3) - .55, E(3) - .3); PP.location = (1.6, 1.42, lerp(1.2, .98, k)); PP.rotation_euler = (-.12 + .02 * math.sin(t * 2), 0, 0); keith(t, L=(-.4, -.52, lerp(1.12, .9, k)), R=(.4, -.52, lerp(1.12, .9, k)), look=(0, -.1), lid=.1); pov((1.6, lerp(.0, .22, u), 1.36), (1.6, 2, 1.28), 29, 0, t, f=8, dof=(1.6, 1.4, 1.2))
def p4a(t, l, d, u):   # doing alright
    room('YOU', 'R0'); dry(); pov((-4.75, lerp(-.75, -.45, u), 1.85), (-4.95, 1.5, 1.66), 29, 0, t, f=8, dof=(-4.95, 1.3, 1.8)); you_bar(t, -4.95, 0, brow=(.7, 0), smile=1.2, lid=.35, look=(0, 0), head=(.1 * math.sin(l * 6), -.05, .12 * math.sin(l * 6)), L=(-.1, -.4, 1.05), R=(.12 + .05 * math.cos(l * 14), -.43, 1.08 + .04 * math.sin(l * 14))); P2[0].location = (-4.97, 1.06, 1.38)
def phone(p, r, k=1.): PH.location = p; PH.rotation_euler = r; PH.scale = (k,) * 3
def p4b(t, l, d, u):   # the phone goes off
    room('YOU', 'PHONE'); SHAKE[0] = .004; q = back(l, 0, .22); b = .05 * math.sin(t * 70); phone((-4.72, 1.02, lerp(1.1, 1.72, q)), (-.05, b, .0), 1.25); you_bar(t, -5.02, 0, look=(.8, -.1), head=(.2, .05, 0), pop=1.3, brow=(1.4, -.9), smile=-.5, R=(.32, -.5, lerp(.9, 1.1, q)), L=(-.35, -.35, 1.25), e=.15); pov((-4.86, lerp(-.0, .1, u), 1.8), (-4.88, 1.5, 1.74), 30, .03, t, f=8, dof=(-4.8, 1.1, 1.75))
def p4c(t, l, d, u):   # what the f is that
    room('KEITH'); k = W(4, 'f') - .05; q = ss(t, k - .1, k + .05); keith(t, i=4, fr=W(4, 'what') - .05, lean=.12 * q, look=(-.5, 0), head=(-.3, 0, 0), lid=0, pop=1.1 + .2 * q, brow=(-.6 + 1.2 * (1 - q), 1.5), amp=1.4); pov((1.35, lerp(.72, .52, q), 1.52), (1.57, 1.9, 1.5), 30, -.03, t, f=7, dof=(1.6, 1.75, 1.5))
def p5a(t, l, d, u):   # it's a calculator
    room('YOU', 'PHONE'); sweat(t); k = W(5, 'its') - .1; q = back(t, k, k + .25); jg = 1 - ss(t, k, k + .15); jx, jz = .13 * math.sin(l * 13) * jg, .09 * abs(math.sin(l * 13)) * jg; phone((-5.0 + lerp(.05, .24, q) + jx, .94, lerp(1.42, 1.64, q) + jz), (.1 * jg, .1 + .03 * math.sin(t * 60) + .5 * math.sin(l * 9) * jg, pi), 1.15); you_bar(t, -5.05, 0, i=5, fr=k, look=(.55 * math.sin(t * 9), 0), pop=1.2, brow=(1.4, -1.2), mouth=None if t > k else dict(open=.55, smile=-.8, wide=.13), smile=.9 if t > k else -.8, R=(lerp(.17, .3, q) + jx, -.5, lerp(.86, 1.06, q) + jz), L=(lerp(-.12, -.38, q) + jx, lerp(-.5, -.35, q), lerp(.88, 1.2, q) + jz), e=.4, tremble=.003); pov((-4.93, lerp(-.05, .1, u), 1.83), (-4.93, 1.5, 1.74), 30, 0, t, f=8, dof=(-5, 1.2, 1.8))
def p5b(t, l, d, u):   # hiya love, it's your mum
    room('PHONE', 'KEITH'); phone((1.35, .55, 1.48), (0, .06 + .02 * math.sin(t * 60), .1), 1.5); keith(t, look=(-.35, 0), head=(-.15, 0, 0), lid=0, pop=1.25, brow=(1.3, .9), smile=-.5, e=.1); pov((1.5, lerp(-.45, -.3, u), 1.5), (1.5, 1.5, 1.47), 31, 0, t, f=9, dof=(1.38, .6, 1.5))
def p6(t, l, d, u):   # plop
    room('GLASSCU', 'PHONE', 'R0'); h = W(6, 'pint') + .12; z = .775 + .36; q = cl((t - (h - .32)) / .32); w = t - h
    phone((-1.3, .0, lerp(2.1, z + .2, q * q) if t < h else z + .09 - .05 * ss(w, 0, .4)), (0, lerp(1.2, .12, q), .2), .9); sit(REG[0], t, 20, -1.3, .95, 0, look=(0, -.9) if t > h + .1 else (0, 0), lid=.2 if t < h else 0, pop=1 if t < h else 1.2, brow=(.3, 0) if t < h else (1.2, -.6), smile=.3 if t < h else -.6, L=(-.35, -.5, .8), R=(.38, -.5, .8)); RP[0].location.z = -40
    for i, o in enumerate(DRP): a = i * 2.4; v_ = .5 + .5 * ((i * 37) % 10) / 10; o.location = (-1.3 + .35 * v_ * w * math.cos(a) * 1.6, .35 * v_ * w * math.sin(a) * 1.6, z + .1 + 2.3 * v_ * w - 4.5 * w * w) if 0 < w < .8 else (0, 0, -9)
    SHAKE[0] = .02 * math.exp(-w * 8) if w > 0 else 0; pov((-1.3, lerp(-1.25, -1.05, u), 1.35), (-1.3, .3, 1.2), 29, 0, t, f=10, dof=(-1.3, .1, 1.15))
def p7a(t, l, d, u):   # a bloke pays with his watch
    room('YOU', 'WATCH', 'CARD'); dry(); k = W(7, 'watch') - .2; q = ss(t, k - .4, k); stand(WB, t, 13, -5.68, .12, HP + .25, look=(0, -.3), lid=.3, smile=.7, head=(0, .1, 0), R=tuple(lerp(V(.3, -.3, .9), V(.34, -.66, 1.0), q)), brow=(.4, 0), e=.2); you_bar(t, -4.75, -.3, look=(-.7, -.5), pop=1 + .25 * ss(t, k, k + .15), brow=(1.2, -.8), smile=-.4, head=(-.15, .12, 0), e=.2); CM.location = (-4.85, .62, 1.3); CM.rotation_euler = (-.5, 0, -.5); pov((-5.15, lerp(-1.75, -1.5, u), 1.75), (-5.15, .8, 1.5), 28, 0, t, f=9, dof=(-5.1, .5, 1.5))
def p7b(t, l, d, u):   # Keith just stares
    room('KEITH'); keith(t, look=(-.3, 0), head=(-.2, 0, 0), lid=0, pop=1.35, brow=(1.5, 0), smile=-.7, e=.05); pov((1.35, lerp(.75, .98, u), 1.53), (1.58, 1.9, 1.51), 30, 0, t, f=6, dof=(1.6, 1.8, 1.5), hand=.004)
def p7c(t, l, d, u):   # he's a magician
    room('YOU', 'WATCH'); sweat(t); k = W(7, 'hes') - .1; q = back(t, k, k + .25); w = .05 * math.sin(t * 24); you_bar(t, -5.15, .05, i=7, fr=k, look=(0, 0), pop=1.15, brow=(1.4, -.8), smile=1.3, L=(lerp(-.2, -.5, q), -.35, lerp(.9, 1.4, q) + w), R=(lerp(.2, .5, q), -.35, lerp(.9, 1.4, q) - w), lean=.05); stand(WB, t, 13, -4.3, 1.5, -.5, look=(-.8, 0), head=(-.5, 0, 0), brow=(.3, 1.2), smile=-.5); pov((-4.9, lerp(-.75, -.55, u), 1.85), (-4.85, 1.5, 1.68), 29, 0, t, f=8, dof=(-5.1, 1.3, 1.8))
def p8a(t, l, d, u):   # nearly got away with it
    room('YOU'); sweat(t, 1); q = ss(l, .1, .5); you_bar(t, -4.95, 0, look=(0, .3), lid=.55, brow=(.9, -.6), smile=.6, mouth=dict(open=.3 * (1 - u), smile=.5, wide=.07), head=(0, -.12, .1), R=tuple(lerp(V(.25, -.4, .9), V(.14 - .2 * ss(l, .5, 1.1), -.3, 1.68), q))); pov((-4.95, lerp(-.25, -.05, u), 1.84), (-4.95, 1.5, 1.72), 29, 0, t, f=8, dof=(-4.95, 1.3, 1.8))
def p8b(t, l, d, u):   # somebody sits on the remote
    room('REMOTE', 'R2'); h = W(8, 'sits') + .28; q = cl((t - h + .34) / .34) ** 1.6; c = REG[2]; RP[2].location.z = -40; c.pose(loc=(-.7, .8, lerp(2.3, .07, q)), rz=0, sit=True, t=t, smile=.3, lid=.5, L=(-.34, -.3, .62), R=(.34, -.3, .62)); RM.scale = (1.9,) * 3; RM.rotation_euler = (.0, 0, .9); RM.location = (-.7, .72, .53); pov((-.45, lerp(-.75, -.6, u), 1.15), (-.68, .7, .62), 28, .04, t, f=12, dof=(-.7, .6, .6))
def tvon(t, k):
    on = t > k; [setattr(o, 'hide_render', not on) for o in [SCR1] + TXT + FWK]; TVL.data.energy = (90 + 30 * math.sin(t * 9)) * on; z = back(t, k, k + .25) if on else 1; TXT[1].scale = (z, z, 1)
    if on: [o.__setattr__('scale', (1 + .4 * math.sin(t * 7 + i // 8 * 2),) * 3) for i, o in enumerate(FWK) if 0]
def p8c(t, l, d, u):   # the telly comes on
    room(); k = A_ = t - l + .22; tvon(t, k); SHAKE[0] = .006 if t > k else 0; q = ss(t, W(8, 'happy') - .1, W(8, 'happy') + .15); pov((lerp(2.0, 2.4, q), lerp(.2, .88, q), lerp(2.1, 2.28, q)), (2.93, 2.05, 2.48), lerp(29, 31, q), .03, t, f=9, dof=(2.85, 1.95, 2.5))
def p9(t, l, d, u):   # the whole pub stops
    room('KEITH', *ALLR); tvon(t, 0); keith(t, rz=.25, look=(.6, .8), head=(.5, -.35, 0), lid=0, pop=1.3, smile=-.4, e=.02, brow=(1, 0)); gang(t, (1.5, -2.4), pop=1.3, e=.03, brow=(1.2, -.8), smile=-.6); pov((lerp(1.2, 1.3, u), lerp(-2.5, -2.2, u), 1.85), (1.4, 1.2, 1.55), 22, 0, t, f=12, dof=(1.4, 1., 1.4), hand=.003)
def p10a(t, l, d, u):   # Keith gets up
    room('KEITH'); tvon(t, 0); q = ss(u, .1, .8); act(KEITH, t, None, 3, loc=(1.6, lerp(2.02, 1.95, q), lerp(.05, .44, q)), rz=0, sit=q < .25, e=.1, lid=.1, look=(-.2, 0), brow=(-.8, 1.2), smile=-.7, L=(-.3, -.35, .72), R=(.3, -.35, .72)); pov((1.45, lerp(-.5, -.3, u), lerp(1.3, 1.6, q)), (1.6, 2, lerp(1.35, 1.72, q)), 28, 0, t, f=7, dof=(1.6, 1.8, 1.6))
def p10b(t, l, d, u):   # he walks right over, really slowly
    room('KEITH', *ALLR); tvon(t, 0); ph = l * 4.2; y = lerp(.55, -1.35, u); act(KEITH, t, None, 3, loc=(lerp(1.0, .15, u), y, .44 + .02 * abs(math.sin(ph))), rz=-.12, side=.05 * math.sin(ph), sit=False, e=.05, lid=.15, look=(0, 0), brow=(-.9, 1.5), smile=-.8, L=(-.36, -.12 - .1 * math.sin(ph), .52), R=(.36, -.12 + .1 * math.sin(ph), .52)); regs(t, (lerp(1, .15, u), y), pop=1.25, freeze_=True, who=[0, 1, 3, 4]); REG[5].root.location = REG[2].root.location = (0, 0, -30)
    for i, (lg, ft) in enumerate(KEITH.legs): a = .22 * math.sin(ph + pi * i); sg = (-1, 1)[i]; up = max(0, math.cos(ph + pi * i)) * .08; an = Vector((sg * .17, -a, -.42 + up)); hp = Vector((sg * .13 * 1.14, 0, .45)); kn = (an + hp) / 2 + Vector((0, -.05 - up, 0)); set_tube(lg, bez(hp, kn * 2 - (hp + an) / 2, an, 12), (1.15, .8)); ft.location = an + Vector((0, -.07, -.02))
    pov((-.15, -3.15, 1.45), (lerp(.75, .1, u), -.5, 1.42), 27, 0, t, f=8, dof=(lerp(1, .15, u), y, 1.5), hand=.006)
def p10c(t, l, d, u):   # that's it
    room('YOU'); sweat(t); you_bar(t, -4.95, 0, look=(.15 * math.sin(t * 20), .1), pop=1.35, brow=(1.5, -1.3), smile=-.9, e=.05, tremble=.004, L=(-.13, -.33, 1.3), R=(.13, -.33, 1.3)); pov((-4.95, lerp(.1, .42, u), 1.86), (-4.95, 1.5, 1.82), 30, 0, t, f=7, dof=(-4.95, 1.3, 1.85), hand=.004)
def p10d(t, l, d, u):   # you've killed Keith
    world('#56627c', '#aeb9c9', .8); scene('GRAVE'); pov((.35, lerp(-4.2, -3.5, u), 1.35), (0, 0, .98), 30, -.03, t, f=9, dof=(0, 0, 1)); GH.rotation_euler = (0, .15 + .05 * math.sin(t * 3), 0)
def two(t, k=None, y=None, **kw): stand(KEITH, t, 3, -4.28, .12, HP * 1.55, i=k, **{**dict(e=.15, lid=.2, brow=(-.5, 1.2), smile=-.6), **kw}); you_bar(t, -4.85, .42, **{**dict(look=(.5, 0), head=(.25, 0, 0), pop=1.3, brow=(1.5, -1.2), smile=-.8, e=.05), **(y or {})})
def p11a(t, l, d, u):   # he leans in
    room('YOU', 'KEITH'); sweat(t); KP.location.z = -20; q = ss(u, .1, .8); stand(KEITH, t, 3, -4.35, .35, 2.35, lean=.1 + .28 * q, head=(-.5, 0, 0), look=(-.5, 0), lid=.2, brow=(-.8, 1.4), smile=-.7, e=.05, L=(-.25, -.5, .82), R=(.25, -.5, .82)); you_bar(t, -4.95, .3, look=(.5, 0), head=(.2, -.1 - .1 * q, 0), lean=-.1 * q, pop=1.3, brow=(1.5, -1.2), smile=-.8, e=.05); pov((-5.9, lerp(-.95, -.8, u), 1.9), (-4.7, .85, 1.7), 29, 0, t, f=9, dof=(-4.8, .9, 1.8))
def p11b(t, l, d, u):   # I've known since 2003
    room('KEITH'); k = W(11, '2003') - .05; q = ss(t, k - .05, k + .1); stand(KEITH, t, 3, -4.6, .15, 0, 11, e=.15, lid=.5, brow=(.1 + .5 * q, .4), look=(lerp(-.7, 0, ss(t, k - .6, k - .45)), 0), smile=-.3, lean=.16, amp=.7, L=(-.3, -.2, .6), R=(.3, -.2, .6)); pov((-4.6, lerp(-1.25, -1.12, q), 1.8), (-4.6, 0, 1.78), lerp(30, 33, q), .02, t, f=6, dof=(-4.6, -.2, 1.8), hand=.006)
def p12(t, l, d, u):   # so why the f
    room('YOU'); dry(); k = W(12, 'f') - .05; q = ss(t, k - .06, k + .08); SHAKE[0] = .008 * q * (1 - u); you_bar(t, -4.95, 0, i=12, amp=1.6, look=(0, 0), pop=1.1 + .15 * q, lid=0, brow=(-.4, 1.7), lean=.1 * q, L=(-.5, -.35, 1.15 + .15 * q), R=(.5, -.35, 1.15 + .15 * q), e=.5); pov((-4.95, lerp(-.15, .05, q), 1.84), (-4.95, 1.5, 1.73), 30, -.02, t, f=8, dof=(-4.95, 1.3, 1.8))
def p13(t, l, d, u):   # one pound eighty
    room('KEITH'); k = W(13, 'one') - .1; q = ss(l, .15, .6); g = ss(t, k, k + .2); KP.location = (-4.6 + .2, .15 - .52, lerp(1.0, 1.5, q)); stand(KEITH, t, 3, -4.6, .15, 0, 13, fr=k, e=.2, lid=lerp(.3, .45, g), brow=(.5 + .6 * g, 0), look=(lerp(.5, 0, g), 0), smile=lerp(0, 1.4, g), R=(.2, -.44, lerp(.62, 1.12, q)), L=(-.3, -.2, .6)); pov((-4.55, lerp(-1.55, -1.25, g), 1.78), (-4.55, 0, 1.7), 30, 0, t, f=8, dof=(-4.6, -.2, 1.75))
def p14a(t, l, d, u):   # you look up
    room('YOU'); q = ss(t, W(14, 'look') - .1, W(14, 'up') + .1); you_bar(t, -4.95, 0, look=(-.8 * q, .7 * q), head=(-.35 * q, -.28 * q, 0), brow=(.9, -.2), smile=-.3, mouth=dict(open=.3 * q, smile=0, wide=.08), e=.15); pov((-4.9, lerp(.1, .2, u), 1.66), (-4.95, 1.5, 1.78), 29, 0, t, f=7, dof=(-4.95, 1.3, 1.85))
def p14b(t, l, d, u):   # seven quid
    room(); pov((-7.1, lerp(-.35, .1, ss(u)), 2.05), (-7.05, 2.4, 2.32), 29, .02, t, f=9, dof=(-5, 2.35, 2.35))
def p15(t, l, d, u):   # have a little think
    room('YOU'); k = ss(u, .55, .62); you_bar(t, -4.95, 0, look=(.95 * k, lerp(.5, 0, k)), head=(.18 * k, -.05 * (1 - k), .1), lid=.1, brow=(.3, .8 * (1 - k)), smile=-.2, e=.06, R=(.05, -.34, 1.24), L=(-.1, -.36, .98)); pov((-4.95, lerp(-.2, .15, u), 1.84), (-4.95, 1.5, 1.76), 30, 0, t, f=7, dof=(-4.95, 1.3, 1.85), hand=.004)
def p16a(t, l, d, u):   # you walk over to the fruit machine
    room('YOU', 'KEITH', 'R1', 'R3'); reels(0, 9); ph = l * 7.5; x = lerp(.15, 2.2, ss(u, 0, .92)); mv = 1 - ss(u, .8, .95); keith(t, look=(.3, 0), head=(.3, 0, 0), smile=.6, lid=.4); KP.location = (1.82, 1.1, .775); regs(t, (x, .1), who=[1, 3]); act(YOU, t, None, 7, loc=(x, .15, .44 + .02 * abs(math.sin(ph)) * mv), rz=HP, sit=False, e=.08, lid=.3, smile=-.4, brow=(0, 0), L=(-.33, -.1 - .14 * math.sin(ph) * mv, .52), R=(.33, -.1 + .14 * math.sin(ph) * mv, .52))
    for i, (lg, ft) in enumerate(YOU.legs): a = .24 * math.sin(ph + pi * i) * mv; sg = (-1, 1)[i]; up = max(0, math.cos(ph + pi * i)) * .1 * mv; an = Vector((sg * .15, -a, -.42 + up)); hp = Vector((sg * .12, 0, .45)); kn = (an + hp) / 2 + Vector((0, -.05 - up, 0)); set_tube(lg, bez(hp, kn * 2 - (hp + an) / 2, an, 12), (1.15, .8)); ft.location = an + Vector((0, -.07, -.02))
    pov((lerp(.75, 1.5, u), -3.3, 1.65), (lerp(.95, 2.1, u), .2, 1.25), 25, 0, t, f=10, dof=(x, .15, 1.4))
def p16b(t, l, d, u):   # you lean back, you swing... and it hangs halfway
    room('YOU'); hit = END + 1; z = END - 1.75; te = lerp(-.52, -.12, cl((t - z - .4) / .5)) if t < z + 1.08 else lerp(-.12, -.025, cl((t - z - 1.08) / .17)) + .004 * cl((t - z - 1.25) / .5); g = ss(t, z + 1.06, z + 1.25); bonk(YOU, hit + te, hit, 7, L=lerp(V(-.3, -.1, .5), V(-.46, .3, .72), g), R=lerp(V(.3, -.1, .5), V(.46, .3, .72), g), lid=lerp(.3, .0, ss(u, .3, .45)), smile=-.4, brow=(0, .6)); pov((lerp(1.5, 1.6, u), lerp(-2.5, -2.15, u), 1.75), (2.5, .15, 1.5), 29, -.02, t, f=9, dof=(2.5, .15, 1.6))
    for i, (lg, ft) in enumerate(YOU.legs): sg = (-1, 1)[i]; ln = YOU.body.rotation_euler.x; an = Vector((sg * .15, 0, -.42)); hp = Vector((sg * .12, -.5 * ln, .45 - .55 * abs(ln))); kn = (an + hp) / 2 + Vector((0, -.05 - .1 * ln, 0)); set_tube(lg, bez(hp, kn * 2 - (hp + an) / 2, an, 12), (1.15, .8)); ft.location = an + Vector((0, -.07, -.02))   # hips go with the lean
w = lambda i, x, k=0: W(i, x, k) - .06
CUT = [(A(0), p0a), (w(0, 'do'), p0b), (w(0, 'what'), p0c), (A(1), p1a), (w(1, 'and', 1), p1b), (w(1, 'its'), p1c), (A(2), p2a), (w(2, 'on'), p2b), (w(2, 'and', 1), p2c), (w(2, 'so'), p2d), (A(3), p3a), (w(3, 'theyve', 1), p3b), (w(3, 'and'), p3c), (A(4), p4a), (w(4, 'until'), p4b), (w(4, 'and', 1), p4c), (A(5), p5a), (w(5, 'and', 2), p5b), (A(6), p6), (A(7), p7a), (w(7, 'and', 1), p7b), (w(7, 'and', 2), p7c), (A(8), p8a), (w(8, 'and', 1), p8b), (w(8, 'and', 2), p8c), (A(9), p9), (A(10), p10a), (w(10, 'and', 1), p10b), (w(10, 'and', 2), p10c), (w(10, 'its') if 0 else w(10, 'and', 3), p10d), (A(11), p11a), (w(11, 'keep'), p11b), (A(12), p12), (A(13), p13), (A(14), p14a), (w(14, 'and', 1), p14b), (A(15), p15), (A(16), p16a), (S_(16) + .05, p16b)]
END = S_(16) + 1.75; RESET = freeze()
def frame(f):
    RESET(); s.view_settings.exposure = 1.0; SHAKE[0] = 0.; TVL.data.energy = 0; t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = [c[0] for c in CUT] + [END]
    if m.startswith('cuts'): q = m[4:].split('/'); fs = [int(lerp(a, b, .72) * FPS) for a, b in zip(pts, pts[1:])][(int(q[0]) if q[0] else 0)::(int(q[1]) if len(q) > 1 else 1)]
    else: fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')]
    for f in fs: frame(f)
    print('N', N, len(list(fs)))
