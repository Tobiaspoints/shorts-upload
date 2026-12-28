"""Music story: Eminem, Lose Yourself. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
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
SKIN, HR = '#f0b594', '#5b3820'

def P(c, **k): k.setdefault('rz', 0); c.pose(**k)  # always reset the turn, so frames don't depend on render order

# ---------------------------------------------------------------- people
SK, BL = '#f2c0a0', '#f0d48a'
def em(kind='set'):
    """set = grey hoodie and navy beanie, bed = white tee and blond crop, old = black hoodie, cap and beard."""
    top = {'set': '#9aa3b2', 'bed': '#f4f1ea', 'old': '#26242c'}[kind]; c = Char(skin=SK, top=top, legs='#3f5f94' if kind != 'old' else '#26242c', shoe='#f4f1ea', eye='#3f7fc0', nose=.95, fat=1.02); c.hair = BL if kind != 'old' else '#4a3424'
    if kind != 'bed': hood(c, top)
    if kind == 'set':
        n = '#22356b'; o = cap_hair(c.head, n); o.scale = (.53, .505, .585); lathe([(.47, -.02), (.512, .0), (.516, .05), (.49, .12), (.44, .17)], (0, .01, .25), mat(n, .95, noise=.1), c.head, sc=(1, .94, 1))
    elif kind == 'bed':
        o = cap_hair(c.head, BL); o.scale = (.49, .465, .54); tufts(c.head, BL, [(x * .1, -.3 + .03 * abs(x), .43, .62) for x in range(-3, 4)] + [(x * .12, -.12, .52, .75) for x in range(-3, 4)] + [(x * .13, .08, .55, .8) for x in (-2, -1, 0, 1, 2)])
    else:
        k = mat('#1b1a20', .8); o = cap_hair(c.head, '#1b1a20'); o.scale = (.53, .505, .58); ball((.34, .28, .035), (0, -.6, .27), k, c.head, (.12, 0, 0)); ball(.035, (0, 0, .64), k, c.head)
        B = '#4a3424'; q = [(a, e) for a in range(-100, 101, 9) for e in (-8, -17, -26, -35, -44, -53, -62) if (abs(a) > 62 or e < -43) and (abs(a) > 78 or e < -10)]; tufts(c.head, B, [(.5 * math.sin(math.radians(a)) * math.cos(math.radians(e)), -.49 * math.cos(math.radians(a)) * math.cos(math.radians(e)), .56 * math.sin(math.radians(e)), .5) for a, e in q])
    for b in c.brows: b.data.materials[0] = mat(c.hair, .7)
    return c
def mekhi():
    c = Char(skin='#7a4a30', top='#e0a030', legs='#3a4a6a', shoe='#f4f1ea', eye='#2b1a12', fat=1.08, tall=1.04); c.hair = '#17120f'; hood(c, '#e0a030'); o = cap_hair(c.head, '#17120f'); o.scale = (.485, .46, .53)
    for b in c.brows: b.data.materials[0] = mat('#17120f', .7)
    return c
def luis():
    """Red basketball vest under a grey blazer."""
    c = Char(skin='#e2a480', top='#d8263a', legs='#2b3350', shoe='#26242c', sleeve='#9298a4', eye='#4a3020', fat=1.1, tall=1.02, nose=1.15); c.hair = '#3a2a20'
    shell(bodyprof(1.1), -pi * .3, pi * 1.3, mat('#9298a4', .9, noise=.06), c.body, (0, 0, c.h0 - .1), grow=.035); shell([(.35, -.3), (.36, -.1), (.36, .1)], -pi * .3, pi * 1.3, mat('#9298a4', .9, noise=.06), c.body, (0, 0, c.h0 - .1), grow=.035)
    text('8', (0, -.32, c.h0 + .22), '#ffffff', .26, c.body, font=FONT); cap_hair(c.head, '#3a2a20'); tufts(c.head, '#3a2a20', [(x * .14, -.2 + abs(x) * .04, .5, .95) for x in (-2, -1, 0, 1, 2)] + [(x * .46, .06, .05, .9) for x in (-1, 1)])
    for b in c.brows: b.data.materials[0] = mat('#3a2a20', .7)
    return c
def lady(top='#ff7aa8', col='#a5532a', sk='#e9a986', **k):
    c = Char(skin=sk, top=top, legs=k.pop('legs', '#ffffff'), shoe='#ffd92e', fat=.82, tall=.95, nose=.7, jaw=.9, eye='#4a6b8a', **k); c.hair = col; cap_hair(c.head, col)
    m = mat(col, .6); [ball((.14, .27, .43), (x * .47, .08, -.1), m, c.head, (0, x * .1, 0)) for x in (-1, 1)]; ball((.5, .26, .5), (0, .26, -.08), m, c.head); [ball((.13, .16, .13), (x * .5, -.06, -.46), m, c.head) for x in (-1, 1)]; ball((.3, .13, .16), (.17, -.3, .44), m, c.head, (0, .5, 0)); ball((.22, .12, .15), (-.26, -.27, .42), m, c.head, (0, -.7, 0))
    for b in c.brows: b.data.materials[0] = mat(col, .7)
    return c
def swirl(ns, t, c, r=.8, k=1., h=1.6, sp=1.5):
    """Notes spinning round a point."""
    for i, n in enumerate(ns):
        u = (t * .22 + i / len(ns)) % 1; a = t * sp + i * 2.4; n.location = V(*c) + V(r * (.6 + .5 * u) * math.cos(a), r * (.6 + .5 * u) * math.sin(a), h * u); q = .3 * k * math.sin(pi * u) ** .5 + .001; n.scale = (q, q, q); n.rotation_euler = (0, .3 * math.sin(t * 3 + i), .3 * math.sin(a))
def heart(m):
    n = 40; v = []; e = empty()
    for y in (-.07, .07):
        for i in range(n): a = 2 * pi * i / n; v.append((.0145 * 16 * math.sin(a) ** 3, y, .0145 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    o = add(mesh(v, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m, False), par=e); b = o.modifiers.new('b', 'BEVEL'); b.width = .035; b.segments = 3; return e
NC = ['#ffd92e', '#ff5a7a', '#3fa0ff', '#3fd0c0', '#ff8a3a']
def trophy(k=1., par=None):
    """Our own award: a gold star on a stand."""
    e = empty(par=par); g = mat('#ffc42e', .22, .12, metal=.75); cyl(.2, .14, (0, 0, .07), mat('#26242c', .3), e); cyl(.05, .3, (0, 0, .28), g, e, bev=0); st = [(.3 * (1 if i % 2 == 0 else .46) * math.sin(i * pi / 5), .3 * (1 if i % 2 == 0 else .46) * math.cos(i * pi / 5)) for i in range(10)]
    for y in (-.05,): v = [(x, y, z + .66) for x, z in st] + [(x, -y, z + .66) for x, z in st] + [(0, -.13, .66), (0, .13, .66)]; add(mesh(v, [((i + 1) % 10, i, 20) for i in range(10)] + [(10 + i, 10 + (i + 1) % 10, 21) for i in range(10)] + [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)], g, False), par=e)
    e.scale = (k, k, k); return e
def crowdchars(n, seed): return [villager(i + seed, False) for i in range(n)]

# ---------------------------------------------------------------- sets
use('BED')
room(5.4, 1.9, 3.5, '#5f7fd0', '#a8744a', beams=False); window(.75, 1.82, 2.2, 1.15, 1.35, '#24348a', 1.2); ball(.2, (.95, 1.79, 2.42), mat('#fff3c0', .5, 4)); [ball(.025, (x, 1.79, z), mat('#ffffff', .5, 5)) for x, z in ((.45, 2.6), (.6, 2.1), (1.1, 1.95))]; [box((.42, .1, 1.7), (.75 + x * .82, 1.72, 2.2), mat('#ff9a4a', .9, noise=.08), bev=.05) for x in (-1, 1)]
area((-2.2, -3.4, 3.1), (0, 0, 1), 200, 1.6, '#cfe0ff'); area((2.4, -1.6, 2.8), (-.3, 0, .9), 90, 1, '#9fb8ff'); LMP = area((-1.7, -.8, 1.8), (-.5, -.2, .9), 70, .5, '#ffd08a')
box((3.5, 1.5, .34), (.2, .45, .2), mat('#6a4430', .6, noise=.1), bev=.05); box((3.4, 1.42, .3), (.2, .45, .46), mat('#fff6ea', .9), bev=.12); box((.16, 1.55, 1.35), (-1.6, .45, .68), mat('#6a4430', .6, noise=.1), bev=.07)
PIL = ball((.42, .58, .2), (-1.0, .42, .68), mat('#ffffff', .9)); PIL.rotation_euler = (0, .15, 0)
DUV = empty(); lathe([(0, .3), (.5, .28), (.95, .2), (1.12, .04), (1.05, -.12), (0, -.14)], (0, 0, 0), mat('#ff7a4a', .95, noise=.05), DUV, sc=(1.0, .78, 1.6))
NS = empty((-.5, -1.0, -.2)); box((.85, .6, .72), (0, 0, .36), mat('#8a5a3c', .6, noise=.1), NS, bev=.05); box((.7, .03, .26), (0, -.3, .48), mat('#a8744a', .6), NS, bev=.02); ball(.035, (0, -.33, .48), '#ffd92e', NS)
TEL = empty((-.5, -1.0, .52)); box((.46, .36, .14), (0, 0, .07), mat('#e8283a', .3), TEL, bev=.06); cyl(.11, .03, (0, -.05, .15), mat('#fffaf0', .4), TEL); HS = empty((0, .02, .27), TEL); tube([(-.24, 0, 0), (-.12, 0, .05), (.12, 0, .05), (.24, 0, 0)], .045, mat('#e8283a', .3), HS); [ball((.085, .08, .06), (x * .25, 0, -.03), mat('#e8283a', .3), HS) for x in (-1, 1)]
RG = [tube([(x * (.42 + .13 * k) * math.cos(a), 0, .25 + (.42 + .13 * k) * math.sin(a)) for a in [lerp(-.45, .6, i / 8) for i in range(9)]], .02, mat('#ffd92e', .4, 1.5), TEL) for x in (-1, 1) for k in (0, 1, 2)]
for x, z, c in ((-1.75, 2.45, '#ff5a7a'), (-1.05, 2.72, '#ffd92e')): box((.62, .04, .8), (x, 1.83, z), mat(c, .8), bev=.01); ball((.15, .03, .15), (x, 1.8, z + .08), '#22356b')
EB = em('bed'); Z_ = [text('Z', (0, 0, 0), mat('#ffffff', .4, 1.5), .34, font=FONT, ext=.03) for _ in range(4)]; M1 = mascot((2.05, 1.2, .3), .24)
use('TITLE')
box((60, .1, 40), (0, 4.2, 0), mat('#2f7df0', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#4f94ff', .6), bev=0); area((-3, -4, 4.5), (0, 0, 1.4), 330, 2, '#fff2dc'); area((3.4, -2, 3), (0, 1, 1.6), 190, 2, '#ffd0a0'); area((0, 2, 5), (0, 3, 2), 200, 3, '#c0e0ff')
BR = empty((0, 2.6, 2.1)); cyl(1.9, .14, (0, 0, 0), mat('#17151c', .25), BR, (pi / 2, 0, 0), .03); [tube([(r * math.cos(a), -.075, r * math.sin(a)) for a in [2 * pi * i / 90 for i in range(91)]], .009, mat('#4b4858', .3), BR) for r in (1.75, 1.6, 1.45, 1.3, 1.15, 1.0)]; cyl(.72, .17, (0, 0, 0), mat('#ffd92e', .5), BR, (pi / 2, 0, 0), .01); [box((.32, .02, .07), (.36 * math.cos(a), -.095, .36 * math.sin(a)), '#e8283a', BR, (0, -a, 0), .01) for a in (0, 2.1, 4.2)]
ET = em('set'); TM = mic(1.3); NT = [note(NC[(i * 2) % 5]) for i in range(12)]
use('SET')
box((60, 60, .1), (0, 10, -.05), mat('#8f86a0', .9, noise=.08), bev=0); [box((3.0, 1.6, 4.2 + .7 * (i % 3)), (-6 + i * 3.05, 6, 2.1 + .35 * (i % 3)), mat(['#c8553d', '#d98a4a', '#a8483a', '#b56a4a', '#c8553d'][i], .9, noise=.08), bev=.05) for i in range(5)]; [box((.62, .06, .85), (-7 + i * 1.02, 5.17, z), mat('#ffd98a' if (i + int(z)) % 3 else '#7fb8e8', .3, .9), bev=.03) for i in range(15) for z in (1.5, 3.0)]
box((2.5, .12, .7), (0, 5.05, 3.9), mat('#26242c', .5), bev=.04); text('DETROIT', (0, 4.96, 3.9), mat('#ff5a7a', .4, 5), .5, font=FONT, ext=.02)
sun((.7, .25, .4), 2.6, '#ffe6c8'); area((0, -5, 3.4), (0, 0, 1.2), 220, 3, '#ffffff')
CAMR = empty((1.0, -1.2, 0)); [tube([(0, 0, 1.15), (.4 * math.cos(a), .4 * math.sin(a), 0)], .03, mat('#26242c', .5), CAMR) for a in (.5, 2.6, 4.7)]; box((.34, .62, .36), (0, 0, 1.36), mat('#26242c', .4), CAMR, bev=.05); cyl(.13, .28, (0, .42, 1.36), mat('#3a3a44', .3), CAMR, (pi / 2, 0, 0)); [cyl(.19, .1, (0, y, 1.7), mat('#3a3a44', .4), CAMR, (0, pi / 2, 0)) for y in (-.17, .2)]; ball(.035, (0, -.32, 1.45), mat('#ff2a2a', .4, 6), CAMR)
CLP = empty(); box((.62, .04, .42), (0, 0, 0), mat('#26242c', .5), CLP, bev=.02); text('8 MILE', (0, -.03, -.02), '#ffffff', .17, CLP, font=FONT); CLT = empty((-.31, 0, .22), CLP); box((.62, .045, .09), (.31, 0, .045), mat('#26242c', .5), CLT, bev=.01); [box((.08, .05, .09), (.08 + i * .155, -.004, .045), '#ffffff', CLT, (0, .5, 0), .005) for i in range(4)]
for x in (-2.4, 2.5): cyl(.03, 3.2, (x, 1.6, 1.6), '#26242c', bev=0); box((.6, .2, .5), (x, 1.5, 3.3), mat('#26242c', .4), bev=.05); box((.5, .04, .4), (x, 1.38, 3.3), mat('#fff3d0', .4, 6), bev=.02)
ES = em('set'); CW = crowdchars(5, 20); TRL = empty((-2.6, 3.4, 0)); box((3.2, 1.6, 1.9), (0, 0, 1.25), mat('#f4f1ea', .4), TRL, bev=.15); box((3.22, 1.62, .22), (0, 0, 1.1), mat('#ff8a3a', .4), TRL, bev=.05); box((.7, .06, 1.35), (.75, -.8, .95), mat('#c9d4e0', .4), TRL, bev=.04); box((.9, .06, .6), (-.6, -.8, 1.6), mat('#6fc4ff', .2, .4), TRL, bev=.05); [cyl(.28, .2, (x, -.7, .28), '#26242c', TRL, (pi / 2, 0, 0)) for x in (-1.0, 1.1)]; M2 = mascot((2.2, 3.0, .3), .3)
use('TRAIL')
room(4.0, 1.5, 3.0, '#e8c48a', '#9a6a44', beams=False); window(-.95, 1.42, 1.95, .8, .75, '#24348a', 1.2); area((-1.6, -3.0, 2.7), (0, 0, 1.2), 170, 1.3, '#ffe6c0'); area((1.7, -1.8, 2.3), (0, 0, 1.2), 90, .9, '#c0d8ff'); area((0, -.4, 2.75), (0, -.2, 1), 50, .8, '#ffd9a0')
box((2.6, .8, .1), (0, -.75, .86), mat('#c98a5a', .6, noise=.1), bev=.03); [box((.1, .7, .82), (x, -.75, .41), '#8a5a3c') for x in (-1.2, 1.2)]
NBK = empty((0, -.92, .92)); NBK.rotation_euler = (0, 0, .1); box((.52, .4, .03), (0, 0, 0), mat('#fffaf0', .8), NBK, bev=.008); box((.02, .4, .036), (0, 0, 0), '#d0c8b8', NBK, bev=0); [box((.16 + .04 * (i % 3), .012, .004), (x, .13 - i * .045, .018), '#33425f', NBK, bev=0) for x in (-.13, .13) for i in range(7)]; PEN = cyl(.013, .26, (0, 0, 0), '#ff5a4a'); BALLS = [ball(.075, p, mat('#fffaf0', .95)) for p in ((-.75, -.95, .97), (-.6, -.6, .97), (.7, -1.0, .97), (.9, -1.5, .06), (-.9, -1.6, .06), (.2, -1.75, .06))]
SY, SW = synth('#3fa0ff'); SY.location = (-.62, -.86, .92); SY.scale = [.92] * 3; MCT = empty((.55, -.9, .9)); cyl(.14, .03, (0, 0, .015), mat('#26242e', .5), MCT); cyl(.014, .46, (0, 0, .23), mat('#8b9097', .3, metal=.8), MCT, bev=0); ball((.085, .085, .13), (0, 0, .54), mat('#8a90a0', .4, metal=.5), MCT)
MIXB = empty((.0, 1.15, 0)); box((1.9, .55, .85), (.3, 0, .43), mat('#4a4a58', .5), MIXB, bev=.05); [ball(.035, (-.5 + i * .16, -.2, .88), mat(NC[i % 5], .4, .6), MIXB) for i in range(10)]; [box((.42, .4, .62), (x, .05, 1.18), mat('#26242e', .6), MIXB, bev=.04) for x in (-.35, .95)]; [cyl(.14, .05, (x, -.16, 1.12), mat('#6a6a78', .5), MIXB, (pi / 2, 0, 0)) for x in (-.35, .95)]
GTR = guitar('#d84a3a'); ETR = em('set'); MK = mekhi(); JB_ = villager(5, False); NTR = [note(NC[i % 5]) for i in range(9)]; HPH = empty(); tube([(.5 * math.sin(a), 0, .5 * math.cos(a) * 1.16) for a in [lerp(-1.5, 1.5, i / 12) for i in range(13)]], .032, '#26242e', HPH); [cyl(.13, .1, (x * .53, 0, 0), mat('#ff5a4a', .5), HPH, (0, pi / 2, 0)) for x in (-1, 1)]; M3 = mascot((1.45, 1.05, .95), .18)
use('CHART')
box((60, .1, 40), (0, 4.4, 0), mat('#ff5f4a', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#ff8a6a', .5), bev=0); area((-3, -4, 5), (0, 0, 1.8), 380, 2, '#fff6e6'); area((3.4, -2, 3.4), (0, 0, 1.8), 200, 2, '#ffe0c0')
CPD = empty((0, 1.4, 0)); box((1.7, 1.3, 1.5), (0, 0, .75), mat('#ffd92e', .45), CPD, bev=.07); text('1', (0, -.68, .8), '#e8283a', 1.2, CPD, font=FONT, ext=.05); [(box((1.1, 1.1, h), (x, 1.5, h / 2), mat('#ffb09a', .6), bev=.05), text(n, (x, .94, h - .4), '#ffffff', .55, font=FONT, ext=.02)) for x, h, n in ((-1.5, .95, '2'), (1.5, .7, '3'))]
ECH = em('set'); CF = [box((.11, .012, .075), (0, 0, 0), mat(NC[i % 5], .6), bev=0) for i in range(90)]; box((2.6, .1, .95), (0, 4.0, 5.0), mat('#26242c', .5), bev=.06); WKS = [text(f'WEEK {i + 1}', (0, 3.9, 5.0), mat('#ffd92e', .5, 1), .62, font=FONT, ext=.02) for i in range(12)]; M4 = mascot((2.35, 2.2, .32), .3)
use('OSC')
box((12, 5, .7), (0, 2.6, .35), mat('#c0392f', .5, noise=.06), bev=.03); box((30, 20, .1), (0, -6, -.05), mat('#3a1f3a', .9), bev=0); [cyl(.24, 7, (-5 + i * .44, 4.6 + .1 * (i % 2), 4.1), mat('#e8a92e' if i % 2 else '#d0902a', .6, metal=.15), bev=0) for i in range(24)]
BIG = [trophy(2.6) for _ in (0, 1)]; [setattr(b, 'location', (x, 3.7, .7)) for b, x in zip(BIG, (-1.95, 1.95))]; LEC = empty((0, 1.0, .7)); box((.72, .5, .78), (0, 0, .39), mat('#26242c', .3), LEC, bev=.05); box((.8, .56, .07), (0, 0, .8), mat('#ffc42e', .3, metal=.5), LEC, bev=.02); [tube([(x, .1, .83), (x * 1.0, -.02, 1.0), (x * .8, .1, 1.1)], .014, '#26242c', LEC) for x in (-.14, .14)]
area((-2.6, -2.4, 5), (0, 1.4, 1.6), 380, 1.4, '#fff0d0'); area((2.8, -1, 4), (0, 1.4, 1.6), 220, 1.4, '#ffd0a0'); area((0, 3.4, 5.4), (0, 1.4, 1.8), 170, 2, '#ffe0a0'); OCL = area((-1.5, -9, 4.6), (0, -2.6, 1.6), 0, 3, '#ffe8d0')
BS = lady('#7a4fd0', col='#e8c074', legs='#7a4fd0'); ENV = empty(); box((.62, .02, .42), (0, 0, 0), mat('#ffc42e', .4), ENV, bev=.01); box((.54, .02, .36), (0, -.012, .07), mat('#fffaf0', .8), ENV, bev=.005); LU = luis(); EO = em('old'); OM = mic(1.24); TR = trophy(.62); AUD = crowdchars(14, 140)
for i, c in enumerate(AUD): c.home = (-1.6 + (i % 5) * .8 + (.38 if (i // 5) % 2 else 0), -1.5 - (i // 5) * .95, -1.1 - .06 * (i // 5)); box((.14, .03, .08), (0, -.27, c.h0 + .5), '#26242c', c.body, bev=.01)
VLN = [villager(i + 170, False) for i in range(4)]; VI = []
for i in range(4): e = empty(); ball((.09, .05, .15), (0, 0, 0), mat('#a8522a', .3), e); ball((.075, .045, .1), (0, 0, .16), mat('#a8522a', .3), e); box((.03, .03, .26), (0, -.02, .36), '#26140c', e, bev=.005); VI.append(e)
CO = [box((.1, .012, .07), (0, 0, 0), mat(['#ffd92e', '#fff3c0', '#ffa92e'][i % 3], .4, .3), bev=0) for i in range(80)]; M5 = mascot((1.3, 3.2, .95), .24)

# ---------------------------------------------------------------- shots
BX, BZ = 1.02, .98
def wb(x, y, z): return (z - BZ, y - .45, BX - x)
def bed(t, ringing=False, z=True, **k):
    show('BED'); LMP.data.energy = 70; world('#5a78d0', '#8a7ad0', .6); EB.root.rotation_euler = (0, -pi / 2, 0); br = math.sin(t * 1.5); P(EB, **{**dict(t=t, L=wb(-.35, -.35, .72), R=wb(-.05, -.25, .86)), **k}); EB.root.location = (BX, .45, BZ); EB.root.rotation_euler = (0, -pi / 2, 0); DUV.location = (1.0, .45, .72 + .02 * br)
    for i, q in enumerate(Z_):
        f = (t * .38 + i / 4) % 1; q.location = (-.35 + .5 * f + .08 * math.sin(t * 2 + i), -.1, 1.5 + 1.25 * f) if z else (0, 0, -30); q.scale = [.25 + 1.1 * f] * 3; q.rotation_euler = (pi / 2, .25 * math.sin(t * 2 + i), 0)
    on = ringing and (t * 1.25) % 1 < .62; HS.location = (0, .02, .27 + (.05 * abs(math.sin(t * 34)) if on else 0)); HS.rotation_euler = (0, .09 * math.sin(t * 40) if on else 0, 0); TEL.rotation_euler = (0, 0, .05 * math.sin(t * 47) if on else 0); [vis(r, on) for r in RG]
SLEEP = dict(lid=1.0, brow=(.3, .1), head=(0, .06, 0))
def sleeper(t, u, **k): bed(t, mouth=dict(open=.22 + .16 * math.sin(t * 1.5), wide=.08), **SLEEP, **k); look(cam, (-.55 + .1 * u, -2.9 + .25 * u, 1.75), (-.45, .2, 1.18), 38, t=t, dof=(-.55, 0, 1.0))
def aud(t, front=True, still=False, amaze=False):
    for i, c in enumerate(AUD):
        x, y, z = c.home; j = 0 if still else abs(math.sin(t * 5 + i * 1.3)); w = .5 + .5 * math.sin(t * 17 + i)
        P(c, loc=(x, y + (.3 if front else 0), (.05 if front else z) + .08 * j), rz=0 if front else pi, t=t + i, head=(.12 * math.sin(t * 1.4 + i), -.08, .1 * math.sin(t * 2 + i)), lid=-.08, brow=(1.2, .1), mouth=dict(open=.65 if amaze else .35 + .4 * j, smile=0 if amaze else 1, wide=.1 if amaze else .15), L=(-.1 - .1 * w, -.5, 1.05) if not amaze else (-.42, -.42, 1.5), R=(.1 + .1 * w, -.5, 1.05) if not amaze else (.42, -.42, 1.5))
def osc(t, old=False):
    show('OSC'); world('#7a4a3a', '#a8603a', .55); OCL.data.energy = 0; gone(BS, LU, EO, *VLN, *AUD); [setattr(o, 'location', V(0, 0, -30)) for o in (ENV, TR, *VI, *CO)]; OM.location = (0, 0, -30); vis(LEC, True); LEC.location = (0, 1.0, .7) if not old else (0, 0, -30)
def rain(CF, t, x=0, y=0, z=5.2, w=2.6):
    for i, c in enumerate(CF): R = random.Random(i); f = (t * (.28 + .1 * R.random()) + R.random()) % 1; c.location = (x + R.uniform(-w, w) + .2 * math.sin(t * 2 + i), y + R.uniform(-2.2, 1.4), z * (1 - f)); c.rotation_euler = (t * 5 + i, t * 3 + i, i)
def s0(t, l, d, u):
    a = W(0, 'the', 0) - .06 if W(0, 'the', 0) > .5 else W(0, 'the', 1) - .06
    a = W(0, 'man') - .22
    if t < a: osc(t); BIG[0].rotation_euler = (0, 0, t); aud(t); OCL.data.energy = 620; rain(CO, t, 0, -3, 5.5, 2.6); TR.location = (0, -2.3, 1.95 + .1 * math.sin(t * 3)); TR.scale = [1.5] * 3; TR.rotation_euler = (0, 0, t * 2.2); look(cam, (.4 - .3 * u, -7.4 + .7 * l, 2.4), (0, -2, 2.05), 36, t=t, hand=.03, dof=(0, -2.3, 2.3))
    else: sleeper(t, (t - a) / (A(1) - a))
def s1(t, l, d, u):
    show('TITLE'); world('#8fc0ff', '#4f94ff', .7); BR.rotation_euler = (0, t * 1.6, 0); BR.scale = [back(l, 0, .45)] * 3; TM.location = (0, -.42, 0); b = abs(math.sin(t * 4.5)); m = .5 + .5 * math.sin(t * 14)
    P(ET, loc=(0, 0, .04 * b), t=t, head=(.12 * math.sin(t * 2), .06 * b, .06 * math.sin(t * 2.1)), lid=.3, brow=(.2, .7), mouth=dict(open=.3 + .5 * m, wide=.14, smile=0), L=(-.62, -.55, 1.3 + .22 * b), R=(.14, -.42, 1.24)); swirl(NT, t, (0, .6, .3), 1.35, 1.1, 2.9); look(cam, (-.5 + .5 * u, -5.6 + .7 * u, 1.35), (0, .4, 1.75), 34, t=t, dof=(0, -.2, 1.6))
def s2(t, l, d, u):
    show('SET'); world('#3a7ae8', '#ffb07a', .85); a = W(2, 'And') - .06; g = W(2, 'cameras') - .1; gone(*CW); f = t * 6
    for i, c in enumerate(CW[:4]): x, y, r = ((-1.35, -.2, .9), (1.45, .5, -.8), (-1.6, 1.4, .5), (1.0, -1.75, pi))[i]; P(c, loc=(x, y, 0), rz=r, t=t, head=(.1 * math.sin(t * 2 + i), 0, .05), lid=.2, mouth=dict(smile=.6, wide=.12), R=(.4, -.5, 1.1 + .1 * math.sin(t * 3 + i)))
    CLP.parent = CW[0].body; CLP.location = (.1, -.72, 1.32); CLT.rotation_euler = (0, -.5 * (1 - ss(l, .8, .95)), 0); CW[0].root.rotation_euler = (0, 0, .7)
    if t < a: P(ES, loc=(0, .3, 0), t=t, head=(.15 * math.sin(t * 1.5), 0, .04), look=(.2, 0), lid=.3, brow=(.1, .6), mouth=dict(open=.3 * abs(math.sin(t * 9)), wide=.12, smile=-.2), R=(.5, -.5, 1.15 + .08 * math.sin(t * 5)), L=(-.4, -.2, .8)); look(cam, (.5 - .4 * u, -5.6 + .5 * l, 1.9), (0, .4, 1.65), 35, t=t, dof=(0, 0, 1.6))
    else: k = ss(t, g, E(2)); run = t > g; P(ES, loc=(lerp(0, -1.75, k), lerp(.3, 2.35, k), .06 * abs(math.sin(f * 1.6)) * run), rz=pi + .75 if run else 0, t=t, head=(0, .1, 0), look=(-.5, 0), lid=.15, brow=(.6, 0), mouth=dict(smile=.5, wide=.11), feet=[(-.13, .32 * math.sin(f * 1.6) * run, .1 * max(0, math.cos(f * 1.6)) * run), (.13, -.32 * math.sin(f * 1.6) * run, .1 * max(0, -math.cos(f * 1.6)) * run)], L=(-.42, -.35 * math.sin(f * 1.6) * run, .95), R=(.42, .35 * math.sin(f * 1.6) * run, .95)); look(cam, (.6, -5.0 + .3 * k, 2.2), (lerp(-.1, -1.1, k), 1.2, 1.4), 34, t=t, dof=(-.6, 1.2, 1.5))
def trail(t, studio=True):
    show('TRAIL'); MIXB.location = (0, 1.15, 0); world('#ffd9a0', '#ffc88a', .6); gone(MK, JB_); vis(MIXB, studio); vis(SY, studio); vis(MCT, studio); GTR.parent = None; GTR.location = (0, 0, -30); [setattr(n, 'location', V(0, 0, -30)) for n in NTR]; HPH.parent = None; HPH.location = (0, 0, -30); [setattr(w.location, 'z', .115) for w in SW]; NBK.location = (0, -.92, .92); [vis(b, True) for b in BALLS]
def write(t, x=.12, **k):
    q = t * 13; h = (x + .1 * math.sin(t * 2.1) + .02 * math.sin(q), -.92, 1.0 + .015 * math.cos(q)); P(ETR, **{**dict(loc=(0, .05, .1), t=t, head=(-.05, .3, .04), look=(.05, -.5), lid=.4, brow=(.0, .7), mouth=dict(smile=-.15, wide=.09), R=(h[0], h[1] - .02, h[2] - .02), L=(-.3, -.8, .9)), **k}); PEN.location = (h[0] - .02, -.93, 1.06); PEN.rotation_euler = (.3, .45, 0)
def s3(t, l, d, u): trail(t, False); write(t); look(cam, (.35 - .3 * u, -3.7 + .6 * u, 2.25), (0, -.35, 1.3), 38, t=t, dof=(0, -.6, 1.3))
def s4(t, l, d, u):
    trail(t); write(t, head=(.35 * math.sin(l * 2.2), -.02, .05), look=(.3 * math.sin(l * 2.2), .1), lid=.02, brow=(1, 0), mouth=dict(open=.3, smile=.7, wide=.11), R=(.45, -.5, 1.25), L=(-.45, -.5, 1.25)); PEN.location = (0, 0, -30); k0, k1, k2 = W(4, 'Keyboards') - .1, W(4, 'microphone') - .1, W(4, 'the', 0) if False else W(4, 'lot') - .3
    a = W(4, 'squeezes') - .1; SY.location = (-.62, -.86, .92 + 1.9 * (1 - back(t, k0, k0 + .35))); MCT.location = (.55, -.9, .9 + 1.9 * (1 - back(t, k1, k1 + .35))); MIXB.location = (3.2 * (1 - back(t, a, a + .5)), 1.15, 0); NBK.location = (.05, -1.0, .92); look(cam, (-.3 + .5 * u, -4.5 + .3 * u, 1.9), (0, 0, 1.4), 36, t=t, dof=(0, -.5, 1.4))
def s5(t, l, d, u):
    trail(t); b = W(5, 'But') - .06; w = math.sin(t * 13) * (t < b); q = ss(t, b, b + .3); PEN.location = (0, 0, -30); vis(MCT, False); SY.location = (0, 0, -30); swirl(NTR, t, (-.3, -.2, .9), .9, .9 * (1 - q) + .001, 1.8)
    P(JB_, loc=(-.62, -.1, .1), rz=.25, t=t, head=(.1, .15 * abs(w), .1), lid=.3, brow=(.8, 0), mouth=dict(smile=lerp(1, -.3, q), wide=.13), L=(-.1, -.5, .8 + .07 * w), R=(.6, -.42, 1.08)); GTR.parent = JB_.body; GTR.location = (-.12, -.42, .82); GTR.rotation_euler = (0, -.38, 0); GTR.scale = [.8] * 3
    write(t, loc=(.58, .15, .1), rz=-.15, head=(-.2, .05 + .1 * abs(math.sin(t * 4.5)) * (1 - q), .15 * q), look=(.1, .45 * q), lid=.25, brow=(lerp(.4, 1, q), lerp(.2, -.5, q)), mouth=dict(smile=lerp(.7, -.5, q), wide=.1), R=(lerp(.35, .22, q), -.55, lerp(1.0, 1.3, q)), L=(-.35, -.4, .85)); PEN.location = (0, 0, -30); look(cam, (.1, -4.4 + .3 * u, 1.75), (0, 0, 1.45), 36, t=t)
def s6(t, l, d, u):
    trail(t); a = W(6, 'And') - .06; HPH.parent = ETR.head; HPH.location = (0, 0, .04); HPH.rotation_euler = (0, 0, 0)
    if t < a: write(t, brow=(.0, .9)); vis(SY, False); vis(MCT, False); look(cam, (-.3 + .2 * u, -2.7 + .1 * l, 2.0), (0, -.3, 1.45), 38, t=t, dof=(0, -.5, 1.5))
    else: q = t - a; m = .5 + .5 * math.sin(t * 15); b = abs(math.sin(t * 4.5)); MCT.location = (.2, -.95, .9); vis(SY, False); write(t, head=(-.05, .02 + .07 * b, .05), look=(.05, 0), lid=.3, brow=(-.1, 1.2), mouth=dict(open=.3 + .55 * m, wide=.14, smile=-.2), L=(-.55, -.6, 1.2 + .25 * b), R=(.5, -.55, 1.15 + .2 * (1 - b))); PEN.location = (0, 0, -30); look(cam, (.35 - .1 * q, -2.5 + .1 * q, 1.6), (.05, -.2, 1.6), 38, t=t, dof=(.1, -.5, 1.6))
def s7(t, l, d, u):
    trail(t); h = W(7, 'hears') - .1; kn = W(7, 'knows') - .1; b = abs(math.sin(t * 4.5)); PEN.location = (0, 0, -30); z = ss(t, kn, E(7)); SY.location = (0, 0, -30); vis(MCT, False); [vis(x, False) for x in BALLS]
    on = t > h; HPH.parent = MK.head; HPH.location = (0, 0, .04 + 1.6 * (1 - back(t, h - .3, h + .1))); HPH.rotation_euler = (0, 0, 0); swirl(NTR, t, (.45, .0, 1.0), .9, .9 * on + .001, 1.9)
    P(MK, loc=(.5, -.05, .1), rz=-.1, t=t, head=(-.1, .1 * b * on, .08), look=(-.1 * (1 - z), .1), lid=-.12 if t > kn else .3, brow=(1.2 if t > kn else .4, .1), mouth=dict(open=.6 if t > kn else 0, smile=.8, wide=.13), L=(-.55, -.3, 1.62) if t > kn else (-.4, -.3, .85), R=(.55, -.3, 1.62) if t > kn else (.4, -.3, .85)); write(t, loc=(-.62, .2, .1), rz=.35, head=(.4, 0, .05), look=(.5, 0), lid=.25, brow=(.5, 0), mouth=dict(smile=.7 * z, wide=.11), R=(.4, -.3, .85), L=(-.4, -.3, .85)); PEN.location = (0, 0, -30); look(cam, V(-.1, -4.5, 1.8).lerp(V(.3, -3.1, 1.75), z), V(0, 0, 1.5).lerp(V(.38, 0, 1.6), z), 36, t=t)
def s8(t, l, d, u):
    show('CHART'); world('#ffb8a0', '#ff8a6a', .75); a = W(8, 'number') - .1; k = back(t, a, a + .5); CPD.location = (0, 1.4, -1.55 * (1 - k)); z = CPD.location.z + 1.5; w0 = W(8, 'and') - .05; per = max(.12, (E(8) - .7 - w0) / 11); n = 0 if t < w0 else min(11, int((t - w0) / per) + 1); [vis(x, i == n) for i, x in enumerate(WKS)]; j = abs(math.sin(t * 5)) * ss(t, a + .4, a + .7)
    P(ECH, loc=(0, 1.4, z + .06 * j), t=t, head=(.08 * math.sin(t * 2), .06 * j, .05), lid=.35, brow=(.3, .5), mouth=dict(smile=.7, wide=.12), L=(-.2, -.46, 1.08), R=(.2, -.46, 1.14)); rain(CF, t, 0, .4) if t > a else [setattr(c, 'location', V(0, 0, -30)) for c in CF]; look(cam, V(.5, -6.6, 2.6).lerp(V(0, -5.3, 2.5), u), (0, 1.6, 2.7), 35, t=t, dof=(0, 1, 2.6))
def s9(t, l, d, u):
    osc(t); a = W(9, 'And') - .06; vis(LEC, False)
    if t < a: TR.location = (0, 1.2, 1.3 + .08 * math.sin(t * 2)); TR.scale = [2.0] * 3; TR.rotation_euler = (0, 0, t * 1.6); rain(CO, t, 0, 1.6, 5.5, 2.4); look(cam, (.3 - .3 * u, -2.6 + .4 * l, 2.3), (0, 1.3, 2.35), 36, t=t, dof=(0, 1.2, 2.3))
    else:
        TR.location = (.75, 1.3, .7); TR.scale = [1.5] * 3; TR.rotation_euler = (0, 0, .4 * math.sin(t)); q = t - a; P(EO, loc=(0, 60, -20)); P(LU, loc=(0, 60, -20)); aud(t, False, True); look(cam, V(.3, -5.6, 3.5).lerp(V(.5, -3.4, 2.6), ss(q, 0, 2.4)), (.3, 1.3, 1.9), 36, t=t, dof=(.75, 1.2, 1.7))
    vis(LEC, True) if False else None
def s10(t, l, d, u):
    g = W(10, 'So') - .15; k = ss(t, g, g + .35); bed(t, z=t > g + .9, lid=lerp(.3, 1, ss(t, g + .2, g + .8)), brow=(.5, .2), head=(.12 * math.sin(t * 5) * (1 - k), .06, .05), look=(.2, .3), mouth=dict(open=.4 * abs(math.sin(t * 11)) * (t < g) * (1 if (t * .6) % 1 < .7 else .2) + .12 * (t > g), wide=.09, smile=-.3 * (1 - k)), R=wb(-.05, -.25, .86)); LMP.data.energy = lerp(110, 8, k); look(cam, V(.35, -5.2, 2.25).lerp(V(-.15, -3.7, 1.9), ss(l, 0, d)), V(.0, .4, 1.25).lerp(V(-.35, .2, 1.2), u), 36, t=t, dof=(-.4, .1, 1.1))
def s11(t, l, d, u):
    osc(t); o = W(11, 'opens') - .1; r = W(11, 'And') - .05; op = ss(t, o, o + .4); P(BS, loc=(0, 1.75, .74), t=t, head=(.06 * math.sin(t * 2), lerp(.18, .0, ss(t, r, r + .3)), .05), look=(0, -.45 if t < r else .05), lid=.25 if t < r else -.12, brow=(.6 if t < r else 1.3, 0), mouth=dict(open=.0 if t < r else .35 + .35 * abs(math.sin(t * 10)), smile=.7, wide=.13), L=(-.26, -.7, .86), R=(.26, -.7, .86)); ENV.location = (0, .98, 1.55); ENV.rotation_euler = (-.35, 0, .04 * math.sin(t * 3)); ENV.children[1].location.z = .07 + .14 * op
    look(cam, V(.3, -2.6, 2.3).lerp(V(0, -1.4, 2.35), u), (0, 1.6, 2.2), 36, t=t, dof=(0, 1.3, 2.3))
def s12(t, l, d, u):
    osc(t); a = W(12, 'Just') - .06
    if t < a: aud(t, amaze=True); OCL.data.energy = 620; look(cam, (.2, -7.0 + .3 * l, 2.2), (0, -2, 1.7), 36, t=t, dof=(0, -2.6, 1.7))
    else:
        k = ss(t, a, E(12) - .3); f = t * 11; x = lerp(-2.6, .15, k); on = k < .97; P(LU, loc=(x, 1.75 - .2 * k, .7 + .1 * abs(math.sin(f)) * on), rz=1.0 * (1 - ss(k, .8, 1)), t=t, lean=.12 * on, head=(-.6 * (1 - ss(k, .8, 1)), 0, .06 * math.sin(f)), lid=-.1, brow=(1.2, 0), mouth=dict(open=.7, smile=1, wide=.15), feet=[(-.13, .38 * math.sin(f) * on, .16 * max(0, math.cos(f)) * on), (.13, -.38 * math.sin(f) * on, .16 * max(0, -math.cos(f)) * on)], L=(-.5, -.4 * math.sin(f) * on - .1, 1.2), R=(.5, .4 * math.sin(f) * on - .1, 1.2 + .5 * ss(k, .85, 1))); LEC.location = (.95, 1.3, .7); aud(t, False); look(cam, (lerp(-.9, .15, k), -3.3, 2.4), (lerp(-1.3, .15, k), 1.4, 1.85), 36, t=t, dof=(x, 1.4, 1.9))
def s13(t, l, d, u):
    w = W(13, 'annoyed') - .5; k = ss(t, w, w + .3); bed(t, ringing=True, z=t < w, lid=lerp(1, .42, k), brow=(lerp(.3, -.3, k), lerp(-.1, 1.5, k)), head=(0, .06 + .06 * k, .05 * math.sin(t * 6) * k), look=(-.2 * k, -.4 * k), mouth=dict(open=.0, smile=-.9 * k, wide=.11), R=wb(lerp(-.05, -.4, ss(t, W(13, 'woken') - .2, E(13))), lerp(-.25, -.9, ss(t, W(13, 'woken') - .2, E(13))), 1.05))
    look(cam, V(-.45, -3.0, 1.55).lerp(V(-.45, -3.5, 1.85), k), V(-.5, -1.0, .92).lerp(V(-.48, -.4, 1.05), k), 38, t=t, dof=(-.5, -1.1, .9) if t < w else (-.5, -.2, 1))
def s14(t, l, d, u):
    k = ss(l, .3, .55); bed(t, z=False, lid=lerp(.4, -.2, k), brow=(lerp(-.3, 1.5, k), lerp(1.2, -.1, k)), head=(0, .0, 0), look=(0, 0), mouth=dict(open=.75 * k, smile=0, wide=.1), R=wb(-.78, -.1, 1.52)); HS.location = (0, 0, -30); look(cam, (-.5, -2.7 + .4 * u, 1.7), (-.5, .1, 1.12), 40, t=t, dof=(-.5, 0, 1))
def s15(t, l, d, u):
    osc(t, True); b = abs(math.sin(t * 4.5)); m = .5 + .5 * math.sin(t * 15); a = W(15, 'And') - .05; r = back(l, 0, .8); OM.location = (0, .95, .7)
    for i, (c, v) in enumerate(zip(VLN, VI)): x = (-1.75, -1.05, 1.05, 1.75)[i]; q = math.sin(t * 7 + i * .4); P(c, loc=(x, 3.0 - .3 * (i % 3 == 0), .7), t=t, head=(.1, .1, .3), lid=.7, L=(-.3, -.5, 1.18), R=(.05 + .16 * q, -.6, 1.2)); v.parent = c.body; v.location = (-.2, -.5, 1.22); v.rotation_euler = (0, -1.1, .2); v.scale = [1.2] * 3
    sad = t > a; P(EO, loc=(0, 1.55, .7 - 2.0 * (1 - r)), t=t, head=(.1 * math.sin(t * 2), .05 * b, .05) if not sad else (-.05, .06, .12), lid=.3 if not sad else .15, brow=(.0, .9) if not sad else (1, -.9), mouth=dict(open=.3 + .5 * m, wide=.13, smile=0) if not sad else dict(open=.0, smile=.6, wide=.12), L=(-.6, -.55, 1.25 + .25 * b) if not sad else (-.5, -.45, 1.3), R=(.12, -.42, 1.2) if not sad else (.5, -.45, 1.3)); aud(t, False) if t < a else None
    if t < a: look(cam, V(.4, -5.6, 3.1).lerp(V(.1, -3.9, 2.5), u), (0, 1.5, 2.05), 36, t=t, dof=(0, 1.3, 2.1))
    else: OM.location = (0, 0, -30); aud(t, False); look(cam, (.2, -1.9 + .2 * (t - a), 2.2), (0, 1.5, 2.2), 38, t=t, dof=(0, 1.1, 2.2))
def s16(t, l, d, u):
    a = W(16, 'And') - .06
    if t < a:
        show('TITLE'); world('#8fc0ff', '#4f94ff', .7); BR.rotation_euler = (0, t * 1.6, 0); BR.scale = [1] * 3; TM.location = (0, -.42, 0); b = abs(math.sin(t * 4.5)); m = .5 + .5 * math.sin(t * 14); P(ET, loc=(0, 0, .06 * b), t=t, head=(.1 * math.sin(t * 2), .06 * b, 0), lid=.25, brow=(.0, .9), mouth=dict(open=.3 + .55 * m, wide=.14, smile=0), L=(-.6, -.5, 1.65 + .1 * b), R=(.14, -.42, 1.24)); swirl(NT, t, (0, .6, .3), 1.35, 1.1, 2.9); look(cam, (.4 - .4 * u, -4.4 + .5 * u, 1.4), (0, .2, 1.72), 36, t=t, dof=(0, -.2, 1.6))
    else: sleeper(t, lerp(-.4, 0, (t - a) / (END - a)))

L_ = len(TL); END = E(L_ - 1)
CUT = [(A(i) if i else 0, globals()[f's{i}']) for i in range(L_)]
SUB = [W(0, 'man') - .2, W(2, 'And'), W(5, 'But'), W(6, 'And'), W(7, 'knows'), W(9, 'And'), W(10, 'So'), W(11, 'And'), W(12, 'Just'), W(13, 'annoyed') - .4, W(15, 'And'), W(16, 'And')]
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
