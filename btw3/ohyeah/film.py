"""Song story: Oh Yeah? (Steve Lacy). The kid he used to be is hidden in every scene. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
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
YEL, BLU, GOLD, PNK, TEAL = '#ffd92e', '#3d62e0', '#e8b84a', '#ff7fae', '#2fc4b0'
SKN, HR_ = '#a9683f', '#1b1110'
rnd = random.Random(5)

# ---------------------------------------------------------------- people
def dress(c, h=HR_):
    c.hair = h
    for b in c.brows: b.data.materials[0] = mat(h, .7)
    return c
def afro(c, k=1., h=HR_):
    cap_hair(c.head, h).scale = (.5, .475, .55); ball((.42, .28, .37), (0, .2, -.1), mat(h, .8), c.head); R = random.Random(4)
    tufts(c.head, h, [((.46 + .06 * k) * math.sin(a) * math.cos(e), .03 - (.44 + .04 * k) * math.cos(a) * math.cos(e), .06 + (.52 + .08 * k) * math.sin(e), (1.0 + .35 * R.random()) * k) for e in (.62, .95, 1.3) for a in [2 * pi * i / 11 + e for i in range(11)] if .02 - .43 * math.cos(a) * math.cos(e) > -.34 or e > .9])
def braids(c, h=HR_):
    cap_hair(c.head, h).scale = (.49, .47, .54); ball((.4, .26, .3), (0, .2, -.05), mat(h, .8), c.head)
    for i in range(15):
        a = lerp(-2.15, 2.15, i / 14); x, y = .49 * math.sin(a), .06 + .43 * math.cos(a)
        tube(bez((x * .5, y * .5 + .02, .5), (x * 1.12, y * 1.12, .32), (x * 1.13, y * 1.08, -.3 - .06 * (i % 2)), 10), .055, mat(h, .7), c.head); ball(.05, (x * 1.13, y * 1.08, -.34 - .06 * (i % 2)), mat(GOLD, .3, metal=.7), c.head)
    for i in range(5): x = (i - 2) * .15; tube(bez((x * .5, .1, .56), (x * .9, -.3, .56), (x * 1.35, -.41, .33 + abs(i - 2) * .012), 8), .05, mat(h, .7), c.head)
def shirt_stripe(c, col):
    for z in (.2, .34): shell(bodyprof(1.0, z, z + .06), 0, 2 * pi, mat(col, .85), c.body, (0, 0, c.h0 - .1), grow=.012, n=40)
use('KID'); KD = dress(Char(skin=SKN, top=YEL, legs=BLU, shoe='#e8463a', eye='#2b1a12', nose=.9, tall=.78)); afro(KD, 1.05); shirt_stripe(KD, '#ff7a3a'); KD.root.scale = [.72] * 3
use('TEEN'); TN = dress(Char(skin=SKN, top='#3f8f6a', legs='#2f3550', shoe='#f4f0e6', eye='#2b1a12', nose=1.0)); afro(TN, .8); hood(TN, '#357a5a')
use('STEVE'); ST = dress(Char(skin=SKN, top='#f6f2ea', legs='#20222e', shoe='#e8463a', eye='#2b1a12', nose=1.05, sleeve='#c23a3a')); braids(ST)
shell(bodyprof(1.0, .04, .62), -pi * .28, pi * 1.28, mat('#c23a3a', .5), ST.body, (0, 0, ST.h0 - .1), grow=.035)
tube([(.17 * math.sin(a), -.03 - .27 * abs(math.cos(a)) , ST.nz - .1 - .1 * math.cos(a)) for a in [lerp(-1.4, 1.4, i / 16) for i in range(17)]], .014, mat(GOLD, .25, metal=.8), ST.body)
SHD = empty((0, -.33, .47), ST.head); SHD.rotation_euler = (-.75, 0, 0); [box((.29, .04, .16), (x * .17, 0, 0), mat('#101016', .12), SHD, bev=.05) for x in (-1, 1)]; box((.1, .03, .03), (0, 0, .03), mat('#101016', .2), SHD, bev=.01)
use('TEARS'); TR = [ball((.03, .02, .045), (0, 0, 0), mat('#bfe6ff', .08, .7), ST.head) for _ in range(6)]
def tears(t, on):
    for i, o in enumerate(TR):
        sg = -1 if i % 2 else 1; u = (t * .55 + (i // 2) / 3 + .17 * (i % 2)) % 1; x, z = sg * (.2 + .05 * u), .0 - .42 * u; o.location = (x, ST.surf(x, z) - .02, z); q = max(.001, on * min(1, u * 6, (1 - u) * 6)); o.scale = (.036 * q, .024 * q, .055 * q); o.hide_render = on < .02
use('GTR'); GT = guitar('#e8743a')
def strum(c, t, sp=9., gz=0.):
    """guitar across the body, neck to the right of frame"""
    GT.parent = c.body; GT.location = (-.16, -.44, c.h0 + .22 + gz); GT.rotation_euler = (0, -.32, .0); return dict(L=(-.12, -.56, c.h0 + .3 + gz + .07 * math.sin(t * sp)), R=(.62, -.5, c.h0 + .5 + gz + .02 * math.sin(t * 4)))
use('NOTES'); NT = [note(c) for c in (PNK, YEL, '#9fb8ff', PNK, YEL, '#ffffff', '#9fb8ff', PNK)]
def notes(t, c, r=.6, k=1., h=1.1, on=1.):
    for i, n in enumerate(NT):
        u = (t * .4 + i / len(NT)) % 1; a = i * 2.4 + t * .8; n.location = V(*c) + V((r + .5 * u) * math.cos(a), .2 * math.sin(a), h * u); q = max(.001, .34 * k * on * math.sin(pi * u) ** .5); n.scale = (q, q, q); n.rotation_euler = (0, .3 * math.sin(t * 3 + i), 0)
def sing(t, sp=9., k=1.): m = .5 + .5 * math.sin(t * sp); return dict(open=(.3 + .7 * m) * k, wide=.12 + .03 * m, smile=.35)

# ---------------------------------------------------------------- the car, parked at sunset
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
def cloudy(x, y, z, k, col='#fff0e6', e=.5):
    for a, b, r in ((0, 0, 1), (-.9, -.15, .7), (.9, -.12, .75), (.35, .32, .7)): ball((r * k, .3, r * k * .7), (x + a * k, y, z + b * k), mat(col, 1, e))
use('CAR'); CR = car('#2f9a8a'); CR.rotation_euler = (0, 0, .0); box((90, .1, 60), (0, 40, 10), mat('#ff9a6a', 1, .6), bev=0); box((90, 90, .1), (0, 0, -.05), mat('#8a5a6a', .8), bev=0); ball((5, .1, 5), (1.5, 38, 7.0), mat('#ffe08a', .6, 1.7))
[palm(x, y, h, i) for i, (x, y, h) in enumerate(((-3.2, 7, 5.2), (3.6, 9, 6.2), (-5.5, 13, 7), (6, 15, 7.6)))]; [cloudy(x, 34, z, k, '#ffc0a8') for x, z, k in ((-5, 14, 2), (6, 17, 2.4), (-3, 21, 1.7))]
area((-3, -5, 4), (0, 0, 1.4), 230, 2.4, '#ffd9b8'); area((3.4, 3.4, 3.6), (0, 0, 1.4), 320, 2, '#ffb070'); CIN = area((0, -1.2, 1.35), (0, .4, 1.6), 16, .6, '#ffe2c0'); area((.2, .15, 2.05), (.2, .9, 1.4), 9, .5, '#ffe2c0')

# ---------------------------------------------------------------- the cinema
use('CINE'); box((30, .1, 20), (0, 9, 6), mat('#6a2450', .95, .12), bev=0); box((30, 40, .1), (0, 0, -.05), mat('#3a1830', .9), bev=0); box((6.6, .1, 4.9), (0, 7.3, 4.55), mat('#1c2a6a', .5, .9), bev=0); [box((.9, .5, 6.4), (x * 3.7, 7.3, 3.4), mat('#a8283a', .8, noise=.1), bev=.2) for x in (-1, 1)]
CRD = [(text(w, (0, 7.2, 0), mat('#ffffff', .5, 2.2), z * 1.45, font=FONT, ext=.005)) for w, z in (('DIRECTED BY', .22), ('A BIG NAME', .34), ('STARRING', .22), ('LOTS OF PEOPLE', .34), ('END SONG', .22), ('OH YEAH?', .62), ('STEVE LACY', .36), ('WITH THANKS', .22), ('TO EVERYONE', .34))]
SEAT = []
for r in range(3):
    for i in range(7): x = (i - 3) * 1.0 + (r % 2) * .5; y = 1.2 + r * 1.5; box((.86, .3, 1.0), (x, y, .95 + r * .0), mat('#c2303f', .7), bev=.14)
AUD = []
for i, (x, y, c, sk) in enumerate(((-1.5, 2.3, '#4a2a18', '#d99a72'), (1.5, 2.3, '#1b1110', '#8a5636'), (-2.0, .8, '#d9a53a', '#f0c49c'), (2.0, .8, '#a8501e', '#e8ab84'), (.55, 3.9, '#20130f', '#b97a52'), (-.5, 3.9, '#5a3018', '#f0c49c'))): e = empty((x, y, 1.72)); ball((.4, .38, .43), (0, 0, 0), mat(c, .9, noise=.1), e); ball((.09, .05, .12), (-.4, 0, -.03), mat(sk, .6), e); ball((.09, .05, .12), (.4, 0, -.03), mat(sk, .6), e); ball((.42, .28, .4), (0, 0, -.75), mat(rnd.choice((BLU, TEAL, PNK, YEL)), .8), e); AUD.append(e)
SCL = area((0, 6.9, 4.2), (0, 0, 1.4), 900, 3.2, '#a9c0ff'); area((-2.6, -2.5, 4), (0, 1, 1.5), 90, 2, '#ff8a9a'); CBM = area((-1.2, -3.6, 3.2), (0, 1.0, 1.4), 190, 1.5, '#ffb0a0'); PCN = empty(); lathe([(.13, 0), (.17, .3)], (0, 0, 0), mat('#ffffff', .6), PCN); lathe([(.135, .06), (.16, .22)], (0, 0, 0), mat('#e8283a', .6), PCN, sc=(1.02, 1.02, 1)); [ball(.05, (rnd.uniform(-.12, .12), rnd.uniform(-.12, .12), .32 + rnd.uniform(0, .06)), '#fff3c0', PCN) for _ in range(22)]

# ---------------------------------------------------------------- home, Compton
use('HOME'); box((90, .1, 60), (0, 40, 10), mat('#5fc4ff', 1, .5), bev=0); box((60, 60, .1), (0, 10, -.05), mat('#7ac46a', .95, noise=.08), bev=0); box((1.7, 14, .03), (0, -4, .01), mat('#e8dcc8', .9), bev=0)
box((5.2, 2.6, 2.7), (0, 3.6, 1.35), mat('#ffd08a', .9, noise=.05), bev=.05); add(mesh([(-3, 1.6, 2.65), (0, 1.6, 4.1), (3, 1.6, 2.65), (-3, 5.2, 2.65), (0, 5.2, 4.1), (3, 5.2, 2.65)], [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5)], mat('#c25a4a', .9, noise=.1), False)); box((3.4, 1.5, .18), (0, 1.6, .09), mat('#d8b890', .8), bev=.04); DOR = box((.85, .08, 1.85), (0, 2.28, 1.05), mat('#3f7fc0', .6), bev=.03)
for x in (-1.55, 1.55): box((1.05, .06, .95), (x, 2.29, 1.5), '#ffffff', bev=.03); box((.88, .06, .78), (x, 2.26, 1.5), mat('#bfe6ff', .15, .4), bev=.01); box((.05, .07, .78), (x, 2.24, 1.5), '#ffffff', bev=0)
palm(-3.4, 5.6, 5.4, 2); palm(3.7, 6.5, 6.2, 5); [cloudy(x, 34, z, k, '#ffffff', .4) for x, z, k in ((-5, 13, 2), (5.5, 16, 2.4), (-2, 21, 1.7))]; [ball((.5, .4, .42), (x, 2.0, .3), mat('#3f9a4a', .95, noise=.12)) for x in (-2.4, 2.4)]; sun((.8, .15, .5), 2.6, '#fff0d0'); area((-2.4, -5, 3.6), (0, 0, 1.2), 210, 2.4, '#fff2e0')
MM = dress(Char(skin='#8a5232', top='#3fb0c4', legs='#3fb0c4', shoe='#ffffff', eye='#2b1a12', nose=.9, fat=1.02)); cap_hair(MM.head, HR_).scale = (.5, .475, .55); ball((.27, .25, .25), (0, .2, .58), mat(HR_, .8, noise=.1), MM.head); box((.16, .02, .11), (.14, -.31, MM.h0 + .3), '#ffffff', MM.body, bev=.01); tube(bez((-.17, -.16, MM.nz - .16), (0, -.42, MM.nz - .38), (.17, -.16, MM.nz - .16), 14), .02, '#2b2f3a', MM.body)
DD = dress(Char(skin='#c98f62', top='#4a6a8a', legs='#4a4238', shoe='#3a2a20', eye='#2b1a12', nose=1.05, tall=1.05)); cap_hair(DD.head, HR_).scale = (.49, .465, .53)
use('FRAME'); box((60, .1, 40), (0, 2.0, 0), mat('#5a6fa8', .95), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#8a6a5a', .8), bev=0); box((1.7, .8, .1), (0, .9, .95), mat('#8a5a3c', .6), bev=.03); [box((.1, .1, .95), (x, .9, .47), mat('#8a5a3c', .6), bev=.02) for x in (-.7, .7)]
PH = empty((0, .95, 1.0)); box((.95, .06, 1.15), (0, 0, .58), mat(GOLD, .3, metal=.6), PH, bev=.04); box((.77, .03, .97), (0, -.03, .58), mat('#bfe0e8', .6), PH, bev=.01); ball((.2, .03, .23), (0, -.05, .7), mat('#c98f62', .6), PH); ball((.215, .03, .12), (0, -.045, .85), mat(HR_, .8), PH); ball((.32, .025, .2), (0, -.045, .27), mat('#4a6a8a', .8), PH); [ball((.018, .02, .026), (x, -.08, .72), '#16110f', PH) for x in (-.07, .07)]; tube(bez((-.07, -.085, .62), (0, -.09, .58), (.07, -.085, .62), 8), .01, '#5a2a1a', PH)
cyl(.05, .3, (.62, .8, 1.15), '#fff6e0'); FLM = ball((.03, .03, .065), (.62, .8, 1.37), mat('#ffb03a', .4, 9)); FLL = area((.62, .3, 1.5), (0, .9, 1.5), 26, .3, '#ffb060'); area((-2.4, -3, 3.8), (0, .5, 1.2), 100, 1.6, '#a9c0ff'); area((2.2, -2.4, 2.4), (0, .5, 1.1), 60, 1.2, '#ffd0a0')

# ---------------------------------------------------------------- the wedding
use('WED'); box((60, .1, 40), (0, 5, 0), mat('#ff9fc0', 1, .05), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#f0b8a0', .5), bev=0); box((3.6, 1.9, .3), (0, .4, .15), mat('#ffffff', .5), bev=.05)
[ball(.17 + .07 * rnd.random(), (1.75 * math.cos(a) + rnd.uniform(-.08, .08), 1.5 + rnd.uniform(-.1, .1), .3 + 3.1 * math.sin(a)), mat(rnd.choice(('#ffffff', '#ff9ac0', '#ff6f9a', '#ffe0ea', '#8fd08a')), .8, noise=.1)) for a in [pi * i / 44 for i in range(45)]]
FLG = [add(mesh([(-.16, 0, 0), (.16, 0, 0), (0, 0, -.34)], [(0, 1, 2)], mat((PNK, YEL, TEAL, '#ffffff')[i % 4], .8, .2), False), (-3 + i * .43, 3.6, 4.5 - .5 * math.cos((i - 7) * .3))) for i in range(15)]
WDM = mic(1.05); area((-3, -4, 4.6), (0, 0, 1.2), 210, 2.2, '#fff2e6'); area((3, -2.4, 3), (0, .3, 1.3), 110, 1.6, '#ff9ac0'); area((0, 3, 5.5), (0, 4.6, 2.5), 160, 3, '#fff0f0')
BRD = dress(Char(skin='#9a5f3e', top='#ffffff', robe=True, eye='#2b1a12', nose=.9)); afro(BRD, .9); lathe([(.5, -.95), (.53, -.4), (.45, .2), (.25, .5)], (0, .2, .06), mat('#ffffff', .4, .15), BRD.head, sc=(1, .8, 1)); [ball(.07, (.38 * math.sin(a), -.12 - .3 * math.cos(a) * .6, .62), '#ff9ac0', BRD.head) for a in (-.9, -.45, 0, .45, .9)]
GRM = dress(Char(skin='#7a4a30', top='#2a3050', legs='#2a3050', shoe='#15131a', eye='#2b1a12')); cap_hair(GRM.head, HR_).scale = (.49, .465, .53); [ball((.08, .03, .055), (x * .08, -.3, GRM.nz - .2), mat('#e8283a', .6), GRM.body) for x in (-1, 1)]
BAD = [note(c, .4) for c in ('#e8463a', '#7a4fd0', '#e8463a', '#3a3a4a', '#7a4fd0', '#e8463a')]

# ---------------------------------------------------------------- the bedroom
use('BED'); box((14, .1, 10), (0, 2.4, 3), mat('#2f3a7a', .95), bev=0); box((14, 14, .1), (0, 0, -.05), mat('#4a3a5a', .8), bev=0); box((4.2, 1.8, .5), (0, .9, .3), mat('#5a3a2a', .7), bev=.05); box((4.0, 1.75, .3), (0, .85, .62), mat('#e8743a', .9, noise=.08), bev=.13); box((1.1, .7, .3), (-1.35, 1.7, .95), mat('#fff0e0', .9), bev=.13)
WIN = empty((1.05, 2.33, 2.75)); box((1.5, .08, 1.5), (0, 0, 0), '#fff0e0', WIN, bev=.04); box((1.3, .08, 1.3), (0, -.02, 0), mat('#1b2a6a', .3, .5), WIN, bev=0); ball((.2, .03, .2), (.3, -.07, .3), mat('#fff3c8', .5, 2.5), WIN); [ball(.018, (rnd.uniform(-.6, .6), -.07, rnd.uniform(-.6, .6)), mat('#ffffff', .5, 6), WIN) for _ in range(16)]; [box(z, (0, -.08, 0), '#fff0e0', WIN, bev=.01) for z in ((.06, .06, 1.3), (1.3, .06, .06))]
[(box((.8, .03, 1.05), (x, 2.33, z), mat(c, .8), rot=(0, r, 0), bev=.01), ball((.2, .02, .2), (x, 2.3, z + .1), mat(d, .7))) for x, z, c, d, r in ((-.55, 2.75, PNK, YEL, .05), (-1.55, 2.6, TEAL, '#ffffff', -.06))]
[ball(.05, (-2.6 + i * .37, 2.2, 3.95 - .18 * abs(math.sin(i * .8))), mat((YEL, PNK, '#9fe0ff')[i % 3], .4, 7)) for i in range(15)]; area((-2.4, -3, 3.6), (0, .4, 1.2), 150, 1.6, '#ffc890'); area((2.4, -1.6, 2.8), (0, .4, 1.2), 100, 1.3, '#8fa8ff'); PHG = area((.35, -1.0, 1.25), (0, .1, 1.7), 10, .3, '#bfe6ff')
def phone_(k=1., par=None):
    e = empty(par=par); e.scale = (k, k, k); box((.72, .09, 1.42), (0, 0, 0), mat('#f0f0f4', .25), e, bev=.08); box((.63, .02, 1.08), (0, -.045, .02), mat('#141a34', .1, .4), e, bev=.01); cyl(.065, .02, (0, -.045, -.62), mat('#d0d2da', .3), e, (pi / 2, 0, 0)); box((.16, .02, .02), (0, -.045, .635), '#3a3a44', e, bev=.005)
    b = [box((.045, .02, 1), (-.24 + i * .06, -.058, .02), mat((PNK, YEL, '#7affc0')[i % 3], .4, 2.6), e, bev=0) for i in range(9)]
    c = (.12, .28); R = random.Random(3); m = mat('#ffffff', .4, 1.6)
    for i in range(13):
        a = 2 * pi * i / 13 + R.uniform(-.2, .2); p = [(c[0], -.062, c[1])]; L = 0
        while L < 1.3:
            L += .13; a += R.uniform(-.25, .25); x, z = c[0] + L * math.cos(a), c[1] + L * math.sin(a)
            if abs(x) > .31 or abs(z - .02) > .53: break
            p.append((x, -.062, z))
        len(p) > 1 and tube(p, .0045, m, e)
    for r in (.07,): tube([(c[0] + r * (1 + .15 * R.random()) * math.cos(a), -.062, c[1] + r * (1 + .15 * R.random()) * math.sin(a)) for a in [2 * pi * i / 9 for i in range(10)]], .004, m, e)
    return e, b
def eq(b, t):
    for i, o in enumerate(b): h = .1 + .5 * abs(math.sin(t * (5 + i * .37) + i * 1.3)) * abs(math.sin(t * 1.9 + i)); o.scale = (1, 1, h)
PB, PBB = phone_(.36); PB.location = (.75, -.12, .98); PB.rotation_euler = (-.35, 0, -.25)
use('PHONE'); box((30, .1, 20), (0, 2.6, 0), mat('#e8743a', 1), bev=0); PC, PCB = phone_(1.9); area((-2.6, -4, 3.6), (0, 0, 0), 230, 1.4, '#ffe6d0'); area((2.8, -2, 1), (0, 0, 0), 110, 1.4, '#9fb8ff')

# ---------------------------------------------------------------- the nomination, then the museum
use('NOM'); box((60, .1, 40), (0, 4, 0), mat('#7a1f3a', 1), bev=0); [box((.62, .3, 12), (-6 + i * .7, 3.6, 5), mat('#a8283f' if i % 2 else '#8f2038', .7), bev=.14) for i in range(18)]; box((60, 40, .1), (0, 0, -.05), mat('#5a2a2a', .3), bev=0); spot((-2.5, -4, 6), (0, 0, 1.2), 900, '#fff0d0', .7); area((2.6, -3, 3), (0, 0, 1.3), 150, 1.5, '#ffd0a0')
ENV = empty(); box((1.5, .05, .95), (0, 0, 0), mat('#ffe9b0', .5), ENV, bev=.02); box((1.38, .03, .83), (0, -.03, 0), mat('#fffaf0', .6), ENV, bev=.01); text('GRAMMY', (0, -.05, .17), mat('#b8862a', .4), .3, ENV, font=FONT); text('NOMINEE', (0, -.05, -.17), mat('#b8862a', .4), .24, ENV, font=FONT)
AG = [text(str(n), (0, 0, 0), mat(GOLD, .3, .5, metal=.3), 1.1, font=FONT, ext=.06) for n in (17,)]; CNF = [box((.07, .012, .045), (0, 0, 0), mat(rnd.choice((PNK, YEL, TEAL, '#ffffff', '#7a4fd0')), .5, .4), bev=0) for _ in range(70)]
def confetti(t, w=2.4, y0=-1.5, y1=2, z=5):
    for i, o in enumerate(CNF): R = random.Random(i); f = (t * (.28 + .12 * R.random()) + R.random()) % 1; o.location = (R.uniform(-w, w) + .2 * math.sin(t * 2 + i), R.uniform(y0, y1), z * (1 - f)); o.rotation_euler = (t * 4 + i, t * 3 + i * 2, i)
use('MUS'); box((60, .1, 40), (0, 3.4, 0), mat('#4fb3a6', .95), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#c8a882', .25), bev=0); [(box((.7, .4, 7), (x, 3.0, 3), mat('#f4f0e4', .8), bev=.1), box((1.0, .6, .3), (x, 2.9, .15), mat('#f4f0e4', .8), bev=.05)) for x in (-2.3, 2.3)]; box((1.0, .8, 1.25), (0, .9, .62), mat('#ffffff', .6), bev=.03)
PM, PMB = phone_(.62, empty((0, .9, 1.82))); box((.95, .75, 1.15), (0, .9, 1.83), mat('#e6f6ff', glass=.12), bev=.01); box((.62, .03, .22), (0, .48, 1.0), mat(GOLD, .3, metal=.6), bev=.01); text("STEVE'S PHONE", (0, .46, 1.0), '#3a2a10', .072, font=FONT, ext=.002)
[(cyl(.04, .95, (x, -.35, .47), mat(GOLD, .3, metal=.7)), ball(.075, (x, -.35, .98), mat(GOLD, .3, metal=.7)), cyl(.16, .04, (x, -.35, .02), mat(GOLD, .3, metal=.7))) for x in (-1.25, 1.25)]; tube(bez((-1.25, -.35, .9), (0, -.4, .45), (1.25, -.35, .9), 20), .04, mat('#a8283f', .7)); spot((0, -2.2, 5.5), (0, .9, 1.6), 420, '#fff2d6', .5); area((-3, -4, 4), (0, .5, 1.2), 170, 2, '#e6f0ff'); area((3, -3, 3), (0, .5, 1.2), 110, 2, '#ffe8c8')

# ---------------------------------------------------------------- number one
use('ONE'); box((60, .1, 40), (0, 4, 0), mat('#ffb62e', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#ffcf5a', .6), bev=0); [box((.55, .06, 14), (0, 3.8, 1.5), mat('#ffd06a', 1), rot=(0, a, 0), bev=0) for a in [pi * i / 9 for i in range(9)]]; cyl(1.0, .1, (0, 3.75, 1.5), mat('#ffe29a', 1), None, (pi / 2, 0, 0)); box((1.7, 1.2, 1.1), (0, .4, .55), mat('#7a4fd0', .5), bev=.06); text('1', (0, -.22, .56), mat('#ffffff', .4, .3), .95, font=FONT, ext=.03)
[(box((1.5, 1.1, h), (x, .5, h / 2), mat('#9a74e8', .5), bev=.06)) for x, h in ((-1.65, .7), (1.65, .5))]; area((-3, -4, 5), (0, 0, 1.6), 330, 2, '#fff2dc'); area((3, -2.4, 3), (0, .3, 1.6), 170, 1.7, '#ffd9f0')
MCS = []
for i in range(9): e = mic(.01); MCS.append((e, i))
HND = []
for i in range(9):
    e = empty(); c = rnd.choice((BLU, PNK, TEAL, '#e8463a', '#3a3f6a')); sk = mat(rnd.choice(('#f0c49c', '#8a5636', '#b97a52', '#e8ab84')), .6); tube([(0, 0, -1.6), (0, 0, -.25)], .12, mat(c, .8), e); ball((.13, .1, .15), (0, 0, -.12), sk, e); cyl(.04, .3, (0, -.02, .12), mat('#26262b', .4), e, r2=.055); ball(.1, (0, -.02, .32), mat(rnd.choice(('#9aa0a8', '#e8463a', '#3d62e0')), .5), e); HND.append(e)
CN1 = CNF

# ---------------------------------------------------------------- the calendar
use('CAL'); box((60, .1, 40), (0, 3, 0), mat('#2fb8a8', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#5fd0c0', .7), bev=0); CL = empty((0, .8, 0)); box((2.5, .16, 2.9), (0, 0, 1.75), mat('#ffffff', .6), CL, bev=.05); box((2.5, .2, .62), (0, -.02, 2.95), mat('#e8463a', .5), CL, bev=.05); [cyl(.05, .34, (x, -.02, 3.28), mat('#d0d2da', .3, metal=.7), CL) for x in (-.8, 0, .8)]
APR = [text('APRIL', (0, -.13, 2.95), '#ffffff', .46, CL, font=FONT), text('20', (0, -.1, 1.75), '#22305a', 1.35, CL, font=FONT)]; XX = [box((2.1, .08, .2), (0, -.16, 1.72), mat('#e8283a', .5, .3), CL, (0, a, 0), .05) for a in (.72, -.72)]
YRS = [[text(a, (0, -.13, 2.95), '#ffffff', .42, CL, font=FONT), text(b, (0, -.1, 1.75), '#22305a', .8, CL, font=FONT)] for a, b in (('STILL', '2024'), ('STILL', '2025'), ('STILL', '2026'))]; PGS = [box((2.3, .015, 2.2), (0, 0, 0), '#ffffff', bev=0) for _ in range(5)]; area((-3, -4, 4.6), (0, 0, 1.6), 310, 2, '#fff2e0'); area((3, -2.4, 3), (0, .3, 1.6), 150, 1.7, '#bfffe8')

# ---------------------------------------------------------------- the broken heart, then the label
use('HRT'); box((60, .1, 40), (0, 4, 0), mat('#2f3f86', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#3a4a90', .35), bev=0); area((-3, -4, 4.6), (0, 0, 1.6), 200, 2, '#a9b8ff'); area((3, -2.4, 3), (0, .3, 1.6), 130, 1.7, '#ff9ac0')
def hpts(): return [(1.35 * .0625 * 16 * math.sin(a) ** 3, 1.35 * .0625 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * pi * i / 60 for i in range(61)]]
ZIG = [(0, .3), (.17, .05), (-.15, -.25), (.13, -.55), (-.1, -.85), (0, -1.43)]; HF = []
for sg in (1, -1):
    p = [(sg * x, z) for x, z in hpts()[:31]]; poly = p + ZIG[::-1][1:-1]; e = empty(); o = add(mesh([(x, 0, z) for x, z in poly], [tuple(range(len(poly)))], mat('#ff3a5f', .35, .15), False), par=e); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .4; m.offset = 0; HF.append(e)
RN = [cyl(.01, .36, (0, 0, 0), mat('#c8d8ff', .3, .9), bev=0) for _ in range(90)]
use('LAB'); box((60, .1, 40), (0, 3.4, 0), mat('#ff9a4a', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#c86a3a', .7), bev=0); [(cyl(.52, .05, (x, 3.3, z), mat('#e8b84a', .25, metal=.7), None, (pi / 2, 0, 0)), cyl(.15, .07, (x, 3.28, z), '#ffffff', None, (pi / 2, 0, 0))) for x, z in ((-1.35, 3.7), (0, 3.95), (1.35, 3.7))]
box((3.4, .9, .1), (0, .75, 1.0), mat('#5a3a5a', .4), bev=.03); [box((.12, .7, .95), (x, .75, .5), mat('#5a3a5a', .4), bev=.02) for x in (-1.5, 1.5)]; area((-3, -4, 4.6), (0, 0, 1.6), 290, 2, '#fff2e0'); area((3, -2.4, 3), (0, .3, 1.6), 160, 1.7, '#ffc0d0')
EX = []
for i, (sk, col, h) in enumerate((('#f0c49c', '#3a5a9a', '#c8a03a'), ('#e8ab84', '#4a4a5a', '#8a8a92'), ('#8a5636', '#a83a6a', HR_))): c = dress(Char(skin=sk, top=col, legs='#2b2f4a', nose=(1.2, 1.35, .95)[i], fat=(1, 1.2, .95)[i]), h); cap_hair(c.head, h).scale = (.49, .465, (.54, .5, .56)[i]); EX.append(c)
SMY = empty(); cyl(.42, .05, (0, 0, .1), mat(YEL, .5, .3), SMY, (pi / 2, 0, 0)); [ball((.045, .03, .08), (x, -.04, .2), '#22160a', SMY) for x in (-.13, .13)]; tube(bez((-.22, -.045, .02), (0, -.045, -.25), (.22, -.045, .02), 14), .028, '#22160a', SMY); cyl(.03, .6, (0, .02, -.55), '#ffffff', SMY)

# ---------------------------------------------------------------- the title
use('TTL'); box((60, .1, 40), (0, 5, 0), mat('#5a2fd8', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#6a40e0', .5), bev=0); area((-3, -4, 5), (0, 0, 1.8), 190, 2.2, '#fff0e6'); area((3, -2.4, 3.4), (0, .3, 1.8), 120, 1.7, '#ff9ad0'); area((0, 2.6, 6), (0, 5, 2.6), 90, 3, '#b8a0ff')
OY = text('OH\nYEAH', (-.12, 2.2, 3.45), mat('#ffc800', .4, .25), 1.45, font=FONT, ext=.14); QM = empty((0, 2.0, 2.9)); text('?', (0, 0, 0), mat('#ff4f8f', .4, .3), 1.45, QM, font=FONT, ext=.16)

# ---------------------------------------------------------------- shots
SKY = dict(CAR=('#ff9a6a', '#ffd0a0', .55), CINE=('#2a1430', '#3a1a3a', .35), HOME=('#7fd0ff', '#d8f0ff', .6), FRAME=('#4a5a90', '#6a6a90', .4), WED=('#ffd8e4', '#fff0e0', .6), BED=('#2a2f6a', '#4a3a6a', .45), PHONE=('#ff9a6a', '#ffd0a0', .5), NOM=('#5a1f3a', '#7a3a3a', .4), MUS=('#e0ecec', '#fff0e0', .55), ONE=('#ffd06a', '#ffe6b0', .6), CAL=('#7fe0d0', '#d0fff0', .55), HRT=('#2f3f86', '#5a5a9a', .5), LAB=('#ffb06a', '#ffe0c0', .55), TTL=('#8a6aff', '#c0a8ff', .55))
def scene(n, *who): show(n, *who); world(*SKY[n])
def kidpose(t, **k):
    k['lid'] = k.get('lid', .05) - .16 if k.get('lid', .05) < .6 else k['lid']; KD.pose(**{**dict(t=t, lid=.05, brow=(.9, -.2), mouth=dict(smile=.7, wide=.12)), **k})
def cine(t, cam_u, kid=True, off=0.):
    scene('CINE', 'KID'); q = t - off
    for i, o in enumerate(CRD): o.location.z = 3.0 + q * .85 - (i - 1) * .75 - (i // 2) * .32
    for i, o in enumerate(CRD): vis(o, 2.35 < o.location.z < 6.75)
    SCL.data.energy = 900 + 90 * math.sin(t * 5); kidpose(t, loc=(0, .75, .42), rz=pi + 2.1 * ss(cam_u, .15, .42), head=(.9 * ss(cam_u, .15, .42), -.05, 0), R=(.3, -.5, .95), L=(-.25, -.5, .95)); PCN.parent = KD.body; PCN.location = (.03, -.62, .78)
def incar(t, cry=0., press=9e9, kid=True):
    scene('CAR', 'STEVE', 'TEARS', 'KID'); ST.root.parent = CR; ST.root.scale = [.82] * 3; KD.root.parent = CR; tears(t, cry)
    kidpose(t, loc=(.1, .95, .62), head=(-.12 + .1 * math.sin(t * 1.3), 0, .05), L=(-.35, -.2, 1.0), R=(.35, -.2, 1.0)); p = ss(t, press - .3, press) * (1 - ss(t, press + .15, press + .5))
    ST.pose(loc=(-.38, .15, .15), rz=0, t=t, head=(.12 + .04 * math.sin(t * 1.7), .1 * cry - .04, .1 * math.sin(t * .9)), look=(.15, -.05), lid=.12 + .38 * cry, low=.3 * cry, brow=(.7, .9 * cry), mouth=dict(open=.0 if cry < .5 else .1 + .12 * abs(math.sin(t * 6)), smile=.25 - .4 * cry + .5 * cry * (math.sin(t * .8) > 0), wide=.12), L=(-.22, -.66, 1.16), R=(.22 + .22 * p, -.66 - .03 * p, 1.16 - .02 * p))
def s0(t, l, d, u):
    n = W(0, 'But') - .1; v = W(0, 'cried') - .15
    if t < n: k = cl(t / n); cine(t, k, off=-1.35 + 0); look(cam, V(.6, -4.0, 1.9).lerp(V(.3, -2.6, 1.95), ss(k)), (0, 3, 2.45), 30, t=t, dof=(0, 1, 1.6))
    else: q = (t - n) / (d - n); incar(t, ss(t, v, v + .5)); look(cam, V(.8, -4.9, 1.75).lerp(V(.45, -3.2, 1.62), ss(q)), (-.15, 0, 1.55), 34, t=t, dof=(-.38, -.2, 1.5))
def s1(t, l, d, u): incar(t, .6); vis(CR, True); look(cam, V(.1, -1.7, 1.78).lerp(V(.1, -.75, 1.75), ss(l, 0, d * .7)), (.1, 1.2, 1.6), 36, t=t, dof=(.02, .75, 1.6)); vis(ST.root, l < 0)
def s2(t, l, d, u):
    m = W(2, 'His') - .1; h = W(2, "hardly") - .15; g = W(2, 'And') - .1; x = W(2, 'dies') - .1
    if t < g:
        scene('HOME', 'KID', 'GTR'); a = ss(t, h, h + 1.1); f = t * 9
        kidpose(t, loc=(0, .2, 0), head=(-.6 * ss(t, m, m + .3) * (t < W(2, 'His', 1) - .1) + .75 * ss(t, W(2, 'His', 1) - .1, W(2, 'His', 1) + .25), -.12, 0), brow=(.9 - .3 * a, .7 * a), mouth=dict(smile=lerp(.9, -.5, a), wide=.12), **strum(KD, t, 0)); 
        MM.pose(loc=(-.95, .3, 0), rz=.15, t=t, head=(.2, .05, .05), mouth=dict(smile=.9, wide=.13), lid=.15, brow=(.8, 0), R=(.62, -.15, 1.02), L=(-.42, -.3, 1.0 + .5 * ss(t, m, m + .3) + .06 * math.sin(t * 9) * (t > m)))
        DD.pose(loc=(.98 + 3.0 * a, .35, 0), rz=-.1 + 1.5 * ss(t, h - .1, h + .2), t=t, head=(-.2 * (1 - a), 0, 0), mouth=dict(smile=.3 * (1 - a), wide=.1), lid=.25, feet=[(-.15, .25 * math.sin(f) * (0 < a < 1), 0), (.15, -.25 * math.sin(f) * (0 < a < 1), 0)])
        look(cam, V(0, -7.6, 1.9).lerp(V(0, -5.6, 1.75), ss((t - A(2)) / (g - A(2)))), (0, 0, 1.45 + .5 * (1 - ss(t, A(2), A(2) + 1.4))), 34, t=t, dof=(0, .2, 1.3))
    else:
        k = ss(t, x, x + .5); scene('FRAME', 'KID'); FLM.scale = (.03, .03, .065 * (1 + .15 * math.sin(t * 17))); FLL.data.energy = 26 + 4 * math.sin(t * 13); kidpose(t, loc=(-.45, -.15, .0), rz=pi - .75, head=(-.15, .05 + .2 * k, .1 * k), lid=.35, brow=(.6, .9), mouth=dict(smile=-.5, wide=.09), L=(-.3, -.2, .55), R=(.3, -.2, .55)); q = (t - g) / (E(2) + .3 - g); look(cam, V(.75, -3.9, 1.6).lerp(V(.45, -3.0, 1.6), q), (-.08, .6, 1.4), 34, t=t, dof=(0, .9, 1.5))
def s3(t, l, d, u):
    w = W(3, 'He') - .1; b = W(3, "He's") - .1
    if t < w: scene('HOME', 'KID', 'GTR', 'NOTES'); [vis(c.root, False) for c in (MM, DD)]; kidpose(t, loc=(0, .4, 0), rz=.1 * math.sin(t * 4), bob=.05 * abs(math.sin(t * 8)), head=(.1 * math.sin(t * 4), -.1, .12 * math.sin(t * 4)), lid=.75, mouth=dict(smile=1, wide=.14), **strum(KD, t, 14)); notes(t, (0, 0, 1.0), .7, 1, 1.3); look(cam, (.3 - .5 * u, -3.9 + .5 * l, 1.2), (0, .3, 1.12), 34, t=t, dof=(0, 0, 1.2))
    else:
        scene('WED', 'KID', 'GTR'); k = ss(t, b - .15, b + .1); [setattr(o, 'rotation_euler', (.2 * math.sin(t * 3 + i), 0, 0)) for i, o in enumerate(FLG)]; WDM.location = (0, -.55, .3); kidpose(t, loc=(0, -.1, .3), rz=0, bob=.05 * abs(math.sin(t * 8)), head=(.12 * math.sin(t * 5), -.18, .15 * math.sin(t * 5)), lid=.85, brow=(1.2, -.6), mouth=sing(t, 11, 1.4), **strum(KD, t, 17))
        BRD.pose(loc=(-1.12, .7, .0), rz=.35, t=t, head=(.3, 0, .1 * k), lid=lerp(.1, .55, k), brow=(.9, .8 * k), mouth=dict(open=.35 * k, smile=lerp(.9, -.4, k), wide=.13), L=(lerp(-.4, -.62, k), -.2, lerp(.8, 1.75, k)), R=(lerp(.35, .6, k), -.25, lerp(.8, 1.75, k))); GRM.pose(loc=(1.15, .7, 0), rz=-.35, t=t, head=(-.3, -.05, -.12 * k), lid=lerp(.1, .95, k), brow=(.9, -.9 * k), mouth=dict(open=0, smile=lerp(.9, -.9, k), wide=.15), L=(lerp(-.36, -.6, k), -.2, lerp(.6, 1.75, k)), R=(lerp(.36, .6, k), -.25, lerp(.6, 1.75, k)))
        for i, n in enumerate(BAD): f = (t * .7 + i / 6) % 1; s_ = -1 if i % 2 else 1; n.location = (s_ * (.3 + 1.1 * f), -.7, 1.35 + 1.5 * f - .9 * f * f + .1 * math.sin(t * 20 + i)); n.rotation_euler = (0, 2.4 * f * s_ + .3 * math.sin(t * 25 + i), 0); q = .42 * math.sin(pi * f) ** .5 + .001; n.scale = (q, q, q)
        v = (t - w) / (E(3) + .3 - w); look(cam, V(0, -6.6, 1.9).lerp(V(0, -5.3, 1.75), ss(v)), (0, 0, 1.55), 34, t=t, dof=(0, -.2, 1.3))
def s4(t, l, d, u):
    p = W(4, 'Just') - .1
    if t < p:
        scene('BED', 'TEEN', 'GTR', 'KID', 'NOTES'); eq(PBB, t); TN.pose(loc=(-.2, .1, .28), rz=.12, t=t, sit=True, feet=[(-.2, -.62, -.28), (.2, -.62, -.28)], head=(-.05 + .1 * math.sin(t * 2.2), .1, .1 * math.sin(t * 4.4)), look=(.2, -.25), lid=.4, brow=(.7, 0), mouth=dict(smile=.5, wide=.1), **strum(TN, t, 9)); notes(t, (.1, -.2, 1.7), .6, .7, 1.1)
        kidpose(t, loc=(1.35, 1.15, .45), rz=-.3, head=(-.35, 0, .1 * math.sin(t * 4.4)), L=(-.3, -.3, .8), R=(.3, -.3, .8)); look(cam, (.55 - .6 * u * d / max(.1, p - A(4)), -4.9 + .5 * l, 1.75), (.1, .4, 1.55), 34, t=t, dof=(-.1, 0, 1.6))
    else: q = t - p; scene('PHONE'); eq(PCB, t); PC.location = (0, 0, -.25 + .35 * (1 - ss(q, 0, .35)) * -6); PC.rotation_euler = (.05 * math.sin(t * 1.4), .06 * math.sin(t * 1.1), -.35 + .5 * q / 2.4); c = ss(t, W(4, 'cracked') - .15, W(4, 'cracked') + .25); look(cam, V(0, -4.7, .1).lerp(V(.2, -3.1, .25), c), (.1 * c, 0, -.15 + .2 * c), 36, t=t, dof=(0, -.15, .1))
def s5(t, l, d, u):
    m = W(5, 'And') - .12
    if t < m:
        scene('NOM', 'TEEN', 'KID'); e = W(5, 'album') - .1; k = back(t, e, e + .4); confetti(t); AG[0].location = (0, 1.3, 3.35); q = back(l, .05, .45); AG[0].scale = [max(.001, q)] * 3; ENV.parent = TN.body; ENV.location = (0, -.62, .74); ENV.scale = [max(.001, k * .82)] * 3; TN.pose(loc=(0, 0, 0), t=t, bob=.05 * abs(math.sin(t * 7)) * k, head=(.05 * math.sin(t * 3), -.08, .08 * math.sin(t * 3.5)), lid=0 if k > .2 else .15, brow=(1.4, -.2), mouth=dict(open=.7 * cl(k), smile=.8, wide=.13), L=(lerp(-.4, -.6, cl(k)), -.6 * cl(k), lerp(.65, .76, cl(k))), R=(lerp(.4, .62, cl(k)), -.55 * cl(k), lerp(.65, .76, cl(k))))
        kidpose(t, loc=(1.05, 1.6, .0), rz=-.2, head=(-.2, -.1, 0), bob=.08 * abs(math.sin(t * 7)), L=(-.5, -.1, 1.45), R=(.5, -.1, 1.45)); look(cam, (.25 - .4 * u, -5.7 + .5 * l, 1.85), (0, .2, 1.95), 34, t=t, dof=(0, -.3, 1.4))
    else: v = (t - m) / (E(5) + .2 - m); scene('MUS', 'KID'); eq(PMB, t * .4); kidpose(t, loc=(.98, .35, 0), rz=-.75, head=(-.25, -.22, 0), look=(-.1, .2), lid=0, brow=(1.3, 0), mouth=dict(open=.35, wide=.09), L=(-.34, -.35, .95), R=(.34, -.2, .55)); look(cam, V(-.2, -5.2, 1.7).lerp(V(.15, -3.3, 1.8), ss(v)), (.12, .7, 1.45), 34, t=t, dof=(0, .7, 1.7))
def s6(t, l, d, u):
    e = W(6, 'Everyone') - .1; q = ss(t, e, e + .4); o = back(t, W(6, 'number') - .1, W(6, 'number') + .3); scene('ONE', 'STEVE', 'KID'); tears(t, 0); [setattr(o_, 'hide_render', False) for o_ in CNF]; [vis(m_, False) for m_, _ in MCS]
    ST.pose(loc=(0, .4, 1.1 + .25 * abs(math.sin(l * 6)) * (1 - q)), t=t, head=(.25 * math.sin(t * 5) * q, -.1 + .1 * q, .08), lid=lerp(.35, -.05, q), brow=(1.0 + .3 * q, .8 * q), mouth=dict(open=lerp(.6, 0, q), smile=lerp(.9, -.45, q), wide=.13), L=(-.6, -.15, lerp(1.95, 1.2, q)), R=(.6, -.15, lerp(1.95, 1.2, q)))
    for i, h in enumerate(HND): a = lerp(-1, 1, i / 8); h.location = (a * 1.55, -1.0 - .25 * (i % 2), lerp(-1.2, 1.35 + .35 * abs(a) + .12 * math.sin(t * 8 + i * 2), ss(t, e + i * .03, e + .4 + i * .03))); h.rotation_euler = (-.3, -a * .55, 0)
    kidpose(t, loc=(-1.62, .45, .72), rz=.3, head=(.35, -.15, 0), bob=.06 * abs(math.sin(t * 7)), L=(-.45, -.1, 1.4), R=(.45, -.1, 1.4)); look(cam, V(.2, -6.3, 2.0).lerp(V(0, -5.2, 2.05), u), (0, .2, 1.85), 34, t=t, dof=(0, .2, 2))
def s7(t, l, d, u):
    x = W(7, 'misses') - .1; f = x + .55; scene('CAL', 'STEVE', 'KID'); tears(t, 0); [vis(o, t < f) for o in APR + XX]; [setattr(o, 'scale', [max(.001, back(t, x + i * .14, x + .2 + i * .14))] * 3) for i, o in enumerate(XX)]; n = int((t - f) / .3); [[vis(o, t >= f and i == min(2, max(0, n))) for o in y] for i, y in enumerate(YRS)]
    for i, p in enumerate(PGS): q = (t - f - i * .22) / .7; vis(p, 0 < q < 1); p.location = (.4 * q + 2.2 * q * q * (1 if i % 2 else -1), .5 - 1.6 * q, 1.7 + 2.2 * q); p.rotation_euler = (-1.6 * q, .9 * q * (1 if i % 2 else -1), 0)
    k = ss(t, x, x + .3); ST.pose(loc=(.72, -.35, 0), rz=-.25, t=t, head=(-.5 + .4 * k, .1 * k, .1), lid=lerp(.15, .35, k), brow=(1.0, .8 * k), mouth=dict(open=0, smile=lerp(.7, -.6, k), wide=.11), L=(lerp(-.62, -.25, k), -.35, lerp(1.45, 1.72, k)), R=(.4, -.1, .65)); kidpose(t, loc=(-1.42, 1.25, .0), rz=.2, head=(.25, 0, .18), L=(-.3, 0, .6), R=(.35, -.3, .95)); look(cam, (-.2 + .3 * u, -5.9 + .6 * u, 1.85), (-.05, .2, 1.75), 34, t=t, dof=(0, 0, 1.6))
def s8(t, l, d, u):
    n = W(8, 'He') - .1; h = W(8, 'And') - .1
    if t < n:
        scene('HRT', 'STEVE', 'KID', 'TEARS'); b = W(8, 'broken') - .1; k = back(t, b, b + .25); f = max(0, t - b - .15); tears(t, .7 * ss(t, b + .2, b + .5))
        for i, e in enumerate(HF): sg = 1 if i == 0 else -1; e.location = (sg * (.0 + .28 * k + .1 * f), 1.3, 3.0 - .5 * f * f); e.rotation_euler = (0, sg * (.14 * k + .3 * f), 0); p = 1 + .05 * math.sin(t * 9) * (1 - cl(k)); e.scale = (p * .82, p, p * .82)
        for i, o in enumerate(RN): R = random.Random(i); q = (t * (1.6 + .5 * R.random()) + R.random()) % 1; o.location = (R.uniform(-3, 3), R.uniform(-1.5, 3), 5.6 * (1 - q))
        ST.pose(loc=(0, 0, 0), t=t, head=(0, .22, .1), lid=.45, brow=(.6, .95), mouth=dict(smile=-.7, wide=.1)); kidpose(t, loc=(1.05, .25, 0), rz=-.6, head=(-.3, -.2, 0), brow=(.7, .8), mouth=dict(smile=-.3, wide=.09), L=(-.62, -.2, .98)); look(cam, (0, -5.9 + .5 * l, 1.8), (.1, .2, 1.95), 34, t=t, dof=(0, -.2, 1.6))
    elif t < h:
        q = t - n; scene('LAB', 'STEVE', 'GTR', 'NOTES', 'KID'); tears(t, 0); vis(SMY, False); notes(t, (-.4, -.9, 1.7), .5, .8, 1.2)
        for i, c in enumerate(EX): c.pose(loc=((i - 1) * 1.05, 1.5, .1), t=t, head=((1 - i) * .15, .05, 0), lid=.3, brow=(.6, .5), mouth=dict(smile=-.35, wide=.1), L=(-.3, -.55, 1.02), R=(.3, -.55, 1.02))
        ST.pose(loc=(-.95, -.75, 0), rz=1.15, t=t, head=(.25, .12, .06 * math.sin(t * 3)), lid=.7, brow=(.6, .9), mouth=sing(t, 6, .7), **strum(ST, t, 6)); kidpose(t, loc=(1.2, -.35, 0), rz=.75, head=(-.3, -.1, 0)); look(cam, (.25 - .2 * q, -5.9, 2.0), (.05, .2, 1.65), 32, t=t, dof=(-.4, -.6, 1.6))
    else:
        q = t - h; k = back(t, W(8, 'happier') - .3, W(8, 'happier') + .1); scene('LAB', 'KID'); 
        for i, c in enumerate(EX): c.pose(loc=((i - 1) * 1.05, 1.5, .1), t=t, head=((1 - i) * .12, -.02, .06 * math.sin(t * 6 + i)), lid=.05, brow=(1.2, -.2), mouth=dict(open=(.25 + .4 * abs(math.sin(t * 10))) if i == 1 else 0, smile=1.1, wide=.16), L=(-.3, -.55, 1.02), R=(.3, -.55, 1.02) if i != 1 else (.1, -.62, lerp(1.02, 1.22, cl(k))))
        SMY.location = (.1, .72, lerp(.3, 2.35, k) - .35); SMY.rotation_euler = (0, .12 * math.sin(t * 5), 0); kidpose(t, loc=(-.55, .35, -.02), rz=.1, sit=True, head=(.1, -.05, -.1), lid=.45, brow=(.3, -.8), mouth=dict(smile=-.6, wide=.1), feet=[(-.15, -.4, 0), (.15, -.4, 0)]); look(cam, (.1, -4.2 + .3 * q, 1.75), (0, .9, 1.55), 32, t=t, dof=(0, 1.2, 1.7))
def s9(t, l, d, u):
    p = W(9, 'presses') - .05; g = W(9, 'about') - .15
    if t < g: incar(t, ss(t, p + .8, p + 1.4), p + .1); look(cam, V(.95, -4.6, 1.7).lerp(V(.5, -3.1, 1.6), ss((t - A(9)) / (g - A(9)))), (-.25, 0, 1.55), 34, t=t, dof=(-.38, -.2, 1.5))
    else: k = t - g; q = W(3, 'He') + .4 + k * .8; s3(q, q - A(3), d, .5); look(cam, V(0, -3.6, 1.45).lerp(V(0, -2.7, 1.4), k / 1.9), (0, 0, 1.32), 34, t=t, dof=(0, -.2, 1.3))
def s10(t, l, d, u): cine(t, .9 * ss(l, 1.0, 1.6), off=A(10) - 3.35); look(cam, V(0, -2.7, 1.9).lerp(V(0, -1.9, 2.0), ss(u)), (0, 6, 3.2), 30, t=t, dof=(0, 7, 3.5))
def s11(t, l, d, u):
    m = W(11, 'question') - .1; h = W(11, 'He') - .1; w = W(11, "hasn't") - .1; scene('TTL', 'STEVE', 'KID'); tears(t, 0); a = back(l, .3, .6); OY.scale = [max(.001, a)] * 3; k = back(t, m, m + .35); QM.scale = [max(.001, k * 1.25)] * 3; QM.location = (1.3, 1.9, 3.95 + .06 * math.sin(t * 3)); QM.rotation_euler = (0, .15 * math.sin(t * 2.4), 0); s_ = ss(t, w, w + .3)
    ST.pose(loc=(-.25, 0, 0), t=t, head=(.35 * (1 - s_) * ss(t, m, m + .3), -.05, .12 * s_), look=(.2 * (1 - s_), .15 * (1 - s_)), lid=.25, brow=(1.2, 0), brow2=(1.2 + .4 * s_, .2), mouth=dict(open=.1 + .3 * abs(math.sin(t * 9)) if h < t < w else 0, smile=.6, wide=.11), L=(lerp(-.4, -.72, s_), -.3 * s_, lerp(.65, 1.3, s_)), R=(lerp(.4, .72, s_), -.3 * s_, lerp(.65, 1.3, s_))); kidpose(t, loc=(1.05, .9, 0), rz=-.15, head=(-.2, -.3, .1), look=(0, .3), lid=0, L=(-.3, -.35, .95), R=(.3, -.2, .55)); look(cam, (.3 - .5 * u, -6.5 + .7 * u, 1.9), (0, .4, 2.05), 34, t=t, dof=(-.1, -.2, 1.7))
def s12(t, l, d, u):
    """quick looks at the kid hiding in earlier scenes, then the opening picture again"""
    a = W(12, 'every') - .15; e = E(12); k = (a - A(12)) / 4; i = int(l / k) if t < a else 4; q = l - i * k; z = ss(q, 0, k)
    if i == 0: v = W(6, 'number') + q; s6(v, v - A(6), TL[6]['d'], .4); look(cam, V(-1.4, -3.4, 1.7).lerp(V(-1.55, -2.5, 1.7), z), (-1.6, .45, 1.5), 36, t=t, dof=(-1.6, .2, 1.5))
    elif i == 1: v = W(7, 'He') + .3 + q; s7(v, v - A(7), TL[7]['d'], .3); look(cam, V(-1.55, -2.6, 1.2).lerp(V(-1.6, -1.8, 1.15), z), (-1.42, 1.2, 1.05), 36, t=t, dof=(-1.42, 1, 1.1))
    elif i == 2: v = W(8, 'happier') + q; s8(v, v - A(8), TL[8]['d'], .8); look(cam, V(-.6, -3.0, .95).lerp(V(-.58, -2.2, .9), z), (-.55, .35, .85), 36, t=t, dof=(-.55, .1, .9))
    elif i == 3: v = A(4) + .4 + q; s4(v, v - A(4), TL[4]['d'], .2); look(cam, V(1.3, -2.6, 1.5).lerp(V(1.35, -1.8, 1.45), z), (1.35, 1.1, 1.4), 36, t=t, dof=(1.35, .9, 1.4))
    else: v = t - a; cine(v, 0, off=-1.35); look(cam, V(.9, -4.6, 1.9).lerp(V(.6, -4.0, 1.9), v / (e - a)), (0, 3, 2.45), 30, t=v, dof=(0, 1, 1.6))
L_ = len(TL); END = E(L_ - 1)
CUT = [(A(i) if i else 0, globals()[f's{i}']) for i in range(L_)]
SUB = [W(0, 'But'), W(0, 'cried'), W(2, 'hardly'), W(2, 'And'), W(3, 'He'), W(3, "He's"), W(4, 'Just'), W(4, 'cracked'), W(5, 'And'), W(6, 'Everyone'), W(7, 'misses'), W(8, 'He'), W(8, 'And'), W(9, 'presses'), W(9, 'about'), W(11, 'question'), W(11, "hasn't"), W(12, 'every')]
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
