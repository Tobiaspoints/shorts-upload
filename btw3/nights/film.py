"""Music story: Frank Ocean, Nights. The film flips from day to night at exactly half way. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from music import *
TJ = json.load(open(sys.argv[1])); TL = TJ['lines']; FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 9); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s.view_settings.exposure = 1.1
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
def P(c, **k):
    k.setdefault('rz', 0)
    for q in ('brow', 'brow2'):  # keep the brows under the headband
        if k.get(q): k[q] = (k[q][0] * .32 - .32, k[q][1] * .7)
    c.pose(**k)
def away(*os_):
    for o in os_: o.location = (0, 0, -40)
SK, GR, DK = '#8a5636', '#5fd06a', '#1b1310'
NC = ['#ffd92e', '#ff5a7a', '#3fa0ff', '#3fd0c0', '#ff8a3a']

# ---------------------------------------------------------------- people
def frank(hair=GR, top='#f4f1ea', band=True, legs='#3f5f94', **k):
    """White tee, red headband. Green crop on the record, dark hair before the fame."""
    c = Char(skin=SK, top=top, legs=legs, shoe='#ff5a4a', eye='#2b1a12', nose=1.12, fat=1.0, **k); c.hair = DK
    o = cap_hair(c.head, hair); o.scale = (.485, .46, .53); R = random.Random(4)
    tufts(c.head, hair, [(.43 * math.sin(a) * math.cos(e), .02 - .41 * math.cos(a) * math.cos(e), .03 + .52 * math.sin(e), .42) for e in (.72, .95, 1.2, 1.5) for a in [2 * pi * i / 9 + e for i in range(9)] if .02 - .41 * math.cos(a) * math.cos(e) > -.36])
    if band: lathe([(.47, -.05), (.49, -.03), (.485, .02), (.45, .06)], (0, .0, .365), mat('#e8283a', .8, noise=.06), c.head, sc=(1, .95, 1)); lathe([(.492, -.014), (.496, .0), (.49, .014)], (0, .0, .36), mat('#ffffff', .8), c.head, sc=(1, .95, 1))
    for b in c.brows: b.data.materials[0] = mat(DK, .7)
    return c
def apron(c, col, name):
    shell(bodyprof(1.0, .1, .5), pi * 1.12, pi * 1.88, mat(col, .85, noise=.05), c.body, (0, 0, c.h0 - .1), grow=.035); box((.2, .02, .09), (.1, -.325, c.h0 + .27), '#ffffff', c.body, bev=.008); text(name, (.1, -.34, c.h0 + .27), '#22305a', .075, c.body, font=FONT, ext=.003)
def capon(c, col):
    o = cap_hair(c.head, col); o.scale = (.52, .5, .58); ball((.33, .28, .035), (0, -.6, .27), mat(col, .7), c.head, (.12, 0, 0)); return o
def swirl(ns, t, c, r=.8, k=1., h=1.6, sp=1.5):
    for i, n in enumerate(ns):
        u = (t * .22 + i / len(ns)) % 1; a = t * sp + i * 2.4; n.location = V(*c) + V(r * (.6 + .5 * u) * math.cos(a), r * (.6 + .5 * u) * math.sin(a), h * u); q = .3 * k * math.sin(pi * u) ** .5 + .001; n.scale = (q, q, q); n.rotation_euler = (0, .3 * math.sin(t * 3 + i), .3 * math.sin(a))
def walk(f, k=1.): return dict(feet=[(-.13, .32 * math.sin(f) * k, .13 * max(0, math.cos(f)) * k), (.13, -.32 * math.sin(f) * k, .13 * max(0, -math.cos(f)) * k)], bob=.04 * abs(math.sin(f)) * k)
def rainset(n): return [cyl(.008, .42, (0, 0, 0), mat('#bcd8ff', .3, .8), bev=0) for _ in range(n)]
def rain(rs, t, w=3.2, y0=-1.6, y1=3.0, z=5.2, sl=.25):
    for i, o in enumerate(rs): R = random.Random(i); f = (t * (1.5 + .5 * R.random()) + R.random()) % 1; o.location = (R.uniform(-w, w) - sl * z * (f - .5), R.uniform(y0, y1), z * (1 - f)); o.rotation_euler = (0, math.atan(sl), 0)
def suitcase():
    e = empty(); box((.62, .24, .46), (0, 0, .26), mat('#ff8a3a', .5, noise=.06), e, bev=.05); [box((.05, .255, .47), (x, 0, .26), mat('#8a4a20', .6), e, bev=.01) for x in (-.18, .18)]; tube([(-.1, 0, .5), (-.08, 0, .57), (.08, 0, .57), (.1, 0, .5)], .022, '#8a4a20', e); box((.15, .02, .12), (.02, -.13, .3), mat('#ffd92e', .6), e, bev=.005); return e

# ---------------------------------------------------------------- the wheel: a little planet, day on one side and night on the other
WR, WZ = 2.5, -2.5
use('WHEEL')
WH = empty((0, 1.25, WZ)); SKY = empty((0, 7, WZ))
def half(r, y0, y1, up, m, par):
    n = 40; a = [pi * i / n for i in range(n + 1)]; sg = 1 if up else -1; v = [(r * math.cos(q), y, sg * r * math.sin(q)) for y in (y0, y1) for q in a]; N = n + 1
    return add(mesh(v, [tuple(range(N)), tuple(range(N, 2 * N))[::-1]] + [(i, i + 1, N + i + 1, N + i) for i in range(n)] + [(n, 0, N, 2 * N - 1)], m, False), par=par)
half(WR, -1.0, 1.0, True, mat('#ff9f1f', .8, noise=.08), WH); half(WR, -1.0, 1.0, False, mat('#3a3f9a', .8, noise=.08), WH)
for r in (.62, .86, 1.1, 1.34, 1.58, 1.82, 2.06, 2.28): tube([(r * math.cos(a), -1.005, r * math.sin(a)) for a in [2 * pi * i / 80 for i in range(81)]], .013, mat('#17151c', .4), WH)
cyl(.42, .06, (0, -1.0, 0), mat('#e8283a', .5), WH, (pi / 2, 0, 0)); cyl(.07, .08, (0, -1.02, 0), '#17151c', WH, (pi / 2, 0, 0))
half(30, -.05, .05, True, mat('#2f9dff', 1, .12), SKY); half(30, -.05, .05, False, mat('#141a4a', 1, .2), SKY)
def onrim(th, y=0, k=1.): e = empty((WR * math.sin(th), y, WR * math.cos(th)), WH); e.rotation_euler = (0, th, 0); e.scale = (k, k, k); return e
def bldg(th, w, h, col, lit, y=.62):
    e = onrim(th, y); box((w, .5, h), (0, 0, h / 2 - .06), mat(col, .85, noise=.06), e, bev=.04); R = random.Random(int(th * 100) + 7)
    for a in range(max(1, int(w / .2))):
        for b in range(int((h - .2) / .26)):
            if lit and R.random() < .35: continue
            box((.1, .02, .14), (-w / 2 + .13 + a * .2, -.255, .22 + b * .26), mat('#ffd36a' if lit else '#fff6e0', .4, 2.2 if lit else .2), e, bev=0)
for i, (w, h) in enumerate(((.5, .8), (.62, 1.15), (.45, .7), (.6, 1.3), (.5, .9), (.62, .75), (.5, 1.2), (.55, .85))):
    th = -1.3 + i * .372; bldg(th, w, h, ['#ff7a5a', '#ffd92e', '#3fd0c0', '#ff9ab0', '#fff0d0', '#6fc4ff', '#ff8a3a', '#7ae04a'][i], False); bldg(th + pi, w, h * 1.12, ['#4a3f9a', '#2f3a8a', '#5a3f8a', '#27306f'][i % 4], True)
for i in range(7):
    th = -1.12 + i * .372
    e = onrim(th, -.72, .8); tube([(0, 0, 0), (0, 0, .34)], .035, '#8a5a3c', e); ball((.17, .15, .2), (0, 0, .46), mat('#3fae5a', .9, noise=.1), e)
    e = onrim(th + pi, -.72, .8); tube([(0, 0, 0), (0, 0, .7), (.12, 0, .76)], .022, '#17151c', e); ball(.07, (.14, 0, .72), mat('#ffe08a', .4, 7), e)
SUN = empty((0, -.6, 6.35), SKY); ball((.62, .1, .62), (0, 0, 0), mat('#ffd92e', .6, 2.2), SUN); [box((.1, .06, .3), (.88 * math.sin(a), 0, .88 * math.cos(a)), mat('#ffd92e', .6, 2), SUN, (0, a, 0), .02) for a in [2 * pi * i / 10 for i in range(10)]]
for th, r, k in ((-.33, 6.0, .42), (.36, 6.6, .4), (-.2, 7.4, .3), (.8, 6, .5), (-.85, 6, .5)):
    for a, b, q in ((0, 0, 1), (-.9, -.15, .7), (.9, -.12, .75), (.35, .35, .7)): ball((q * k, q * k * .4, q * k * .7), (r * math.sin(th) + a * k, -.5, r * math.cos(th) + b * k), mat('#ffffff', 1, .3), SKY)
MOON = empty((0, -.6, -6.35), SKY); ball((.62, .1, .62), (0, 0, 0), mat('#fff3c8', .6, 2.2), MOON); [ball((r, .05, r), (x, -.09, z), mat('#e0cf9a', .8, .8), MOON) for x, z, r in ((-.2, .15, .13), (.22, -.1, .17), (.05, -.35, .09))]
R_ = random.Random(2); [ball(.035 + .03 * R_.random(), (q * math.sin(a), -.3, -q * math.cos(a)), mat('#ffffff', .5, 6), SKY) for a, q in [(R_.uniform(-1.3, 1.3), R_.uniform(3.6, 9)) for _ in range(90)]]
LD = [area((-2.8, -4, 4.6), (0, .7, 1.2), 300, 1.8, '#fff0d0'), area((3, -2.5, 3), (0, .7, 1.2), 150, 1.6, '#ffd9a0')]; LN = [area((2.2, -4.2, 3.6), (0, .7, 1.3), 210, 1.8, '#c4d0ff'), area((-3, -2.6, 2.4), (0, .7, 1.2), 90, 1.4, '#c89aff')]
FW_ = frank(); GTR = guitar('#ff8a3a'); NW = [note(NC[i % 5]) for i in range(10)]; CUPP = empty(); cyl(.065, .19, (0, 0, 0), '#ffffff', CUPP, r2=.08); cyl(.085, .03, (0, 0, .105), '#e8283a', CUPP)
_m1 = onrim(.186, -.25); M1 = mascot((0, 0, 0), .17); M1.parent = _m1; M1.location = (0, .1, .16)

use('TITLE')
box((60, .1, 40), (0, 4.2, 0), mat('#ff9a3a', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#ffb45a', .6), bev=0); area((-3, -4, 4.5), (0, 0, 1.4), 330, 2, '#fff2dc'); area((3.4, -2, 3), (0, 1, 1.6), 190, 2, '#ffd0a0'); area((0, 2, 5), (0, 3, 2), 200, 3, '#ffe0c0')
BR = empty((0, 2.6, 2.1)); cyl(1.9, .14, (0, 0, 0), mat('#17151c', .25), BR, (pi / 2, 0, 0), .03); [tube([(r * math.cos(a), -.075, r * math.sin(a)) for a in [2 * pi * i / 90 for i in range(91)]], .009, mat('#4b4858', .3), BR) for r in (1.75, 1.6, 1.45, 1.3, 1.15, 1.0)]
half(.74, -.1, .05, True, mat('#ffd92e', .5), BR); half(.74, -.1, .05, False, mat('#2f3a9a', .5), BR); ball((.17, .04, .17), (0, -.1, .4), mat('#ff8a3a', .5, .5), BR); ball((.16, .04, .16), (0, -.1, -.4), mat('#fff3c8', .5, .6), BR)
FT = frank(); TM = mic(1.3); NT = [note(NC[(i * 2) % 5]) for i in range(12)]

# ---------------------------------------------------------------- jobs
use('JOBS')
box((40, 60, .1), (0, 10, -.05), mat('#d8a878', .8, noise=.06), bev=0)
def stall(x, wall, cnt):
    box((4.4, .1, 6), (x, 2.0, 3), mat(wall, .95), bev=0); box((2.7, .75, .95), (x, -.45, .47), mat(cnt, .6, noise=.05), bev=.05); box((2.8, .85, .07), (x, -.45, .97), mat('#fff6e6', .4), bev=.02); area((x - 1.7, -3.2, 3.6), (x, 0, 1.3), 190, 1.4, '#fff0dc'); area((x + 1.7, -1.6, 3), (x, 0, 1.3), 90, 1, '#ffe0c0')
stall(-5, '#3fa0ff', '#2f6fd0'); stall(0, '#ff5a4a', '#ffd92e'); stall(5, '#3fd0a0', '#8a5a3c')
def sign(x, s_, col): box((2.0, .1, .55), (x, 1.9, 3.05), mat(col, .5), bev=.05); text(s_, (x, 1.83, 3.05), '#ffffff', .36, font=FONT, ext=.02)
sign(-5, 'COPY SHOP', '#22305a'); sign(0, 'BURGERS', '#8a1f2a'); sign(5, 'INSURANCE', '#1f5a4a')
CPY = empty((-5.75, -.5, 1.0)); box((.95, .55, .4), (0, 0, .2), mat('#e8e4dc', .4), CPY, bev=.05); box((.97, .57, .09), (0, .05, .46), mat('#5a6478', .4), CPY, bev=.03); box((.3, .02, .1), (.22, -.29, .28), mat('#7affc0', .4, 1.5), CPY, bev=.01); SHT = [box((.34, .26, .012), (0, 0, 0), '#ffffff', bev=0) for _ in range(12)]
BUN = [empty() for _ in range(5)]
for i, b in enumerate(BUN):
    if i in (0, 4): ball((.3, .28, .13 if i else .09), (0, 0, 0), mat('#e8a050', .5, noise=.05), b)
    else: cyl(.3, (.09, .035, .05)[i - 1], (0, 0, 0), mat(('#6a3a22', '#ffd23a', '#7ad04a')[i - 1], .7), b)
    if i == 4: [ball((.022, .015, .012), (.2 * math.cos(q) * r, .2 * math.sin(q) * r - .05, .115 - .03 * r), '#fff6e0', b) for q, r in ((0, .6), (1.3, .8), (2.6, .6), (3.9, .9), (5.2, .7))]
PPR = [box((.42, .32, .028), (4.3 + .012 * (i % 3), -.5, 1.02 + i * .03), '#fffaf0' if i % 4 else '#ffe08a', bev=.004) for i in range(12)]; STP = empty(); cyl(.05, .16, (0, 0, .14), '#8a4a20', STP); box((.18, .14, .06), (0, 0, .03), '#e8283a', STP, bev=.01); STM = [text('OK', (0, 0, 0), mat('#e8283a', .5), .14, rot=(0, 0, .2), font=FONT, ext=.002) for _ in range(1)]
JC = frank(DK); apron(JC, '#2f6fd0', 'FRANK'); JB = frank(DK, band=False); apron(JB, '#e8283a', 'FRANK'); capon(JB, '#e8283a'); JI = frank(DK, top='#e8eef8'); box((.09, .03, .4), (0, -.33, JI.h0 + .24), mat('#22305a', .6), JI.body, bev=.02); box((.13, .03, .07), (0, -.27, JI.h0 + .47), mat('#22305a', .6), JI.body, bev=.02)
M2 = mascot((6.35, 1.4, .95), .22); M2b = mascot((-3.75, 1.3, 1.3), .2)
use('ELEVEN')
box((60, .1, 40), (0, 3.6, 0), mat('#ffd92e', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#ffe05a', .6), bev=0); area((-3, -4, 4.5), (0, 0, 1.4), 320, 2, '#fff6e6'); area((3.2, -2, 3), (0, 0, 1.6), 170, 2, '#ffe6c0')
JE = frank(DK); BDG = []
for i in range(11): e = empty(); box((.26, .025, .15), (0, 0, 0), '#ffffff', e, bev=.012); box((.26, .028, .05), (0, 0, .055), mat(NC[i % 5], .5), e, bev=.01); text('FRANK', (0, -.018, -.022), '#22305a', .068, e, font=FONT, ext=.002); BDG.append(e)
HATS = []
for i, c_ in enumerate(('#2f6fd0', '#e8283a', '#3fae5a', '#ff8a3a', '#7a4fd0')): e = empty(par=JE.head); q = dome(.4, mat(c_, .7), e); q.scale = (1, .95, .62); ball((.28, .24, .03), (0, -.5, .03), mat(c_, .7), e); ball(.035, (0, 0, .26), mat(c_, .7), e); HATS.append(e)

# ---------------------------------------------------------------- Los Angeles
use('LA')
box((60, 60, .1), (0, 10, -.05), mat('#e8a878', .9, noise=.05), bev=0); box((60, 1.5, .06), (0, -1.9, .0), mat('#5a5266', .9), bev=0); [box((.8, .1, .07), (-4 + i * 1.6, -1.9, .0), '#ffe9a0', bev=0) for i in range(6)]
PL = [palm(-1.9, 2.6, 4.4, 1), palm(2.0, 3.6, 5.2, 2), palm(-3.4, 6, 6, 3), palm(3.9, 6.5, 6.2, 4)]; [box((1.7, 1.4, h), (-4.4 + i * 1.9, 8, h / 2), mat(['#ff9ab0', '#fff0d0', '#6fc4c0', '#ffb45a', '#ff9ab0', '#fff0d0'][i], .9, noise=.05), bev=.05) for i, h in enumerate((2.6, 3.6, 2.2, 3.2, 2.7, 3.5))]
[box((.35, .05, .5), (-4.8 + i * .95, 7.27, 1.6), mat('#ffd98a', .3, 1.2), bev=.02) for i in range(11)]
SGN = empty((.55, .9, .62)); [cyl(.035, 2.9, (x, 0, .8), '#8a5a3c', SGN, bev=0) for x in (-.55, .55)]; box((1.75, .08, .72), (0, -.05, 2.05), mat('#2f8f5a', .5), SGN, bev=.05); text('LOS\nANGELES', (0, -.11, 2.05), '#ffffff', .3, SGN, font=FONT, ext=.01)
CAL = empty((-1.0, .55, 0)); cyl(.03, 1.0, (0, .06, .5), '#8a5a3c', CAL, bev=0); PG = empty((0, 0, 1.72), CAL); box((.95, .05, .9), (0, .03, -.42), '#fffaf0', PG, bev=.02); box((.95, .07, .2), (0, .025, -.06), mat('#e8283a', .5), PG, bev=.02); CW = text('6 WEEKS', (0, -.01, -.52), '#22305a', .2, PG, font=FONT); CY_ = text('6 YEARS', (0, -.01, -.52), '#e8283a', .2, PG, font=FONT); PF = empty((0, -.02, -.14), PG); box((.93, .015, .72), (0, 0, -.36), '#ffffff', PF, bev=.005); text('6 WEEKS', (0, -.015, -.38), '#22305a', .2, PF, font=FONT)
FL = frank(DK); SC = suitcase(); LS = sun((.75, .2, .5), 2.6, '#ffd9a8'); LA1 = area((0, -5, 3.4), (0, 0, 1.2), 200, 3, '#ffe9d0'); LA2 = area((-2.4, -2.6, 3.2), (0, 0, 1.2), 0, 1.4, '#8fa8ff'); LAL = area((1.0, -.6, 3.0), (1.0, .8, 2.0), 0, .6, '#ffe0a0')
LST = [ball(.05, (random.Random(i).uniform(-7, 7), 15, random.Random(i + 90).uniform(4, 12)), mat('#ffffff', .5, 6)) for i in range(50)]; M3 = mascot((-2.3, 3.6, .3), .28)

# ---------------------------------------------------------------- the storm
use('STORM')
box((60, .1, 40), (0, 9, 0), mat('#2a3566', 1), bev=0); area((-3, -4, 4.6), (0, 1, 1.4), 200, 2, '#8fa4e8'); area((3, -2, 3.2), (0, 1, 1.4), 90, 1.5, '#7f8ad8'); FLS = area((1, -3, 7), (0, 2, 1), 0, 3, '#ffffff')
HS = empty((.25, 2.2, -.15)); box((2.7, 1.8, 2.1), (0, .9, 1.05), mat('#e8c07a', .9, noise=.08), HS, bev=.04); box((2.9, .7, .12), (0, -.3, .3), mat('#a8744a', .8), HS); [box((.09, .09, 1.7), (x, -.58, 1.15), '#fff6e6', HS, bev=.02) for x in (-1.3, 0.05, 1.3)]; box((3.0, .8, .1), (0, -.3, 2.05), mat('#8a4a5a', .8), HS, bev=.03)
ROOF = add(mesh([(-1.65, -.35, 2.1), (0, -.35, 3.0), (1.65, -.35, 2.1), (-1.65, 2, 2.1), (0, 2, 3.0), (1.65, 2, 2.1)], [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5)], mat('#8a4a5a', .9, noise=.1), False), par=HS); box((.6, .06, 1.3), (-.65, -.02, .95), mat('#3f6fa0', .7), HS, bev=.02)
box((.75, .05, .75), (.68, -.02, 1.25), mat('#ffd36a', .5, 2.4), HS, bev=.02); [box(z_, (.68, -.05, 1.25), '#fff6e6', HS, bev=.01) for z_ in ((.05, .05, .75), (.75, .05, .05))]; SHUT = [empty((.68 + x * .4, -.05, 1.25), HS) for x in (-1, 1)]; [box((.32, .04, .8), (x * .17, 0, 0), mat('#3f6fa0', .7), q, bev=.02) for x, q in zip((-1, 1), SHUT)]
WTR = add(mesh([(x * .35 - 7, y * .35 - 5, 0) for y in range(40) for x in range(41)], [(y * 41 + x, y * 41 + x + 1, (y + 1) * 41 + x + 1, (y + 1) * 41 + x) for y in range(39) for x in range(40)], mat('#3a5aa8', .12))); 
TR_ = empty((-1.75, 1.6, 0)); LVS = []; TRK = tube([(0, 0, 0)] * 8, .09, '#6a4430', TR_); LVS = [ball((.42 * k, .36 * k, .3 * k), (0, 0, 0), mat('#2f7a4a', .9, noise=.1), TR_) for k in (1, .8, .75, .6)]
RN = rainset(90); FS = frank(DK, legs='#33425f', tall=.9); DB = [box((.5, .05, .14), (0, 0, 0), mat(c, .8), bev=.01) for c in ('#a8744a', '#8a4a5a', '#c98a5a', '#3f6fa0')]; M4 = mascot((1.62, 1.35, 2.0), .001)
use('STUDIO')
box((60, .1, 40), (0, 2.2, 0), mat('#4a4488', .95), bev=0); [box((.6, .08, .6), (-1.65 + i * .66, 2.12, 1.2 + j * .66), mat('#5f58a8' if (i + j) % 2 else '#3f3a78', .95), bev=.05) for i in range(6) for j in range(4)]; area((-2.4, -3, 3.6), (0, 0, .6), 170, 1.4, '#9fb4ff'); area((2.4, -1.8, 2.6), (0, 0, .5), 90, 1.2, '#ff9ad0'); FL2 = area((0, -3, 5), (0, 0, .5), 0, 3)
WT2 = add(mesh([(x * .22 - 4.4, y * .22 - 3.6, 0) for y in range(27) for x in range(41)], [(y * 41 + x, y * 41 + x + 1, (y + 1) * 41 + x + 1, (y + 1) * 41 + x) for y in range(26) for x in range(40)], mat('#3a5aa8', .1)))
SY, SW = synth('#ff8a3a'); SPK = empty(); box((.62, .5, .9), (0, 0, 0), mat('#26242e', .6), SPK, bev=.05); [cyl(r, .05, (0, -.25, z), mat('#6a6a78', .5), SPK, (pi / 2, 0, 0)) for r, z in ((.2, -.15), (.11, .25))]; MCS = mic(1.25); GT2 = guitar('#d84a3a'); TPS = [empty() for _ in range(4)]
for i, e in enumerate(TPS): box((.34, .06, .22), (0, 0, 0), mat(NC[i], .5), e, bev=.02); box((.24, .064, .09), (0, 0, .03), '#fffaf0', e, bev=.005); [cyl(.03, .07, (x, 0, -.035), '#17151c', e, (pi / 2, 0, 0), 0) for x in (-.06, .06)]
RN2 = rainset(40); M5 = mascot((1.35, 1.4, .1), .25)

# ---------------------------------------------------------------- the clock and the chart
use('CLOCK')
box((60, .1, 40), (0, 4.2, 0), mat('#232a78', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#2f3a90', .6), bev=0); area((-3, -4, 4.5), (0, 0, 1.4), 300, 2, '#dfe6ff'); area((3.4, -2, 3), (0, 1, 1.6), 170, 2, '#ff9ad0'); area((0, 1.4, 5.4), (0, 2.6, 2), 120, 3, '#c0d0ff')
CK = empty((0, 2.6, 2.45)); cyl(1.75, .14, (0, 0, 0), mat('#17151c', .25), CK, (pi / 2, 0, 0), .03); TK = []
half(1.32, -.09, .02, True, mat('#ffb347', .6), CK).rotation_euler = (0, pi / 2, 0); CKN = half(1.32, -.095, .02, False, mat('#4a55c8', .6), CK); CKN.rotation_euler = (0, pi / 2, 0)
for i in range(60): a = 2 * pi * i / 60; TK.append(tuple(box((.05 if i % 5 else .08, .03, .16 if i % 5 else .24), (1.54 * math.sin(a), -.1, 1.54 * math.cos(a)), mat(c, .5, e), CK, (0, a, 0), .008) for c, e in (('#ffd92e', 2.0), ('#5a5670', 0))))
HND = empty((0, -.16, 0), CK); box((.075, .04, 1.35), (0, 0, .6), mat('#e8283a', .4), HND, bev=.02); ball((.12, .06, .12), (0, 0, 0), mat('#ffffff', .4), HND)
SN2 = ball((.2, .05, .2), (.62, -.12, .1), mat('#ffd92e', .5, 1.2), CK); MN2 = ball((.19, .05, .19), (-.62, -.12, .1), mat('#fff3c8', .5, 1.2), CK); FC = frank(); M6 = mascot((1.45, 2.0, .3), .26)
use('CHART')
box((60, .1, 40), (0, 4.4, 0), mat('#5a2f9a', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#6a3fb0', .5), bev=0); area((-3, -4, 5), (0, 0, 1.8), 340, 2, '#fff0f6'); area((3.4, -2, 3.4), (0, 0, 1.8), 190, 2, '#c0d0ff')
BAR = [(box((.62, .7, 1), (0, 0, 0), mat(c, .45), bev=.03), h) for c, h in (('#3fa0ff', .6), ('#3fd0c0', .95), ('#ffd92e', 1.35), ('#ff8a3a', 1.8), ('#ff5a7a', 2.4))]; FH = frank(); CF = [box((.11, .012, .075), (0, 0, 0), mat(NC[i % 5], .6), bev=0) for i in range(70)]; box((2.0, .1, .8), (-.75, 3.9, 4.6), mat('#26242c', .5), bev=.06); YR = [text(str(y), (-.75, 3.8, 4.6), mat('#ffd92e', .5, 1.2), .62, font=FONT, ext=.02) for y in range(2016, 2027)]; M7 = mascot((-1.75, 2.4, .32), .3)

# ---------------------------------------------------------------- shots
FLIP = A(6)
def wheel(t, ph, night=0., **k):
    """ph = how far the planet has turned; Frank always walks on top."""
    show('WHEEL'); WH.rotation_euler = (0, ph, 0); SKY.rotation_euler = (0, ph, 0); world('#7fc0ff' if night < .5 else '#27307a', '#ffd9a0' if night < .5 else '#3a2f7a', lerp(.75, .42, night))
    for l, e in zip(LD, (300, 150)): l.data.energy = e * (1 - night)
    for l, e in zip(LN, (330, 130)): l.data.energy = e * night
    away(GTR, CUPP, *NW); GTR.parent = None; CUPP.parent = None
def gait(t, sp=8.5, k=1., **q):
    f = t * sp; P(FW_, **{**dict(loc=(0, .75, .02), rz=.85, t=t, head=(-.45, .02 + .03 * math.sin(f * 2), .05), lid=.2, brow=(.5, 0), mouth=dict(smile=.8, wide=.13), L=(-.4, -.32 * math.sin(f) * k - .05, .92), R=(.4, .32 * math.sin(f) * k - .05, .92), **walk(f, k)), **q})
PH0 = .55
def s0(t, l, d, u):
    a = W(0, 'And') - .08; ph = PH0 - .16 * t; wheel(t, ph)
    if t < a: gait(t); SHUTX = ss(l, 0, .5); look(cam, V(.7, -6.3, 1.7).lerp(V(.3, -5.4, 1.6), u * 1.6), (0, .8, 1.35), 34, t=t, dof=(0, .7, 1.4))
    else: q = t - a; k = ss(q, 0, .3); gait(t, k=1 - k, rz=lerp(.85, 0, k), head=(-.45 * (1 - k), .02, .1 * k), look=(0, .05), lid=.05, brow=(1.0, .1), brow2=(.2, .5), mouth=dict(open=.0, smile=1, wide=.13, x0=.03), R=(.12, -.95, 1.28 + .04 * math.sin(t * 9)), L=(-.42, -.1, .9)); look(cam, V(.1, -3.7, 1.55).lerp(V(0, -3.1, 1.6), ss(q, 0, 2)), (0, .7, 1.62), 34, t=t, dof=(0, .3, 1.6))
def s1(t, l, d, u):
    show('TITLE'); world('#ffc890', '#ffb45a', .7); BR.rotation_euler = (0, t * 1.6, 0); BR.scale = [back(l, 0, .45)] * 3; TM.location = (0, -.42, 0); b = abs(math.sin(t * 3.6)); m = .5 + .5 * math.sin(t * 11)
    P(FT, loc=(0, 0, .04 * b), t=t, head=(.12 * math.sin(t * 2), -.05 + .05 * b, .08 * math.sin(t * 2.1)), lid=.55, brow=(.7, -.4), mouth=dict(open=.25 + .4 * m, wide=.12, smile=.2), L=(-.62, -.5, 1.2 + .2 * b), R=(.14, -.42, 1.24)); swirl(NT, t, (0, .6, .3), 1.35, 1.1, 2.9); look(cam, (-.5 + .5 * u, -5.6 + .7 * u, 1.35), (0, .4, 1.75), 34, t=t, dof=(0, -.2, 1.6))
def jobs(t): show('JOBS'); world('#bfe0ff', '#ffe0c0', .6); away(STP, *SHT, *BUN, *STM)
def s2(t, l, d, u):
    c, b, n, h = W(2, 'copy') - .15, W(2, 'burger') - .15, W(2, 'insurance') - .15, W(2, 'He') - .08
    if t >= h:
        show('ELEVEN'); world('#fff0b0', '#ffe05a', .75); q = t - h; e = E(2) - h - .5; P(JE, loc=(0, 0, 0), t=t, head=(.04 * math.sin(t * 5), .0, .05 * math.sin(t * 4)), look=(0, .3), lid=.42, low=.35, brow=(.6, -.9), mouth=dict(smile=-.5, wide=.1), L=(-.5, -.3, 1.0), R=(.5, -.3, 1.0))
        for i, o in enumerate(BDG):
            k = back(q, i * e / 11, i * e / 11 + .18); o.parent = JE.body; x = (-.17, .14, -.02, -.19, .17, .02, -.15, .16, 0, -.1, .12)[i]; z = JE.h0 + (.4, .43, .26, .2, .16, .08, .02, .0, -.06, .34, .3)[i]; o.location = (x, -.29 - .012 * i - .5 * (1 - min(1, k)), z); o.rotation_euler = (.0, ((i * 37) % 9 - 4) * .07, 0); o.scale = [max(.001, k) * 1.1] * 3
        for i, o in enumerate(HATS): k = ss(q, .1 + i * e / 5.5, .3 + i * e / 5.5); w = .05 * math.sin(t * 6 + i) * i; o.location = (w * .5, 0, .42 + .2 * i + 2.2 * (1 - k)); o.rotation_euler = (-.05, w * .7, .4 * math.sin(i * 2)); vis(o, k > 0)
        look(cam, V(.3, -4.6, 1.7).lerp(V(0, -4.0, 1.95), ss(q, 0, e)), V(0, 0, 1.45).lerp(V(0, 0, 1.85), ss(q, 0, e)), 34, t=t, dof=(0, -.3, 1.4)); return
    jobs(t); x = lerp(lerp(-5, 0, ss(t, b - .12, b + .22)), 5, ss(t, n - .12, n + .22)); q = t * 9
    P(JC, loc=(-5, .25, .12), rz=.1, t=t, head=(.5 * math.sin(t * 2.2), .08, .05), look=(-.2, -.1), lid=.2, brow=(.8, -.3), mouth=dict(smile=.4, wide=.1), L=(-.42, -.62, 1.02 + .12 * math.sin(q)), R=(.42, -.6, 1.02 + .12 * math.cos(q)))
    for i, o in enumerate(SHT): f = (t * .9 + i / 12) % 1; o.location = (-5.75 + 2.3 * f, .95 + .2 * math.sin(i), 1.3 + 4.6 * f * (1 - f) * (1 + .12 * (i % 3))); o.rotation_euler = (f * 5 + i, f * 4, i)
    for i, o in enumerate(BUN): k = ss(t, b - .05 + i * .16, b + .12 + i * .16); o.location = (.42, -.55, (1.07, 1.17, 1.235, 1.28, 1.36)[i] + 1.8 * (1 - k)); vis(o, k > 0)
    P(JB, loc=(0, .25, .12), rz=-.08, t=t, head=(.15, .16, .05), look=(.35, -.35), lid=.15, brow=(.7, 0), mouth=dict(smile=.8, wide=.12), L=(-.35, -.62, 1.05), R=(.62, -.62, 1.55 + .15 * math.sin(q)))
    P(JI, loc=(5, .25, .12), rz=.1, t=t, head=(-.25, .16, .12), look=(-.3, -.4), lid=.5, low=.2, brow=(.1, -.5), mouth=dict(smile=-.3, wide=.08), L=(-.52, -.8, 1.5 + .22 * abs(math.sin(t * 7))), R=(.4, -.5, 1.0)); STP.location = (4.42, -.55, 1.4 + .22 * abs(math.sin(t * 7)))
    s_ = 0 if t < c else 1; look(cam, (x + .15 * math.sin(t), -4.5 + .15 * math.sin(t * .8) + .7 * (t < b) * (1 - ss(l, 0, c - A(2) + .4)), 1.75), (x, .1, 1.62), 34, t=t, dof=(x, 0, 1.5))
def la(t, night=0.):
    show('LA'); n = night; world('#ff9a6a' if n < .5 else '#1c2468', '#ffd9a0' if n < .5 else '#5a3f8a', lerp(.95, .5, n)); LS.data.energy = lerp(2.6, .12, n); LA1.data.energy = lerp(200, 45, n); LA2.data.energy = 190 * n; LAL.data.energy = 22 * n; [vis(o, n > .5) for o in LST]; SC.parent = None
def s3(t, l, d, u):
    la(t); y = W(3, 'years') - .35; a = W(3, 'He', 1) - .05; k = ss(t, y, y + .35); vis(CW, False); vis(CY_, True); PF.rotation_euler = (-2.6 * k, 0, 0); vis(PF, k < .97); PG.rotation_euler = (0, 0, 0)
    r = t > a; P(FL, loc=(0, .1, 0), rz=.05, t=t, head=(-.25 if r else .1 * math.sin(t * 2), .0, .1), look=(-.5, .1) if r else (.1, .1), lid=.05 if t < y else -.1, brow=(.8 if t < y else 1.4, 0), mouth=dict(open=0 if t < y else .5 * k, smile=.9 if t < y else .0, wide=.12), L=(-.42, -.1, .85), R=(.5, -.35, 1.72 + .1 * math.sin(t * 9)) if not r else (.46, -.1, .92)); SC.location = (-.5, -.25, 0); SC.rotation_euler = (0, 0, .15)
    look(cam, V(.35, -5.3, 1.75).lerp(V(-.15, -4.3, 1.7), ss(l, .2, d)), V(.05, .5, 1.55).lerp(V(-.25, .4, 1.5), ss(l, .2, d)), 34, t=t, dof=(0, 0, 1.5))
def strum(t, c, k=1.): GTR.parent = c.body; GTR.location = (-.14, -.42, .82); GTR.rotation_euler = (0, -.38, 0); GTR.scale = [.8] * 3; return dict(L=(-.12, -.52, .8 + .07 * math.sin(t * 15) * k), R=(.58, -.42, 1.1))
def s4(t, l, d, u):
    g, b, w = W(4, 'Sunny') - .1, W(4, 'Always') - .08, W(4, 'Always', 1) - .08; ph = .8 - .27 * l; wheel(t, ph)
    if t < g: gait(t, 9); look(cam, (.6 - .3 * u, -5.6, 1.7), (0, .8, 1.4), 34, t=t, dof=(0, .7, 1.4))
    elif t < b: gait(t, 9, k=.5, rz=.3, head=(-.1, .06 * math.sin(t * 9), .1 * math.sin(t * 4.5)), lid=1.0, brow=(1, -.2), mouth=dict(smile=1, wide=.14), **strum(t, FW_)); swirl(NW, t, (0, .7, .8), 1.0, 1.0, 1.9); look(cam, (-.3, -3.9 + .2 * (t - g), 1.6), (.05, .7, 1.45), 34, t=t, dof=(0, .4, 1.4))
    else:
        k = 13 if t < w else 17; CUPP.parent = FW_.hands[1]; CUPP.location = (0, -.06, -.12); gait(t, k, lid=0 if t < w else -.1, lean=.1, brow=(.9, -.3), mouth=dict(open=.1 if t < w else .35, smile=.1, wide=.1), R=(.34, -.55, 1.2 + .03 * math.sin(t * k * 2))); look(cam, (.9, -4.6 + .3 * (t - b), 1.35) if t < w else (-.5, -5.6, 2.0), (0, .8, 1.35), 34, t=t, dof=(0, .7, 1.4))
def phf(t):  # the turn from day to night
    a = .8 - .27 * (A(5) - A(4)); b = -.86 - .1 * (FLIP - A(5)); p0 = lerp(a, -.75, ss(t, A(5), FLIP - .15)); return lerp(p0, -pi, ss(t, FLIP - .16, FLIP + .5)) - (.07 * math.sin((t - FLIP - .5) * 11) * math.exp(-(t - FLIP - .5) * 4) if t > FLIP + .5 else 0)
def s5(t, l, d, u):
    wheel(t, phf(t)); k = ss(l, 0, .4); gait(t, 8, k=1 - k, rz=.35, head=(.1 * k, -.14 * k, .1), look=(.25 * k, .5 * k), lid=lerp(.2, -.12, k), brow=(1.3 * k, -.2), mouth=dict(open=.22 * k, smile=0, wide=.09), L=(-.42, -.15, .9), R=(.42, -.15, .9)); look(cam, V(.25, -4.8, 1.5).lerp(V(0, -3.7, 1.45), ss(l, 0, d)), (0, .75, 1.7), 34, t=t, dof=(0, .5, 1.6))
def s6(t, l, d, u):
    n = ss(l, .1, .5); wheel(t, phf(t), n); w = 1 - ss(l, .5, 1.0); gait(t, 8, k=0, rz=.35 * (1 - ss(l, .3, .8)), head=(.0, -.1, .12 * math.sin(t * 16) * w), look=(0, .35), lid=-.15, brow=(1.4, -.3), mouth=dict(open=.55 * w + .15, smile=0, wide=.1), L=(-.62, -.25, 1.25 + .15 * math.sin(t * 17) * w), R=(.62, -.25, 1.25 - .15 * math.sin(t * 17) * w), side=.12 * math.sin(l * 9) * w)
    look(cam, (0, -5.6 - .5 * n, 1.8), (0, .9, 1.55), 34, roll=.22 * math.sin(pi * ss(l, 0, .9)), t=t, hand=.012 + .05 * w, dof=(0, .7, 1.5))
def wave(o, t, z, a):
    v = [0.] * (3 * len(o.data.vertices)); o.data.vertices.foreach_get('co', v)
    for i in range(0, len(v), 3): v[i + 2] = z + a * (math.sin(v[i] * 1.9 + t * 2.6) + .7 * math.sin(v[i + 1] * 2.4 - t * 2.1 + v[i]))
    o.data.vertices.foreach_set('co', v); o.data.update()
def flash(t, ts): return max([0.] + [math.exp(-(t - x) * 7) * (.6 + .4 * math.cos((t - x) * 60)) for x in ts if t >= x])
def storm(t, z, ts=(), blow=0.):
    show('STORM'); world('#2f3a78', '#3a4488', .5); FLS.data.energy = 1500 * flash(t, ts); wave(WTR, t, z, .035); rain(RN, t, 3.0, -2.4, 3.2, 5.4, .45); w = .5 + .16 * math.sin(t * 5) + .07 * math.sin(t * 11); p = bez((0, 0, -.2), (0, 0, 1.4), (1.35 * w, 0, 2.5 - .35 * w), 8); set_tube(TRK, p, (1.3, .6)); q = V(*p[-1])
    for i, o in enumerate(LVS): o.location = q + V(((0, .35, .55, .15)[i]) + .04 * math.sin(t * 13 + i), (0, -.1, .1, -.2)[i], (0, .1, -.16, .3)[i])
    for x, o in zip((-1, 1), SHUT): o.rotation_euler = (0, 0, x * (.5 + .5 * math.sin(t * 9 + x)))
    for i, o in enumerate(DB): f = (t * .55 + i * .27) % 1; o.location = (-3 + 6 * f, .3 + .5 * i, 1.4 + .7 * math.sin(i * 2) + .5 * math.sin(f * 6 + i)); o.rotation_euler = (t * 5 + i, t * 7, i); vis(o, blow > 0)
def s7(t, l, d, u):
    a = W(7, 'And') - .08
    if t < a: n = 1; wheel(t, -pi + .25 - .05 * l, 1); gait(t, 3.4, k=.7, head=(-.3, .16, .06), look=(-.1, -.2), lid=.55, brow=(.5, -.8), mouth=dict(smile=-.25, wide=.09), L=(-.3, -.12, .82), R=(.3, -.12, .82)); look(cam, (.5 - .2 * u, -5.4 + .5 * u, 1.55), (0, .8, 1.45), 34, t=t, dof=(0, .7, 1.4)); return
    q = t - a; ts = (W(7, 'storm') - .1,); storm(t, .0, ts); P(FS, loc=(-.25, .35, .0), rz=pi, t=t, head=(.1 * math.sin(t), 0, .08), L=(-.4, -.1, .85), R=(.4, -.1, .85), lean=-.04); look(cam, V(-.2, -3.4, 1.5).lerp(V(-.1, -2.7, 1.55), ss(q, 0, 2.5)), (.05, 1.6, 1.55), 34, t=t, hand=.03, dof=(0, 1.2, 1.4))
def s8(t, l, d, u):
    st = W(8, 'studio') - .75; hk = W(8, 'Hurricane') - .1; it = W(8, 'It') - .05
    if t < st:
        storm(t, lerp(.1, .55, ss(t, A(8), st)), (hk, W(8, 'New') - .1, it, it + .5), blow=t > hk)
        if t < hk: P(FS, loc=(-.25, .35, .0), rz=-.1, t=t, head=(.1, .04, .08), look=(.15, .25), lid=0, brow=(1.2, -.9), mouth=dict(smile=-.6, wide=.09), L=(-.12, -.42, 1.12), R=(.12, -.42, 1.08), lean=.03 * math.sin(t * 9)); look(cam, V(.1, -2.6, 1.5).lerp(V(.05, -2.3, 1.55), l / 2), (-.12, .4, 1.4), 34, t=t, hand=.02, dof=(-.25, .1, 1.45))
        else: k = ss(t, it, it + 1.0); FS.root.location = (0, 60, -20); ROOF.location = (1.6 * k * k, 0, 1.5 * k); ROOF.rotation_euler = (0, .7 * k * k + .02 * math.sin(t * 23), 0); look(cam, V(.6, -5.6, 2.1).lerp(V(.1, -4.7, 1.8), ss(t, hk, st)), (.05, 2, 1.65), 34, t=t, hand=.05, dof=(0, 2, 1.4))
    else:
        q = t - st; show('STUDIO'); world('#4a4a90', '#5a4a90', .55); FL2.data.energy = 900 * flash(t, (W(8, 'studio'),)); wave(WT2, t, .42, .025); rain(RN2, t, 2.2, -1.2, 1.6, 4.4, .15); b = lambda i, k=.05: k * math.sin(t * 2.1 + i * 1.7)
        SY.scale = [1.25] * 3; SPK.scale = [1.35] * 3; SY.location = (-.1 + .1 * math.sin(t * .8), -.75, .55 + b(0)); SY.rotation_euler = (.25 + b(1, .08), .12 + b(2, .1), .25 + .1 * math.sin(t * .7)); SPK.location = (-.72, .55, .85 + b(3)); SPK.rotation_euler = (.1, -.35 + b(4, .08), .2); MCS.scale = [1.35] * 3; MCS.location = (.35, .5, .05); MCS.rotation_euler = (0, .2 + b(5, .05), 0); GT2.location = (.35, -.15, .46 + b(6)); GT2.rotation_euler = (1.35 + b(7, .08), 0, .5); GT2.scale = [.95] * 3
        for i, o in enumerate(TPS): o.location = ((-.75, .8, .1, -.4)[i] + .1 * q, (-1.35, -1.2, -1.6, -.05)[i], .45 + b(i + 8, .03)); o.rotation_euler = (1.4 + b(i, .15), 0, i * 1.3 + .2 * q)
        look(cam, V(.2, -4.2, 2.1).lerp(V(0, -3.6, 1.9), ss(q, 0, 2)), (0, 0, 1.05), 36, t=t, dof=(-.1, -.6, .7))
def s9(t, l, d, u):
    la(t, 1.); vis(CAL, False); a = W(9, 'That', 0) - .05; a = max(a, A(9) + .8); k = ss(l, .1, 1.5); f = t * 6; on = k < .97; SC.parent = FL.body; SC.location = (-.5, -.1, .24 + .02 * math.sin(f)); SC.rotation_euler = (.12 * math.sin(f) * on, 0, pi / 2 if on else lerp(pi / 2, .2, ss(l, 1.45, 1.8))); P(FL, loc=(lerp(-1.7, -.1, k), .1, 0), rz=lerp(1.1, .0, ss(l, 1.3, 1.7)), t=t, head=(lerp(-.4, .0, ss(l, 1.3, 1.7)), lerp(.05, -.12, ss(l, 1.5, 2.0)), .08), look=(.15, .35), lid=.05, brow=(1.1, -.6), mouth=dict(smile=lerp(-.2, .7, ss(l, 1.8, 2.6)), wide=.11), L=(-.42, -.1, .86), R=(.42, -.1, .86), **walk(f, 1. if on else 0.)); look(cam, V(.35, -5.3, 1.75).lerp(V(.1, -3.9, 1.7), ss(l, .3, d)), V(.05, .5, 1.6).lerp(V(.1, .4, 1.65), ss(l, .3, d)), 34, t=t, dof=(0, 0, 1.5))
def s10(t, l, d, u):
    show('CLOCK'); world('#3a4490', '#4a55b0', .6); al, sg, m = W(10, 'The') - .1, W(10, 'And', 1) - .05, W(10, 'middle') - .1; k = 60 * ss(t, al, al + 1.5) if t < sg else 30 * ss(t, sg + .15, m); a = 2 * pi * k / 60; HND.rotation_euler = (0, a, 0); f = t > sg
    for i, (x, y) in enumerate(TK): on = i < k + .3; vis(x, on); vis(y, not on)
    vis(CKN, f); vis(MN2, t > m); p = back(t, m, m + .35); MN2.scale = [.19 * max(p, .01), .05, .19 * max(p, .01)]; CK.scale = [1 + .06 * math.sin(pi * ss(t, m, m + .4))] * 3; q = t < al
    P(FC, loc=(-.55, .2, 0), rz=.15 if q else -.25, t=t, head=(0, .0, .1) if q else (-.3, -.12, .08), look=(0, 0) if q else (.45, .5), lid=.2, brow=(1.2, 0), brow2=(.1, .4) if q else None, mouth=dict(smile=.9, wide=.12) if t < m else dict(open=.5, smile=.8, wide=.13), R=(.3, -.62, 1.5 + .05 * math.sin(t * 8)) if q else (.62, .05, 1.75), L=(-.42, -.15, .9)); look(cam, V(-.2, -4.0, 1.65).lerp(V(0, -6.0, 2.0), ss(t, al - .2, al + .4)).lerp(V(.1, -5.1, 2.15), ss(t, sg, m + .5)), V(-.35, .4, 1.6).lerp(V(0, 1.4, 1.95), ss(t, al - .2, al + .4)).lerp(V(0, 2, 2.1), ss(t, sg, m + .5)), 34, t=t, dof=(-.4, .2, 1.6) if q else (0, 1.8, 2))
def s11(t, l, d, u):
    n = ss(l, .4, d); wheel(t, -pi / 2 - .3 + .55 * u, .5); LD[0].data.energy = 260; LN[0].data.energy = 200; gait(t, 6, rz=.2, head=(0, 0, .06), lid=.35, mouth=dict(smile=.8, wide=.12), k=.6); look(cam, V(0, -13.5, .2).lerp(V(0, -12, .2), u), (0, 1.2, -.75), 34, t=t, dof=(0, .3, -.5))
def s12(t, l, d, u):
    show('CHART'); world('#c08aff', '#7a4fc0', .75); y = min(10, int(11 * ss(l, .05, max(.8, W(12, 'later') - A(12) + .1)))); [vis(o, i == y) for i, o in enumerate(YR)]; a = W(12, 'back') - .45
    for i, (o, h) in enumerate(BAR): k = back(t, a + i * .07, a + i * .07 + .4) if t > a + i * .07 else .04; hh = max(.04, h * k); o.scale = (1, 1, hh); o.location = (-1.4 + i * .7, 1.2, hh / 2)
    top = BAR[4][0].scale[2]; j = abs(math.sin(t * 6)) * ss(t, a + .7, a + .9); P(FH, loc=(1.4, 1.2, top + .1 * j), t=t, head=(.1 * math.sin(t * 3), 0, .08), lid=0, brow=(1, 0), mouth=dict(open=.55, smile=.9, wide=.14), L=(-.55, -.25, 1.6 + .15 * j), R=(.55, -.25, 1.6 + .15 * j), squash=1 - .06 * (1 - j))
    for i, c in enumerate(CF): R = random.Random(i); f = (t * (.28 + .1 * R.random()) + R.random()) % 1; c.location = (R.uniform(-2.6, 2.6), R.uniform(-1.8, 2), 5.6 * (1 - f)) if t > a + .4 else (0, 0, -30); c.rotation_euler = (t * 5 + i, t * 3 + i, i)
    look(cam, V(-.2, -5.4, 2.4).lerp(V(.1, -6.2, 2.6), ss(t, a, a + .8)), V(0, 1.2, 2.3).lerp(V(.2, 1.2, 2.65), ss(t, a, a + .8)), 34, t=t, dof=(.6, 1, 2.6))
def s13(t, l, d, u):
    f_, g = W(13, 'It') - .08, W(13, 'Go') - .08; n = 1 - ss(t, g + .45, g + .95); ph = -pi + .1 if t < g else lerp(-pi + .1, -2 * pi + PH0, ss(t, g + .1, END - .05)); wheel(t, ph, n); q = t < g
    if q: up = ss(t, f_, f_ + .25); gait(t, k=0, rz=0, head=(.0, .0 - .06 * up, .1), look=(0, .05 + .4 * up), lid=(.95, .1) if .15 < l < .55 else .1, brow=(1.0, .1), brow2=(.4, .3), mouth=dict(open=.3 * abs(math.sin(t * 9)) * (l > .5), smile=1, wide=.13), R=(lerp(.42, .62, up), lerp(-.7, -.4, up), lerp(1.3, 2.05, up) + .03 * math.sin(t * 10)), L=(-.42, -.1, .9)); look(cam, V(.05, -3.5, 1.6).lerp(V(0, -3.9, 1.75), up), (0, .7, 1.75), 34, t=t, dof=(0, .3, 1.7))
    else: k = ss(t, g, END); gait(-t, 9, rz=.85 * ss(t, g, g + .3)); look(cam, V(0, -3.9, 1.75).lerp(V(.7, -6.3, 1.7), ss(t, g, END - .1)), V(0, .7, 1.75).lerp(V(0, .8, 1.35), ss(t, g, END - .1)), 34, t=t, dof=(0, .7, 1.4))

L_ = len(TL); END = E(L_ - 1)
CUT = [(A(i) if i else 0, globals()[f's{i}']) for i in range(L_)]
SUB = [W(0, 'And'), W(2, 'copy'), W(2, 'burger'), W(2, 'insurance'), W(2, 'He'), W(3, 'years') - .35, W(4, 'Sunny'), W(4, 'Always'), W(4, 'Always', 1), W(7, 'And'), W(8, 'Hurricane'), W(8, 'It'), W(8, 'studio') - .75, W(10, 'The'), W(10, 'And', 1), W(10, 'middle'), W(13, 'It'), W(13, 'Go')]
RESET = freeze()
def frame(f):
    RESET()
    t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [] if m == 'list' else [int(lerp(a, b, k) * FPS) for a, b in zip(pts, pts[1:]) for k in ((.25, .85) if m == 'cc' else (.6,))]
    if m == 'list': print(','.join(str(int(lerp(a, b, .6) * FPS)) for a, b in zip(pts, pts[1:]))); fs = []
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
