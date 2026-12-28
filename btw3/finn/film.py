"""Music story: Finn Askew, Music All Over Her Body. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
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

# ---------------------------------------------------------------- people
def shaggy(H, col, full=True):
    tufts(H, col, [(x * .47, y, z, k) for x in (-1, 1) for y, z, k in ((-.12, .16, .75), (.02, .02, 1.05), (.12, -.14, 1.1), (.22, -.28, 1.0), (.2, .12, 1.1))] + [(x * .16, .42, z, 1.25) for x in (-2, -1, 0, 1, 2) for z in (-.3, -.08, .16)])
    if full: tufts(H, col, [(-.3, -.27, .38, 1.1), (-.12, -.36, .42, 1.15), (.08, -.37, .43, 1.1), (.26, -.3, .4, 1.1), (-.34, -.1, .46, 1.2), (.34, -.08, .46, 1.2), (0, -.18, .54, 1.4), (-.18, .05, .56, 1.4), (.2, .06, .56, 1.4), (0, .25, .5, 1.6)])
def finn(cap=True, **k):
    c = Char(**{**dict(skin=SKIN, top='#23212a', legs='#4a6fa5', shoe='#f2ede2', eye='#4a6b4a'), **k}); c.hair = HR
    cap_hair(c.head, HR); shaggy(c.head, HR, not cap)
    ball((.12, .012, .1), (-.0, -.275, c.h0 + .22), mat('#f6f1e4', .7), c.body); ball((.05, .012, .05), (0, -.29, c.h0 + .22), mat('#ff8a3a', .7), c.body)
    for b in c.brows: b.data.materials[0] = mat(HR, .7)
    if cap:
        n = mat('#2b3f78', .85, noise=.06); o = cap_hair(c.head, '#2b3f78'); o.scale = (.545, .52, .59); o.location.z += .04; ball((.3, .24, .035), (0, .62, .2), n, c.head, (-.25, 0, 0)); ball(.035, (0, .02, .66), n, c.head)
        tufts(c.head, HR, [(-.2, -.4, .3, .75), (0, -.43, .32, .85), (.2, -.4, .3, .75)])
    return c
def bieber():
    c = Char(skin='#edb894', top='#f4efe4', legs='#8b7d5c', shoe='#f2ede2', sleeve='#8f9468', eye='#6b4a2a', fat=.95, tall=1.0); c.hair = '#8a6238'
    shell(bodyprof(.95), -pi * .33, pi * 1.33, mat('#8f9468', .9, noise=.08), c.body, (0, 0, c.h0 - .1), grow=.03); shell([(.3, -.2), (.32, -.05), (.33, .1)], -pi * .33, pi * 1.33, mat('#8f9468', .9, noise=.08), c.body, (0, 0, c.h0 - .1), grow=.035)
    o = cap_hair(c.head, '#8a6238'); o.scale = (.49, .465, .54); tufts(c.head, '#9a7044', [(x * .11, -.27 + .03 * abs(x), .46, .75) for x in (-2, -1, 0, 1, 2)] + [(x * .12, -.05, .54, .8) for x in (-2, -1, 0, 1, 2)])
    g = mat('#121116', .08); c.shades = empty(par=c.head)
    for x in (-1, 1): box((.3, .05, .15), (x * .18, -.485, .1), g, c.shades, (0, x * .1, x * .16), .05); box((.03, .42, .04), (x * .46, -.24, .13), g, c.shades, (0, 0, x * .08), .01)
    box((.12, .04, .04), (0, -.51, .13), g, c.shades, bev=.01)
    tube([(.17 * math.sin(a), -.2 - .1 * math.cos(a) * .9, c.nz - .2 - .1 * math.cos(a)) for a in [lerp(-1.4, 1.4, i / 10) for i in range(11)]], .012, mat('#e8c25a', .2, metal=.9), c.body)
    return c
def lady(top='#ff7aa8', col='#a5532a', sk='#e9a986', **k):
    c = Char(skin=sk, top=top, legs=k.pop('legs', '#ffffff'), shoe='#ffd92e', fat=.82, tall=.95, nose=.7, jaw=.9, eye='#4a6b8a', **k); c.hair = col; cap_hair(c.head, col)
    tufts(c.head, col, [(x * .5, y, z, k2) for x in (-1, 1) for y, z, k2 in ((-.05, .1, 1.1), (.0, -.12, 1.2), (.04, -.34, 1.25), (.06, -.54, 1.1))] + [(x * .2, .44, z, 1.4) for x in (-1, 0, 1) for z in (-.5, -.25, 0, .2)] + [(-.26, -.32, .34, .95), (-.06, -.38, .4, 1), (.16, -.36, .38, .95), (0, .1, .56, 1.7)])
    for b in c.brows: b.data.materials[0] = mat(col, .7)
    return c
def kstar():
    c = Char(skin='#f3c9a8', top='#7a4fd0', legs='#26242e', shoe='#f2ede2', fat=.92, nose=.75, eye='#2b1a12'); c.hair = '#17141a'; cap_hair(c.head, '#17141a'); tufts(c.head, '#17141a', [(-.3, -.3, .32, 1.1), (-.14, -.39, .34, 1.1), (.05, -.41, .36, 1.05), (.24, -.35, .36, 1.1), (0, -.02, .47, 1.7), (-.2, .0, .47, 1.5), (.2, .0, .47, 1.5), (-.47, -.05, .14, 1), (.47, -.05, .14, 1)])
    for b in c.brows: b.data.materials[0] = mat('#17141a', .7)
    return c
def P(c, **k): k.setdefault('rz', 0); c.pose(**k)  # always reset the turn, so frames don't depend on render order
def swirl(ns, t, c, r=.8, k=1., h=1.6, sp=1.5):
    """Notes spinning round a point."""
    for i, n in enumerate(ns):
        u = (t * .22 + i / len(ns)) % 1; a = t * sp + i * 2.4; n.location = V(*c) + V(r * (.6 + .5 * u) * math.cos(a), r * (.6 + .5 * u) * math.sin(a), h * u); q = .3 * k * math.sin(pi * u) ** .5 + .001; n.scale = (q, q, q); n.rotation_euler = (0, .3 * math.sin(t * 3 + i), .3 * math.sin(a))
def heart(m):
    n = 40; v = []; e = empty()
    for y in (-.07, .07):
        for i in range(n): a = 2 * pi * i / n; v.append((.0145 * 16 * math.sin(a) ** 3, y, .0145 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    o = add(mesh(v, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m, False), par=e); b = o.modifiers.new('b', 'BEVEL'); b.width = .035; b.segments = 3; return e
NC = ['#ffd92e', '#ff5a7a', '#6a3df0', '#3fd0c0', '#ff8a3a']
def hide(m, loc, k=.2, rz=0): m.location = loc; m.scale = (k, k, k); m.rotation_euler = (0, 0, rz)

# ---------------------------------------------------------------- sets
use('BED')
room(5.4, 1.9, 3.5, '#ffb7a0', '#c98a5a', beams=False); window(.75, 1.82, 2.2, 1.15, 1.35, '#fff0b8', 3.2); [box((.42, .1, 1.7), (.75 + x * .82, 1.72, 2.2), mat('#ff7f6a', .9, noise=.08), bev=.05) for x in (-1, 1)]
area((-2.2, -3.4, 3.1), (0, 0, 1), 190, 1.6, '#ffe2c0'); area((2.4, -1.6, 2.8), (-.3, 0, .9), 150, 1, '#ffd38a'); area((0, -4, 1.2), (0, 0, .9), 40, 1.5, '#ffc8e0')
box((3.5, 1.5, .34), (.2, .45, .2), mat('#8a5a34', .6, noise=.1), bev=.05); box((3.4, 1.42, .3), (.2, .45, .46), mat('#fff6ea', .9), bev=.12); box((.16, 1.55, 1.35), (-1.6, .45, .68), mat('#8a5a34', .6, noise=.1), bev=.07)
PIL = ball((.42, .58, .2), (-1.0, .42, .68), mat('#ffffff', .9)); PIL.rotation_euler = (0, .15, 0)
DUV = empty(); lathe([(0, .3), (.5, .28), (.95, .2), (1.12, .04), (1.05, -.12), (0, -.14)], (0, 0, 0), mat('#6fa8e0', .95, noise=.05), DUV, sc=(1.0, .78, 1.6)); [ball((.09, .09, .03), (x, y, .445 - .2 * (x * x + y * y)), mat('#ffffff', .9), DUV) for x, y in ((-.4, -.3), (.1, -.42), (.5, -.2), (-.1, 0), (-.5, .2), (.3, .2))]
NS = empty((-.55, -1.05, 0)); cyl(.42, .08, (0, 0, .58), mat('#ffd92e', .5), NS, bev=.03); [cyl(.035, .56, (x, y, .28), mat('#8a5a34', .6), NS, bev=0) for x, y in ((-.24, -.18), (.24, -.18), (0, .25))]
SY, SW = synth(); SY.location = (-.5, -1.1, .63); SGL = area((-.5, -1.4, 1.9), (-.5, -1.1, .7), 0, .5, '#ffe28a')
CLK = empty((.95, -.62, .0)); box((.5, .5, .72), (0, 0, .36), mat('#a86a3c', .6, noise=.1), CLK, bev=.04); ck = empty((0, -.05, .98), CLK); cyl(.23, .12, (0, 0, 0), mat('#ff5a4a', .35), ck, (pi / 2, 0, 0), .03); cyl(.19, .02, (0, -.065, 0), mat('#fffaf0', .5), ck, (pi / 2, 0, 0), 0); [ball((.09, .06, .07), (x * .13, 0, .24), mat('#ffd92e', .3, metal=.5), ck, (0, x * .5, 0)) for x in (-1, 1)]; box((.022, .02, .15), (0, -.085, .06), '#17151c', ck, bev=0); box((.12, .02, .026), (-.055, -.085, 0), '#17151c', ck, bev=0); [ball(.035, (x * .12, 0, -.24), '#17151c', ck) for x in (-1, 1)]
for x, z, c in ((-1.75, 2.45, '#6a3df0'), (-1.05, 2.75, '#3fd0c0'), (-1.15, 2.02, '#ffd92e')): box((.6, .04, .6), (x, 1.83, z), '#fffaf0', bev=.01); box((.48, .05, .48), (x, 1.82, z), mat(c, .8), bev=.01); ball((.12, .03, .12), (x, 1.79, z), mat('#fffaf0', .8))
LT = [ball(.05, (-2.5 + i * .33, 1.78, 3.22 - .16 * math.sin(pi * ((i * .33) % 1.65) / 1.65)), mat(NC[i % 5], .4, 4)) for i in range(16)]
FB = finn(cap=False); GB = lady('#fff0c8', legs='#ff9ab8'); MUG = empty(); cyl(.085, .17, (0, 0, 0), '#6a3df0', MUG); tube([(.08, 0, .05), (.15, 0, .03), (.15, 0, -.04), (.08, 0, -.05)], .016, '#6a3df0', MUG)
NB = [note(NC[i % 5]) for i in range(10)]; M1 = mascot((2.05, 1.2, .3), .24)

use('TITLE')
box((60, .1, 40), (0, 4.2, 0), mat('#ff5f9a', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#ff86b2', .6), bev=0); area((-3, -4, 4.5), (0, 0, 1.4), 330, 2, '#fff2dc'); area((3.4, -2, 3), (0, 1, 1.6), 190, 2, '#ffd0f0'); area((0, 2, 5), (0, 3, 2), 200, 3, '#ffe0a0')
BR = empty((0, 2.6, 2.1)); cyl(1.9, .14, (0, 0, 0), mat('#17151c', .25), BR, (pi / 2, 0, 0), .03); [tube([(r * math.cos(a), -.075, r * math.sin(a)) for a in [2 * pi * i / 90 for i in range(91)]], .009, mat('#4b4858', .3), BR) for r in (1.75, 1.6, 1.45, 1.3, 1.15, 1.0)]; cyl(.72, .17, (0, 0, 0), mat('#ffd92e', .5), BR, (pi / 2, 0, 0), .01); [box((.32, .02, .07), (.36 * math.cos(a), -.095, .36 * math.sin(a)), '#ff5f9a', BR, (0, -a, 0), .01) for a in (0, 2.1, 4.2)]
FT = finn(); TM = mic(1.3); GT = guitar(); NT = [note(NC[(i * 2) % 5]) for i in range(12)]

use('TOWN')
box((60, 60, .1), (0, 20, -.05), mat('#55c23a', .95, noise=.1), bev=0); box((4.4, 30, .06), (0, 6, 0), mat('#f0b878', .95, noise=.06), bev=.02)
for x, y, r in ((-9, 26, 9), (3, 30, 11), (13, 27, 8), (-16, 32, 10)): ball((r, r * .6, r * .55), (x, y, -.6), mat('#35a83a' if x > 0 else '#55c23a', .95, noise=.12))
for i, (x, y, rz, wl) in enumerate(((-3.7, 3.4, .5, '#fff1d6'), (3.7, 3.2, -.5, '#ffd9c2'), (-3.3, 7.4, .25, '#e4ecf4'), (3.4, 7.2, -.25, '#fff1d6'), (0, 13, 0, '#ffe3ee'))): house(x, y, 2.5, 2.4, rz, wall=wl, roof=['#c8553d', '#5f7f9c', '#b5642e'][i % 3])
box((1.1, 1.1, 4.6), (1.5, 15, 2.3), mat('#d8cdb8', .95, noise=.08), bev=.04); lathe([(.85, 0), (.4, 1.1), (0, 2.4)], (1.5, 15, 4.6), '#7d8aa0', n=4, sub=1)
for x, y, z, k in ((-5, 24, 11, 1.3), (4.5, 26, 13, 1.6), (0, 28, 9.6, 1.0)): cloud(x, y, z, k)
sun((.75, .25, .5), 3.6, '#fff0d0'); area((0, -5, 3), (0, 0, 1.2), 150, 3, '#ffffff')
SG = empty((1.2, 1.3, 0)); [cyl(.05, 1.9, (x, 0, .95), mat('#fffaf0', .5), SG, bev=0) for x in (-.62, .62)]; box((1.75, .08, .72), (0, -.05, 1.75), mat('#fffaf0', .5), SG, bev=.04); text('WELLINGTON', (0, -.1, 1.86), '#1b1920', .235, SG, font=FONT); text('SOMERSET', (0, -.1, 1.6), '#1b1920', .165, SG, font=FONT)
def sheep(x, y, rz):
    e = empty((x, y, 0)); e.rotation_euler = (0, 0, rz); [ball(.2, (.26 * math.cos(a), .18 * math.sin(a), .48 + .07 * (i % 2)), mat('#fffaf0', .95), e) for i, a in enumerate([2 * pi * i / 7 for i in range(7)])]; ball(.27, (0, 0, .52), mat('#fffaf0', .95), e); ball((.13, .12, .15), (.42, 0, .6), '#2b2630', e); [cyl(.035, .35, (x2, y2, .17), '#2b2630', e, bev=0) for x2 in (-.15, .15) for y2 in (-.1, .1)]; return e
sheep(-1.9, 1.6, .4); sheep(-2.5, .5, -.5)
FK = finn(cap=False, tall=.74, fat=.9); GK = guitar('#ff8a3a'); FW = finn(); TP = [villager(i + 20, False) for i in range(9)]; BAN = empty(); box((1.9, .04, .6), (0, 0, 0), mat('#ffd92e', .8), BAN, bev=.02); text('FINN!', (0, -.04, 0), '#d8294f', .5, BAN, font=FONT)
M2 = mascot((-2.45, 2.3, .28), .26, .0)

use('TEEN')
room(5, 1.9, 3.4, '#7fa8f0', '#b98a5e', beams=False); area((-2, -3.2, 3), (0, 0, 1.2), 190, 1.5, '#ffe6c8'); area((2.3, -1.8, 2.6), (0, 0, 1.2), 90, 1, '#d8c8ff'); LPL = area((.1, -.55, 1.35), (0, .5, 1.5), 26, .4, '#9fe0ff')
box((2.7, .85, .1), (0, -.75, .86), mat('#d9955c', .6, noise=.1), bev=.03); [box((.1, .7, .82), (x, -.75, .41), '#a86a3c') for x in (-1.2, 1.2)]
LP = empty((-.55, -.8, .92)); LP.rotation_euler = (0, 0, .45); box((.72, .48, .035), (0, 0, 0), mat('#c9ced6', .3), LP, bev=.012); sc = empty((0, .24, .02), LP); sc.rotation_euler = (-.28, 0, 0); box((.72, .03, .5), (0, 0, .25), mat('#c9ced6', .3), sc, bev=.012); box((.66, .02, .44), (0, -.012, .25), mat('#ffffff', .3, .6), sc, bev=.005); box((.26, .02, .18), (0, -.026, .27), mat('#f0282a', .4, .8), sc, bev=.05); add(mesh([(-.045, -.042, .21), (.06, -.042, .27), (-.045, -.042, .33)], [(0, 1, 2)], mat('#ffffff', .4, 1), False), par=sc)
CM = empty((.42, -.95, .9)); cyl(.14, .03, (0, 0, .015), mat('#26242e', .5), CM); cyl(.014, .5, (0, 0, .25), mat('#8b9097', .3, metal=.8), CM, bev=0); ball((.085, .085, .13), (0, 0, .58), mat('#8a90a0', .4, metal=.5), CM); cyl(.09, .05, (0, 0, .5), '#26242e', CM); TAG = box((.27, .02, .19), (.2, -.03, .3), mat('#ffd92e', .7), CM, bev=.02); text('£20', (.2, -.05, .3), '#1b1920', .125, CM, font=FONT)
for x, z, c, w in ((-1.6, 2.3, '#ff5a7a', .7), (-.72, 2.5, '#ffd92e', .62), (.9, 2.45, '#3fd0c0', .7), (1.75, 2.2, '#ff8a3a', .62)): box((w, .03, w * 1.3), (x, 1.83, z), mat(c, .85), bev=.005); ball((w * .2, .02, w * .2), (x, 1.81, z + .08), '#1b1920'); box((w * .6, .02, .05), (x, 1.81, z - w * .42), '#1b1920', bev=0)
box((1.0, 1.7, .5), (1.95, .9, .28), mat('#ff7f6a', .95, noise=.06), bev=.14); GQ = guitar('#d9a441'); GQ.location = (-1.75, 1.5, .55); GQ.rotation_euler = (.15, -1.35, 0)
FN = finn(cap=False, tall=.94, fat=.92); RZ = empty(); record(RZ, '#ff5a7a').rotation_euler = (pi / 2, 0, 0); text('ROSES', (0, -.035, .0), '#fffaf0', .06, RZ, font=FONT); BIN = lathe([(.24, 0), (.27, .02), (.33, .55), (.35, .57), (.31, .56), (.25, .05), (0, .04)], (1.05, -.55, 0), mat('#3fd0c0', .5)); M3 = mascot((1.95, 1.3, .62), .22)

use('BKK')
box((40, 40, .1), (0, 8, -.05), mat('#5a3f78', .7), bev=0); skyline(15, 12, 5, 0, '#6a4a94')
for i, (x, y) in enumerate(((-2.9, 3.6), (2.6, 3.8), (-4.2, 7), (4, 7.5))): palm(x, y, 5.2 + i * .4, i)
for x, h in ((-1.2, 3.4), (1.3, 3.0)):  # golden temple roofs
    lathe([(1.0, 0), (.95, .5), (.55, .9), (.5, 1.4), (.25, 1.8), (.12, 2.6), (0, h + .8)], (x, 9.5, 1.6), mat('#ffc23a', .3, .25, metal=.3)); box((2.2, 1.6, 1.6), (x, 9.5, .8), mat('#e8503a', .7), bev=.05)
for r in range(3): [ball((.16, .16, .2), (-3 + i * .75, 2.4 + r * 1.8, 3.9 + r * .55 - .35 * math.sin(pi * i / 8)), mat(['#ff5a4a', '#ffd92e', '#ff8a3a'][(i + r) % 3], .5, 4.5)) for i in range(9)]
area((-3, -4, 4.5), (0, 0, 1.4), 330, 2, '#ffd9a8'); area((3.4, -2, 3.5), (0, 1, 1.4), 190, 2, '#ff9ad0'); BC = [villager(i + 60, False) for i in range(8)]; BP = [phone(['#ff5a7a', '#ffd92e', '#3fd0c0'][i % 3]) for i in range(8)]; NK = [note(NC[(i * 3) % 5]) for i in range(10)]; M4 = mascot((2.0, 2.6, .3), .28, -.1)
use('KP')
box((60, .1, 40), (0, 3.4, 0), mat('#a06bff', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#b890ff', .6), bev=0); area((-3, -4, 4), (0, 0, 1.5), 300, 2, '#fff2ff'); area((3, -2, 2.6), (0, 0, 1.5), 150, 1.5, '#ffd0a8'); KS = kstar(); KH = phone(); HT = []
HT = [heart(mat('#ff2f62', .3, .4)) for i in range(9)]

use('OFFICE')
box((40, 40, .1), (0, 8, -.05), mat('#f0c890', .9, noise=.05), bev=0); box((9, 3, 12), (0, 5.2, 6), mat('#e8785a', .7), bev=.05); [box((1.15, .06, 1.35), (-3.6 + i * 1.44, 3.68, 4.3 + j * 1.75), mat('#6fc4ff', .15, .4), bev=.03) for i in range(6) for j in range(4)]
box((2.5, .1, 2.75), (0, 3.65, 1.38), mat('#3a4a70', .4), bev=.04); DR = [empty((x * 1.1, 3.55, 0)) for x in (-1, 1)]; [box((1.06, .06, 2.45), (-x * .54, 0, 1.25), mat('#cfe6ff', .12, .5), d, bev=.03) for x, d in zip((-1, 1), DR)]; box((3.7, .16, .72), (0, 3.55, 3.12), mat('#1b1920', .5), bev=.05); text('RECORD LABEL', (0, 3.45, 3.12), mat('#ffd92e', .4, 2.5), .46, font=FONT)
sun((.7, .2, -.4), 3.2, '#fff0d8'); area((0, -5, 3), (0, 0, 1.2), 160, 3, '#ffffff'); FO = finn(); GO = guitar(); CB = empty(); box((.62, .46, .4), (0, 0, 0), mat('#c99058', .9), CB, bev=.02); [box((.34, .02, .34), (-.1 + i * .1, -.05 + i * .1, .22), mat(c, .8), CB, bev=.004) for i, c in enumerate(('#ff5a7a', '#ffd92e', '#3fd0c0'))]; M5 = mascot((-3.0, 2.6, .28), .3, .1); palm(3.4, 2.5, 2.4, 3)

use('CLUB')
box((30, 30, .1), (0, 5, -.05), mat('#2a1650', .3), bev=0); [box((.94, .94, .05), (-3.5 + i, -2 + j, .0), mat(NC[(i * 2 + j * 3) % 5], .3, .8 if (i + j) % 2 else .15), bev=.02) for i in range(8) for j in range(6)]; box((30, .1, 12), (0, 6, 6), mat('#4a1f86', .9), bev=0)
DB = empty((0, 2.2, 4.1)); ball(.5, (0, 0, 0), mat('#e8ecf8', .12, metal=.9), DB); cyl(.02, 2, (0, 0, 1.3), '#999', DB, bev=0) if False else None
CB1 = [beam((x, 3.4, 5.6), (x * .3 + .2, .6, 0), .9, c, 1.6) for x, c in ((-2.6, '#ff5a9a'), (0, '#ffd92e'), (2.6, '#3fd0ff'))]; area((-2.6, -3.5, 4), (0, 0, 1.4), 270, 1.6, '#ffb0dc'); area((3, -2.5, 3), (0, 0, 1.4), 220, 1.6, '#8fd8ff'); area((0, 3.5, 4), (0, 0, 1.5), 200, 2, '#ffd98a')
GC = lady('#ffd92e', legs='#ff7aa8'); FC = finn(); CC = [villager(i + 110, False) for i in range(5)]; NN = [note(NC[i % 5]) for i in range(16)]; DRK = []
for i in (0, 1): e = empty(); cyl(.07, .2, (0, 0, 0), mat(('#ff8a3a', '#ff5a9a')[i], .15, .4), e, r2=.09); tube([(0, 0, .05), (.06, 0, .24)], .012, '#fffaf0', e); DRK.append(e)
M6 = mascot((-2.2, 3.4, .3), .3)

use('LA')
box((60, 60, .1), (0, 10, -.05), mat('#7a68b0', .9), bev=0); box((60, 1.6, .12), (0, 1.9, .02), mat('#ffd9a8', .9), bev=.03); [box((.9, .12, .02), (-9 + i * 2, -1.2, .005), '#fff3c8', bev=0) for i in range(12)]
PM = [palm(-8 + i * 2.7, 2.2 + .5 * (i % 2), 4.9 + .5 * (i % 3), i) for i in range(9)]
for i, (x, c) in enumerate(((-7, '#ff9a7a'), (-3.4, '#ffd27a'), (.3, '#7fd0c8'), (4, '#ff8ab0'), (7.8, '#ffe0b0'))): box((3.3, 2.4, 2.7 + .5 * (i % 2)), (x, 5, 1.35 + .25 * (i % 2)), mat(c, .9), bev=.06); [box((.75, .06, .85), (x + a, 3.78, 1.35), mat('#fff0c0', .3, .9), bev=.03) for a in (-.85, .85)]
for x, y, r in ((-9, 24, 6), (2, 27, 8), (11, 25, 6)): ball((r, 3, r * .55), (x, y, 0), mat('#b06a8a', .95))
text('HILLS', (1.6, 18.6, 3.9), mat('#fffaf0', .6, .6), .95, font=FONT, ext=.05); ball(2.3, (-2.6, 38, 7.5), mat('#ffe08a', .6, 3))
sun((.95, .1, -.6), 3.0, '#ffd0a0'); area((0, -5, 3), (0, 0, 1.2), 220, 3, '#ffe6da'); FL = finn(); BK, BW = bike(); PL = phone('#26242e'); PLS = empty(); JP = box((.145, .012, .3), (0, -.0265, 0), mat('#5fe08a', .3, 1.6), PL, bev=.01); PQ = text('?', (0, -.036, .03), '#ffffff', .2, PL, font=FONT); M7 = mascot((2.6, 1.7, .33), .3, -.1)
use('CALL')
box((60, .1, 40), (0, 3.4, 0), mat('#ff7a3a', 1), bev=0); area((-3, -4, 4), (0, 0, 1.4), 270, 2, '#fff6e6'); area((3, -2, 2.6), (0, 0, 1.4), 130, 1.5, '#c8e8ff')
PB = empty((0, .55, 1.35)); box((2.25, .2, 3.75), (0, .3, .1), mat('#1b1920', .25), PB, bev=.18); box((2.02, .06, 3.45), (0, .2, .1), mat('#7fd4ff', .9, .35), PB, bev=.14); cyl(.2, .06, (-.5, -.95, -.86), mat('#ff4a4a', .3, .6), PB, (pi / 2, 0, 0)); cyl(.2, .06, (.5, -.95, -.86), mat('#3fe07a', .3, .8), PB, (pi / 2, 0, 0)); JC = bieber(); RNG = [tube([((1.5 + .3 * k) * math.cos(a) * .8, 0, (2.0 + .3 * k) * math.sin(a)) for a in [lerp(-.5, .5, i / 10) for i in range(11)]], .05, mat('#ffffff', .5, 1), PB) for k in (0, 1)]

use('GIG')
box((9, 5, .7), (0, 2.6, .35), mat('#7a4632', .5, noise=.1), bev=.03); box((30, 20, .1), (0, -6, -.05), mat('#2a1c34', .9), bev=0); CU = [cyl(.21, 6, (-3.9 + i * .4, 4.3 + .1 * (i % 2), 3.6), mat('#d8344a' if i % 2 else '#b9283e', .85), bev=0) for i in range(20)]; box((9, .3, .6), (0, 4.0, 5.6), mat('#b9283e', .85), bev=.1)
GM = [mic(1.24), mic(1.24)]; [box((.8, .7, .85), (x * 2.15, 3.1, 1.12), mat('#26242e', .6), bev=.04) for x in (-1, 1)]; [cyl(.3, .06, (x * 2.15, 2.73, 1.12), mat('#55555f', .5), rot=(pi / 2, 0, 0)) for x in (-1, 1)]
[beam((x, 3.6, 6.2), (x * .25, 1.6, .7), .9, c, 1.4) for x, c in ((-2.4, '#ffb04a'), (2.4, '#ff6aa8'))]; area((-2.4, -2.4, 5), (0, 1.4, 1.6), 330, 1.4, '#ffe8c0'); area((2.8, -1, 4), (0, 1.4, 1.6), 200, 1.4, '#ff9ac8'); area((0, 3.4, 5), (0, 1.4, 1.8), 160, 2, '#ffd08a'); GCL = area((-1.5, -9, 4.6), (0, -2.6, 1.6), 0, 3, '#ffe0c0')
FG = finn(); JG = bieber(); GR = []
for i in range(14): c = villager(i + 40, False); r = i // 5; c.home = (-1.6 + (i % 5) * .8 + (.38 if r % 2 else 0), -1.5 - r * .95, -1.1 - .06 * r); GR.append(c)
GP_ = [phone(['#ffd92e', '#ffffff', '#3fd0c0'][i % 3]) for i in range(7)]; HG = []
HG = [heart(mat(['#ff2f62', '#ff7ab0'][i % 2], .3, .4)) for i in range(14)]
M8 = mascot((1.35, 3.4, .95), .24)

use('CHART')
box((60, .1, 40), (0, 4.4, 0), mat('#2f7df0', 1), bev=0); box((60, 40, .1), (0, 0, -.05), mat('#4f94ff', .5), bev=0); area((-3, -4, 5), (0, 0, 1.8), 380, 2, '#fff6e6'); area((3.4, -2, 3.4), (0, 0, 1.8), 200, 2, '#ffd0e8')
for i, (n, x, h) in enumerate((('93', -2.0, .7), ('92', -1.15, 1.05), ('90', 1.55, 1.9), ('89', 2.4, 2.3))): box((.86, 1.1, h), (x, 1.6, h / 2), mat(('#8fb8ff', '#a9c9ff')[i % 2], .6), bev=.05); text(n, (x, 1.03, h - .33), '#ffffff', .42, font=FONT, ext=.02)
CP = empty(); box((1.5, 1.3, 1.6), (0, 0, .8), mat('#ffd92e', .45), CP, bev=.07); text('91', (0, -.68, .92), '#d8294f', 1.05, CP, font=FONT, ext=.05); FH = finn(); box((3.3, .1, .85), (0, 4.0, 5.0), mat('#d8294f', .5), bev=.06); text('UK CHART', (0, 3.9, 5.0), '#ffffff', .62, font=FONT, ext=.03)
CF = [box((.11, .012, .075), (0, 0, 0), mat(NC[i % 5], .6), bev=0) for i in range(90)]; M9 = mascot((2.4, 1.6, 2.38), .24, .1)

# ---------------------------------------------------------------- shots
BEDX, BEDZ = 1.02, .98
def wb(x, y, z): return (z - BEDZ, y - .45, BEDX - x)
def bed(t, face=None, L=None, R=None, notes=0., lit=0., keys=(), gf=False, **k):
    show('BED'); world('#ffd9b0', '#ffc9a8', .55); br = math.sin(t * 1.5); FB.root.rotation_euler = (0, -pi / 2, 0)
    P(FB, t=t, L=L or wb(-.35, -.35, .72), R=R or wb(-.05, -.25, .86), **k); FB.root.location = (BEDX, .45, BEDZ); FB.root.rotation_euler = (0, -pi / 2, 0)
    DUV.location = (1.0, .45, .72 + .02 * br); SGL.data.energy = 60 * lit; [setattr(w.location, 'z', .115 - (.022 if i in keys else 0)) for i, w in enumerate(SW)]
    if gf: P(GB, loc=(1.2, 1.15, 0), rz=-.35, t=t, head=(-.35, .12, .06), look=(-.4, -.3), lid=.2, brow=(.7, 0), mouth=dict(smile=1, wide=.13), R=(.16, -.4, 1.1), L=(-.14, -.4, 1.06)); MUG.parent = GB.body; MUG.location = (.02, -.46, 1.14); vis(MUG, True)
    else: gone(GB); vis(MUG, False)
    swirl(NB, t, (-.5, -.85, .85), .75, notes * .62, 1.7) if notes else [setattr(n, 'location', V(0, 0, -30)) for n in NB]
SLEEP = dict(lid=1.0, brow=(.3, .1), head=(0, .06, .0))
def sleeper(t, u): bed(t, mouth=dict(open=.18 + .12 * math.sin(t * 1.5), wide=.07), **SLEEP); look(cam, (-.55 + .1 * u, -2.9 + .3 * u, 1.75), (-.5, .2, 1.05), 36, t=t, dof=(-.55, .0, 1.0))
def crowdG(t, mode='love', rz=0, phones=False):
    for i, c in enumerate(GR):
        x, y, z = c.home; j = abs(math.sin(t * 5 + i * 1.3)); f = rz == 0
        P(c, loc=(x, y + (.3 if f else 0), (.05 if f else z) + .1 * j), rz=0 if f else pi, t=t + i, head=(.12 * math.sin(t * 1.4 + i), -.08, .1 * math.sin(t * 2 + i)), lid=-.05, brow=(1, .1), mouth=dict(open=.35 + .5 * abs(math.sin(t * 6 + i)), smile=1, wide=.15), L=(-.5, -.32, 1.6 + .25 * j) if i % 2 or f else None, R=(.48, -.34, 1.85 - .15 * j) if i % 3 or f else None)
    for i, p in enumerate(GP_):
        vis(p, phones)
        if phones: c = GR[(i * 2) % 14]; p.parent = c.body; p.location = (.48, -.42, 1.98 - .15 * abs(math.sin(t * 5 + ((i * 2) % 14) * 1.3))); p.rotation_euler = (0, 0, pi if False else 0); p.scale = [1.15] * 3
def gig(t): show('GIG'); world('#3a1f4a', '#5a2f4a', .55); GCL.data.energy = 0; gone(JG); [setattr(o, 'location', V(0, 0, -30)) for o in HG]; GM[0].location = (0, .95, .7); GM[1].location = (0, 0, -30)
def sing(c, t, x, y, **k):
    b = abs(math.sin(t * 4.2)); m = .5 + .5 * math.sin(t * 13); P(c, **{**dict(loc=(x, y, .7 + .04 * b), t=t, head=(.12 * math.sin(t * 2), .02, .1 * math.sin(t * 2.1)), look=(0, 0), lid=.45, brow=(.9, .5), mouth=dict(open=.3 + .55 * m, wide=.13, smile=.3), L=(-.5, -.45, 1.2 + .2 * b), R=(.12, -.42, 1.2)), **k})
def s0(t, l, d, u):
    a = W(0, 'And') - .06
    if t < a: gig(t); gone(FG); crowdG(t, phones=True); GCL.data.energy = 620; look(cam, (.5 - .4 * u, -8.4 + 1.1 * u, 2.5), (0, -2, 1.75), 36, t=t, hand=.03, dof=(0, -2.6, 1.7))
    else: sleeper(t, (t - a) / (A(1) - a))
def s1(t, l, d, u):
    show('TITLE'); world('#ff9ac0', '#ff6aa0', .7); BR.rotation_euler = (0, t * 1.6, 0); BR.scale = [back(l, 0, .45)] * 3; TM.location = (0, -.42, 0); b = abs(math.sin(t * 4.2)); m = .5 + .5 * math.sin(t * 13)
    P(FT, loc=(0, 0, .04 * b), t=t, head=(.15 * math.sin(t * 2), .0, .1 * math.sin(t * 2.1)), lid=.3, brow=(.8, .2), mouth=dict(open=.3 + .5 * m, wide=.14, smile=.5), L=(-.75, -.3, 1.45 + .15 * b), R=(.14, -.42, 1.24)); GT.location = (0, 0, -30); swirl(NT, t, (0, .6, .3), 1.35, 1.2, 2.9)
    look(cam, (.5 - .5 * u, -5.6 + .7 * u, 1.35), (0, .4, 1.75), 34, t=t, dof=(0, -.2, 1.6))
def walkers(t, look_=False):
    for i, c in enumerate(TP):
        if i > 5: gone(c); continue
        q = -1 if i % 2 else 1; x = q * (((t * .8 + i * 1.13) % 6.2) - 3.1); f = t * 6.5 + i; P(c, loc=(x, 1.6 + .55 * (i % 3) - (1.9 if i in (1, 4) else 0), .04 * abs(math.sin(f))), rz=q * pi / 2, t=t, head=(0, .12, 0), lid=.4, mouth=dict(smile=0, wide=.1), feet=[(-.13, .3 * math.sin(f), .08 * max(0, math.cos(f))), (.13, -.3 * math.sin(f), .08 * max(0, -math.cos(f)))])
def town(t): show('TOWN'); world('#1f86ff', '#8fd0ff', 1.0); gone(FK, FW, *TP); GK.location = (0, 0, -30); BAN.location = (0, 0, -30); SG.location = (1.2, 1.3, 0)
def s2(t, l, d, u):
    town(t); a = W(2, 'At') - .06
    if t < a: k = ss(l, 0, a - A(2)); P(FK, loc=(-.45, .2, .06 * abs(math.sin(t * 6))), t=t, head=(.1, -.06, .05), lid=.05, brow=(.9, .1), mouth=dict(open=.3, smile=1, wide=.14), R=(.62, -.2, 1.15 + .12 * math.sin(t * 11)), L=(-.36, -.2, .55)); SG.location = (.78, 1.0, 0); look(cam, V(.3, -8.6, 4.0).lerp(V(.1, -4.9, 1.7), k), (.1, .8, lerp(2.0, 1.45, k)), 34, t=t, dof=(0, .4, 1.3))
    else:
        q = t - a; w = math.sin(t * 12); P(FK, loc=(0, 0, .03 * abs(math.sin(t * 5))), t=t, head=(-.1, .2, .1 * math.sin(t * 2.5)), look=(-.1, -.4), lid=.15, brow=(.9, -.1), mouth=dict(open=.35, smile=1, wide=.14), L=(-.1, -.5, .68 + .07 * w), R=(.62, -.42, 1.02)); GK.parent = FK.body; GK.location = (-.12, -.42, .72); GK.rotation_euler = (0, -.38, 0); GK.scale = [.78] * 3
        look(cam, (.5 - .3 * q / 2, -3.5 + .2 * q, 1.35), (.06, 0, 1.15), 36, t=t)
def teen(t): show('TEEN'); world('#c8d8ff', '#ffe0c8', .95); RZ.location = (0, 0, -30); vis(LP, True); LPL.data.energy = 3.5 + math.sin(t * 7)
def desk(t, **k): P(FN, **{**dict(loc=(0, .05, .1), t=t), **k})
def s3(t, l, d, u):
    teen(t); a = W(3, 'and') - .06; b = abs(math.sin(t * 4.2))
    if t < a: desk(t, head=(.3, .12 + .12 * b, .05), look=(-.35, -.3), lid=.2, brow=(.7, .1), mouth=dict(smile=.9, wide=.13), L=(-.42, -.7, .94), R=(.32, -.72, .9 + .04 * b)); look(cam, (.9 - .4 * u, -4.1 + .5 * u, 2.1), (-.05, 0, 1.35), 35, t=t)
    else: q = t - a; m = .5 + .5 * math.sin(t * 13); desk(t, head=(-.2, .16, .08), look=(.2, -.2), lid=.65, brow=(.9, .6), mouth=dict(open=.25 + .5 * m, wide=.12, smile=.2), L=(-.4, -.6, 1.0), R=(.62, -.62, 1.2)); look(cam, (.55 - .1 * q, -2.75 + .15 * q, 1.5), (.25, -.3, 1.48), 38, t=t, dof=(.3, -.7, 1.5))
def s4(t, l, d, u):
    teen(t); a = W(4, 'He', 1) - .06; CMh = 0
    if t < a: k = back(l, 0, .4); desk(t, head=(.0, .02, .04), look=(.1, -.1), lid=.1, brow=(.9, 0), mouth=dict(open=.3, smile=1, wide=.13), R=(.2, -.72, 1.05 + .1 * k), L=(-.2, -.72, 1.05 + .1 * k)); RZ.location = (0, -.82, .72 + .5 * k); RZ.scale = [.82] * 3; RZ.rotation_euler = (0, .1 * math.sin(t * 3), 0); look(cam, (.1, -3.3 + .2 * l, 1.7), (0, -.2, 1.45), 37, t=t, dof=(0, -.7, 1.4))
    else:
        q = t - a; k = ss(q, .25, .8); desk(t, head=(-.25 + .5 * ss(q, .9, 1.3), 0, .2), look=(.5 * (1 - k), -.2), lid=.45, brow=(.8, -.4), mouth=dict(smile=-.35, wide=.09), L=(-.68, -.35, lerp(1.0, 1.32, ss(q, .7, 1.0))), R=(.68, -.35, lerp(1.25, 1.32, k)), Lr=(2.4, 0, 0), Rr=(2.4, 0, 0))
        RZ.location = V(.45, -.75, 1.3).lerp(V(1.05, -.55, .42), k) + V(0, 0, 1.0 * k * (1 - k)); RZ.rotation_euler = (0, 5 * k, 0); RZ.scale = [.7] * 3; look(cam, (.35, -4.0 + .15 * q, 1.75), (.25, 0, 1.15), 35, t=t)
def s5(t, l, d, u):
    show('BKK'); world('#5a3aa0', '#ff8a9a', .75); a = W(5, 'In') - .1; e = ss(t, a - .15, a + .5)
    for i, (c, p) in enumerate(zip(BC, BP)):
        r = i // 4; x = (-1.15 + (i % 4) * .77) + (.35 if r else 0); y = -.2 + r * .9; j = abs(math.sin(t * 5 + i * 1.7)); P(c, loc=(x, y, .16 * j + (.1 if r else 0)), t=t, head=(.15 * math.sin(t * 1.7 + i), -.05, .12 * math.sin(t * 2.3 + i)), lid=-.05, brow=(1, .1), mouth=dict(open=.4 + .5 * abs(math.sin(t * 6 + i)), smile=1, wide=.15), L=(-.52, -.35, 1.5 + .3 * j), R=(.45, -.4, 1.78)); p.parent = c.body; p.location = (.45, -.47, 1.92); p.rotation_euler = (0, 0, pi); p.scale = [1.1] * 3
    swirl(NK, t, (0, .8, 1.2), 1.7, 1.1, 2.6); look(cam, V(.2, -4.2, 1.7).lerp(V(0, -6.4, 2.3), e), V(0, 0, 1.6).lerp(V(0, 1, 2.35), e), 34, t=t, dof=(0, 0, 1.6))
def s6(t, l, d, u):
    a = W(6, 'But') - .06
    if t < a:
        show('KP'); world('#d8c0ff', '#b890ff', .7); b = abs(math.sin(t * 4.2)); P(KS, loc=(0, 0, .03 * b), t=t, head=(.12 * math.sin(t * 2), .08 * b, .1), look=(0, 0), lid=.2, brow=(.8, 0), mouth=dict(open=.3, smile=1, wide=.14), R=(.5, -.62, 1.36), L=(-.4, -.4, 1.25 + .1 * b)); KH.parent = KS.body; KH.location = (.5, -.68, 1.52); KH.rotation_euler = (0, .08, .1); KH.scale = [1.7] * 3
        for i, h in enumerate(HT): f = (t * .55 + i * .37) % 1; h.location = (.78 + .22 * math.sin(i * 2.3 + t), -.25 + .2 * math.cos(i * 3), 1.95 + 1.3 * f); h.scale = [.9 * math.sin(pi * f) ** .6 + .01] * 3; h.rotation_euler = (0, .3 * math.sin(t * 3 + i), 0)
        look(cam, (.35 - .3 * u, -3.4 + .3 * u, 1.7), (.05, 0, 1.58), 37, t=t)
    else:
        town(t); walkers(t); q = t - a; P(FW, loc=(0, -.1, 0), t=t, head=(.5 * math.sin(q * 2.0), -.03, .06), look=(.5 * math.sin(q * 2.0), 0), lid=.08, brow=(.9, -.5), mouth=dict(open=.0, smile=lerp(.8, -.7, ss(q, .8, 1.8)), wide=.12), R=(.66, -.25, 1.5 + .14 * math.sin(t * 11) * (1 - ss(q, 1.4, 2.0)) - .6 * ss(q, 1.5, 2.2)), L=(-.38, -.2, .75)); look(cam, (-.3 + .1 * q, -4.7 + .2 * q, 1.75), (0, .3, 1.4), 35, t=t, dof=(0, -.2, 1.6))
def s7(t, l, d, u):
    show('OFFICE'); world('#1f86ff', '#8fd0ff', .9); a = W(7, 'Just') - .15; k = ss(t, A(7), a); f = t * 5.5; y = lerp(2.2, -.4, k); w = 1 - ss(t, a - .1, a + .1)
    [setattr(d_, 'rotation_euler', (0, 0, x * 1.2 * (1 - ss(l, .7, 1.4)))) for x, d_ in zip((-1, 1), DR)]
    P(FO, loc=(0, y, .04 * abs(math.sin(f)) * w), t=t, head=(.1 * math.sin(f * .5) * w, .12 * w, .04), look=(0, -.2 * w), lid=.3, brow=(.7, .5 * w), mouth=dict(smile=lerp(-.5, .5, ss(t, a, a + .4)), wide=.11), L=(-.24, -.5, .98), R=(.24, -.5, .98), feet=[(-.14, .28 * math.sin(f) * w, .08 * max(0, math.cos(f)) * w), (.14, -.28 * math.sin(f) * w, .08 * max(0, -math.cos(f)) * w)]); CB.parent = FO.body; CB.location = (0, -.52, .98); GO.parent = FO.body; GO.location = (-.1, .36, 1.0); GO.rotation_euler = (0, -1.0, 0)
    look(cam, V(.2, -5.4, 1.5).lerp(V(.1, -3.7, 1.75), ss(t, A(7), E(7))), V(0, 1.6, 2.2).lerp(V(0, -.3, 1.5), k), 34, t=t, dof=(0, y - .3, 1.6))
def s8(t, l, d, u):
    a = W(8, 'morning') + .1; w = W(8, 'nine') - .35; k = ss(t, a, a + .25); bed(t, gf=True, lid=lerp(1, .45, k), brow=(lerp(.3, .8, k), 0), head=(0, .06, .05 * math.sin(t * 2)), look=(.0, .2), mouth=dict(open=.5 * math.sin(pi * ss(t, a + .2, a + 1.3)), wide=.1))
    if t < w: look(cam, V(.5, -5.4, 2.3).lerp(V(.1, -4.1, 1.95), ss(l, 0, w - A(8))), (.05, .4, 1.3), 35, t=t, dof=(-.3, .1, 1.1))
    else: q = t - w; CLK.rotation_euler = (0, .035 * math.sin(t * 60), .1); look(cam, (.75, -2.35 + .1 * q, 1.25), (.92, -.6, 1.0), 38, t=t)
def s9(t, l, d, u):
    a = W(9, 'The') - .06; k = ss(t, a - .1, a + .5); bed(t, lit=1 + .3 * math.sin(t * 5), notes=.0, lid=.12, brow=(1, -.1), head=(0, .16, 0), look=(-.45, -.15), mouth=dict(open=.35, wide=.09, smile=.3))
    look(cam, V(-.1, -3.3, 1.9).lerp(V(-.55, -3.9, 1.7), k), V(-.5, -1.0, .78).lerp(V(-.5, -.4, .98), k), lerp(44, 36, k), t=t, dof=(-.5, -1.1, .8) if t < a else (-.5, -.3, 1))
def pressed(t, i0, n=4):
    """Which of the four chords is down: they fall on the last words of the line."""
    b = W(10, 'presses') if i0 == 10 else W(20, 'four') - .1; per = .42; j = int((t - b) / per); return [(0, 2, 4), (3, 5, 7), (1, 3, 5), (2, 4, 6)][min(j, 3)] if t >= b else ()
def s10(t, l, d, u):
    b = W(10, 'presses'); k = ss(t, A(10), b); ks = pressed(t, 10); h = .06 if ks else .16; bed(t, keys=ks, notes=ss(t, b, b + .6), lit=.6, lid=.6, brow=(.6, .1), head=(0, .2, .04), look=(-.3, -.4), mouth=dict(smile=.4 * ss(t, b, b + .5), wide=.1), R=wb(lerp(-.05, -.38, k), lerp(-.25, -1.15, k), lerp(.86, .84 + h, k)))
    look(cam, V(-.2, -3.4, 2.1).lerp(V(-.45, -3.0, 2.05), k), V(-.35, -.3, 1.05).lerp(V(-.48, -.75, .92), k), 38, t=t, dof=(-.5, -.9, .9))
def s11(t, l, d, u):
    j = int((t - A(11)) / .55) % 4; ks = [(0, 2, 4), (3, 5, 7), (1, 3, 5), (2, 4, 6)][j]; v = ((t - A(11)) / .55) % 1; bed(t, keys=ks, notes=1.25, lit=1.2, lid=lerp(.5, .02, ss(l, .1, .5)), brow=(1.1, 0), head=(0, .1, .06 * math.sin(t * 5)), look=(0, 0), mouth=dict(open=.45, smile=1, wide=.13), R=wb(-.38 + .1 * (j % 2), -1.15, .9 + .1 * max(0, v - .6)))
    look(cam, (-.45 + .15 * math.sin(l), -3.7 + .4 * u, 2.0), (-.48, -.45, 1.12), 36, t=t, dof=(-.5, -.4, 1))
def club(t):
    show('CLUB'); world('#4a2090', '#8a3a9a', .6); DB.rotation_euler = (0, 0, t); b = abs(math.sin(t * 5.6))
    for i, c in enumerate(CC): P(c, loc=((-2.0, -1.2, 1.3, 2.1, .1)[i], (2.2, 3.0, 2.9, 2.0, 3.6)[i], .14 * abs(math.sin(t * 5.6 + i))), t=t, head=(.2 * math.sin(t * 3 + i), 0, .15 * math.sin(t * 5.6 + i)), lid=.7, mouth=dict(open=.3, smile=1, wide=.13), L=(-.5, -.3, 1.3 + .5 * abs(math.sin(t * 2.8 + i))), R=(.5, -.3, 1.8 - .5 * abs(math.sin(t * 2.8 + i))))
    return b
def dance(t, b, x=0, y=0): P(GC, loc=(x + .1 * math.sin(t * 2.8), y, .08 * b), rz=.35 * math.sin(t * 2.8), t=t, side=.1 * math.sin(t * 5.6), head=(.2 * math.sin(t * 2.8), -.08, .16 * math.sin(t * 5.6)), lid=1.0, brow=(.9, .3), mouth=dict(open=.3, smile=1, wide=.14), L=(-.45, -.3, 1.85 + .15 * math.sin(t * 5.6)), R=(.45, -.3, 1.85 - .15 * math.sin(t * 5.6)))
def s12(t, l, d, u):
    b = club(t); a = W(12, 'and') - .06; [setattr(x, 'location', V(0, 0, -30)) for x in ()]
    for e, x in zip(DRK, (-.34, .34)): e.parent = FC.body; e.location = (x, -.56, 1.2)
    if t < a: P(FC, loc=(-.72, .1, .04 * b), rz=.3, t=t, head=(.35, 0, .08), look=(.4, 0), lid=.2, brow=(.8, 0), mouth=dict(smile=1, open=.3, wide=.14), L=(-.34, -.5, 1.1), R=(.34, -.5, 1.1)); dance(t, b, .62, .15); [setattr(n, 'location', V(0, 0, -30)) for n in NN]; look(cam, (.3 - .4 * u, -5.0 + .4 * l, 1.8), (0, .3, 1.45), 35, t=t)
    else:
        q = t - a; m = W(12, 'music') - .2; dance(t, b, .3, .7); swirl(NN, t, (.3, .7, .1), .95, 1.3 * back(q, 0, .5), 2.4, 2.6); P(FC, loc=(-.72, -.95, 0), rz=.15, t=t, head=(.55 - .55 * ss(t, m, m + .3), 0, .1), look=(.5 * (1 - ss(t, m, m + .3)), .1), lid=.3, brow=(.9, -.7), mouth=dict(smile=-.8, wide=.1), L=(-.34, -.5, 1.1), R=(.34, -.5, 1.1)); look(cam, (.25, -5.2 + .3 * q, 1.8), (-.05, 0, 1.5), 36, t=t, dof=(-.6, -1.1, 1.6))
def ride(t, x0, phone_=0.):
    show('LA'); world('#ff5a7a', '#ffb04a', .95); x = x0; f = t * 6; BK.location = (x, .12, 0); [setattr(w_, 'rotation_euler', (0, t * 7, 0)) for w_ in BW]; bz = .28
    P(FL, loc=(x - .2, .12, bz), rz=pi / 2, t=t, lean=.12, head=(-.95, .02, .05), look=(-.1, 0), lid=.15, brow=(.8, 0), mouth=dict(open=.25, smile=1, wide=.14), feet=[(-.12, -.22 + .14 * math.cos(f), .0 + .14 * math.sin(f)), (.12, -.22 - .14 * math.cos(f), .0 - .14 * math.sin(f))], L=(-.28, -.62, .84), R=(.28, -.62, .84))
def s13(t, l, d, u):
    a = W(13, 'phone') - .25; b = W(13, 'He') - .1
    if t < a: x = -2.6 + 1.05 * l; ride(t, x); PL.location = (0, 0, -30); look(cam, (x + .75, -5.0 + .3 * l, 1.5), (x + .1, .2, 1.5), 34, t=t, hand=.02)
    else:
        q = t - a; show('LA'); world('#ff5a7a', '#ffb04a', .95); BK.location = (-.75, .9, 0); sh = .03 * math.sin(t * 55) * (1 if (t * 1.6) % 1 < .6 else 0); z = ss(t, b, E(13))
        P(FL, loc=(.05, .1, 0), t=t, head=(.1, .12, .06), look=(.15, -.35), lid=.1 if t > b else .2, brow=(.9, -.3), brow2=(.4, -.5) if t > b else None, mouth=dict(open=.0, smile=-.3, wide=.09), R=(.36, -.72, 1.26), L=(-.36, -.15, .72)); PL.parent = FL.body; PL.location = (.36 + sh, -.8, 1.44); PL.rotation_euler = (.0, sh * 3, .0); PL.scale = [1.8] * 3; look(cam, V(.45, -3.5, 1.7).lerp(V(.4, -2.7, 1.62), z), (.16, -.2, 1.55), 38, t=t, dof=(.3, -.6, 1.5))
def s14(t, l, d, u):
    a = W(14, 'And') - .05
    if t < a: s13b(t)
    else:
        show('CALL'); world('#ffd0a0', '#ffb070', .7); q = t - a; k = back(q, 0, .4); PB.scale = [k] * 3; J = W(14, 'Justin') - .1; h = ss(t, J, J + .25); w = math.sin(t * 9); m = .5 + .5 * math.sin(t * 12)
        P(JC, loc=(0, .1, -.75 - 2.2 * (1 - h)), t=t, head=(.08 * math.sin(t * 3), -.03, .1), lid=.2, brow=(.8, 0), mouth=dict(open=.4 * m, smile=1, wide=.15), R=(.62, -.35, 1.62 + .1 * w), L=(-.38, -.2, .8)); JC.root.scale = [1.4] * 3; [setattr(r_, 'location', V(0, 0, .06 * math.sin(t * 20 + i))) for i, r_ in enumerate(RNG)]; look(cam, (.2 - .2 * u, -4.5 + .3 * u, 1.75), (0, .4, 1.72), 36, t=t)
def s13b(t):
    show('LA'); world('#ff5a7a', '#ffb04a', .95); BK.location = (-.75, .9, 0); P(FL, loc=(.05, .1, 0), t=t, head=(-.1, .0, .1), look=(.3, -.05), lid=.05, brow=(1, -.2), mouth=dict(open=.35, wide=.09, smile=0), R=(.52, -.5, 1.5), L=(-.36, -.15, .72)); PL.parent = FL.body; PL.location = (.52, -.56, 1.66); PL.rotation_euler = (0, 0, .9); PL.scale = [1.7] * 3; look(cam, (.15, -2.6, 1.75), (.08, 0, 1.6), 38, t=t)
def s15(t, l, d, u):
    gig(t); crowdG(t, rz=pi); a = W(15, 'About') - .06; sing(FG, t, 0, 1.55)
    if t < a: look(cam, (-.5 + .3 * u, -1.6 + .3 * l, 2.0), (0, 1.5, 2.15), 35, t=t, dof=(0, 1.3, 2.2))
    else: q = t - a; look(cam, V(.3, -4.6, 3.2).lerp(V(0, -6.4, 3.4), ss(q, 0, 2)), (0, .8, 1.75), 35, t=t, dof=(0, 1, 2))
def s16(t, l, d, u):
    gig(t); crowdG(t, rz=pi); a = W(16, 'and') - .1; m = ss(t, A(16), a); sing(FG, t, -.6, 1.4, head=(.5 * ss(t, a, a + .4), 0, .05), look=(.5 * ss(t, a, a + .4), 0), lid=lerp(.4, -.15, ss(t, a, a + .3)), brow=(1, 0)); GM[0].location = (-.6, .8, .7)
    for i, c in enumerate(CU): x = -3.9 + i * .4; o = ss(t, a, a + .5) * math.exp(-((x - .95) / .8) ** 2) * (.75 if x > .95 else -.75); c.location.x = x + o + .06 * math.sin(t * 14 + i) * m * math.exp(-((x - .95) / .6) ** 2)
    if t > a: q = ss(t, a + .1, a + 1.0); f = t * 7; P(JG, loc=(lerp(1.0, .75, q), lerp(4.5, 1.7, q), .7 + .05 * abs(math.sin(f))), t=t, head=(0, -.05, .08), mouth=dict(open=.3, smile=1, wide=.15), R=(.62, -.3, 1.6 + .1 * math.sin(t * 9)), L=(-.4, -.2, .8), feet=[(-.14, .25 * math.sin(f) * (1 - q), 0), (.14, -.25 * math.sin(f) * (1 - q), 0)]); look(cam, V(.3, -2.5, 2.1).lerp(V(.15, -2.3, 2.15), u), (.12, 1.6, 2.0), 35, t=t, dof=(.6, lerp(3, 1.4, q), 2.1))
    else: look(cam, (.6, -.6 + .4 * l, 2.2), (.95, 4, 2.2), 37, t=t)
def s17(t, l, d, u):
    gig(t); a = W(17, 'and') - .06; [setattr(c.location, 'x', -3.9 + i * .4) for i, c in enumerate(CU)]
    if t < a:
        crowdG(t, rz=pi); GM[0].location = (-.52, .85, .7); GM[1].location = (.52, .85, .7); sing(FG, t, -.5, 1.45, head=(.25, 0, .1 + .06 * math.sin(t * 4)), L=(-.65, -.3, 1.5 + .2 * abs(math.sin(t * 4.2))), R=(.05, -.42, 1.2)); sing(JG, t + .1, .5, 1.45, head=(-.25, 0, -.1 + .06 * math.sin(t * 4)), R=(.65, -.3, 1.5 + .2 * abs(math.sin(t * 4.2))), L=(-.05, -.42, 1.2)); look(cam, (-.2 + .3 * u, -2.7 + .4 * l, 2.0), (0, 1.4, 2.05), 35, t=t, dof=(0, 1.1, 2.1))
    else:
        crowdG(t, phones=True); GCL.data.energy = 620; gone(FG, JG)
        for i, h in enumerate(HG): f = (t * .5 + i * .381) % 1; h.location = (-1.6 + 3.2 * ((i * .618) % 1), -3.4 + 1.2 * ((i * .37) % 1), 1.5 + 2.6 * f); h.scale = [1.5 * math.sin(pi * f) ** .6 + .01] * 3
        look(cam, (.3, -7.8 - .2 * (t - a), 2.6), (0, -2, 1.95), 36, t=t, hand=.03, dof=(0, -2.6, 1.7))
def confetti(t, x=0, y=0, z=5.2, w=2.6):
    for i, c in enumerate(CF): R = random.Random(i); f = (t * (.28 + .1 * R.random()) + R.random()) % 1; c.location = (x + R.uniform(-w, w) + .2 * math.sin(t * 2 + i), y + R.uniform(-2.2, 1.4), z * (1 - f)); c.rotation_euler = (t * 5 + i, t * 3 + i, i)
def s18(t, l, d, u):
    show('CHART'); world('#8fc0ff', '#cfe2ff', .75); a = W(18, 'Finn') - .1; k = back(t, a, a + .5); CP.location = (.2, 1.4, 1.5 * k - 1.55 if t > a else -1.7); j = abs(math.sin(t * 5)) * ss(t, a + .4, a + .7); z = CP.location.z + 1.6
    P(FH, loc=(.2, 1.4, z + .25 * j), t=t, head=(.1 * math.sin(t * 3), -.08, .1 * math.sin(t * 5)), lid=.05, brow=(1.1, 0), mouth=dict(open=.75, smile=1, wide=.16), L=(-.58, -.3, 1.65 + .12 * math.sin(t * 10)), R=(.58, -.3, 1.65 - .12 * math.sin(t * 10))); confetti(t if t > a else 0, .2, .4) if t > a else [setattr(c, 'location', V(0, 0, -30)) for c in CF]
    look(cam, V(.5, -6.4, 2.6).lerp(V(.2, -5.2, 2.5), ss(l, 0, d)), (.2, 1.6, 2.65), 35, t=t, dof=(.2, 1.0, 2.6))
def s19(t, l, d, u):
    town(t); SG.location = (0, 0, -30); j0 = abs(math.sin(t * 5)); P(FW, loc=(0, -.4, .12 * j0), t=t, head=(.25 * math.sin(t * 2), -.04, .08 * math.sin(t * 4)), lid=.12, brow=(1, 0), mouth=dict(open=.45, smile=1, wide=.15), R=(.6, -.3, 1.7), L=(-.6, -.3, 1.7))
    for i, c in enumerate(TP): x = (-1.35, -.75, .75, 1.35, -1.7, -.6, 0.1, .75, 1.75)[i]; y = (.35, .75, .75, .35, 1.4, 1.75, 1.6, 1.8, 1.4)[i]; j = abs(math.sin(t * 5 + i * 1.7)); P(c, loc=(x, y, .15 * j), t=t, rz=-.25 * x, head=(-.2 * x, -.05, .1 * math.sin(t * 3 + i)), look=(-.3 * x, 0), lid=-.05, brow=(1, 0), mouth=dict(open=.4 + .4 * abs(math.sin(t * 6 + i)), smile=1, wide=.15), L=(-.5, -.3, 1.7 + .15 * j), R=(.5, -.3, 1.8 - .15 * j))
    BAN.location = (0, 1.25, 2.95 + .08 * j0); BAN.rotation_euler = (0, .04 * math.sin(t * 4), 0); look(cam, (.3 - .3 * u, -5.4 + .5 * u, 1.9), (0, .3, 1.75), 35, t=t, dof=(0, -.5, 1.6))
def s20(t, l, d, u):
    n = W(20, 'nine') - .3; b = W(20, 'before') - .06
    if t < n: ks = pressed(t, 20); bed(t, keys=ks, notes=1, lit=1, lid=.5, head=(0, .2, 0), look=(-.3, -.4), mouth=dict(smile=.6, wide=.1), R=wb(-.38, -1.15, .9 if ks else 1.0)); look(cam, (-.45, -2.5 + .1 * l, 1.75), (-.48, -.95, .8), 40, t=t, dof=(-.5, -1.1, .75))
    elif t < b: bed(t, gf=True, **SLEEP, mouth=dict(open=.0, smile=.5, wide=.1)); q = t - n; CLK.rotation_euler = (0, .035 * math.sin(t * 60), .1); look(cam, (.75, -2.35 + .1 * q, 1.25), (.92, -.6, 1.0), 38, t=t)
    else: sleeper(t, lerp(-.6, 0, (t - b) / (END - b)))

END = E(20)
CUT = [(A(i) if i else 0, globals()[f's{i}']) for i in range(21)]
SUB = [W(0, 'And'), W(2, 'At'), W(3, 'and'), W(4, 'He', 1), W(5, 'In'), W(6, 'But'), W(7, 'Just'), W(8, 'nine') - .35, W(9, 'The'), W(10, 'presses'), W(12, 'and'), W(13, 'phone') - .25, W(14, 'And'), W(15, 'About'), W(16, 'and'), W(17, 'and'), W(18, 'Finn'), W(20, 'nine') - .3, W(20, 'before')]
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
