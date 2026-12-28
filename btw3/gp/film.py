"""Short 1: Can't get a GP appointment? usage: film.py <timeline.json> <outdir> <mode: a:b | list f1,f2 | all> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit import *
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'title.ttf')
TJ = json.load(open(sys.argv[1])); TL = TJ['lines']; ENV = TJ.get('env', []); FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 20); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 100
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
def talk(t):  # mouth opening from the voice loudness
    return cl(ENV[min(len(ENV) - 1, int(t * FPS))]) if ENV else .4 + .4 * math.sin(t * 20)
WOOD, DARK, PLAS, STRAW = '#7a4e2c', '#4b2f1c', '#e7d3ac', '#d6b061'

def shell(prof, a0, a1, m, par, loc, sc=(1, .84, 1), grow=.02, n=24):
    v = []; f = []
    for r, z in prof:
        for k in range(n + 1): a = lerp(a0, a1, k / n); v.append(((r + grow) * math.cos(a), (r + grow) * math.sin(a), z))
    for i in range(len(prof) - 1):
        for k in range(n): q = i * (n + 1) + k; f.append((q, q + 1, q + n + 2, q + n + 1))
    o = add(mesh(v, f, m), loc, sc=sc, par=par); d = o.modifiers.new('s', 'SOLIDIFY'); d.thickness = .025; d.offset = 1
    o.modifiers.new('u', 'SUBSURF').render_levels = 1; return o
def bodyprof(f, lo=.06, hi=.62):
    P = [(.24 * f, .02), (.32 * f, .16), (.32 * f, .34), (.25 * f, .58), (.15, .7)]; R = []
    for i in range(12):
        z = lerp(lo, hi, i / 11)
        for (r0, z0), (r1, z1) in zip(P, P[1:]):
            if z0 <= z <= z1: R.append((lerp(r0, r1, ss(z, z0, z1)), z)); break
    return R

HAIR = '#5a3319'
def hero(med=False):
    if not med:
        c = Char(skin='#eeb08a', top='#6f9bd1', legs='#6f9bd1', shoe='#d8574a', sleeve='#c9473f')
        shell(bodyprof(1), -pi * .36, pi * 1.36, mat('#c9473f', .9, noise=.08), c.body, (0, 0, c.h0 - .1), grow=.03)
        shell([(.33, -.28), (.34, -.1), (.34, .1)], -pi * .36, pi * 1.36, mat('#c9473f', .9, noise=.08), c.body, (0, 0, c.h0 - .1), grow=.03)
        cap_hair(c.head, HAIR); tufts(c.head, HAIR, [(-.24, -.27, .42, 1), (-.06, -.33, .48, 1.15), (.16, -.3, .46, 1.05), (.3, -.18, .42, .8), (.02, -.12, .58, 1.1), (-.2, .05, .52, 1)])
    else:
        c = Char(skin='#eeb08a', top='#8a6a43', legs='#5a5240', shoe='#4a3322')
        lathe([(.3, .16), (.33, .0), (.38, -.2), (.4, -.27)], (0, 0, c.h0 - .1), mat('#8a6a43', .85, noise=.1), c.body, sc=(1, .84, 1))
        lathe([(.33, .15), (.345, .19), (.33, .23)], (0, 0, c.h0 - .1), '#3b2416', c.body, sc=(1, .84, 1)); box((.09, .04, .09), (0, -.29, c.h0 + .09), mat('#c9a14a', .35, metal=.8), c.body)
        g = '#4f7a46'; lathe([(.42, -.6), (.36, -.5), (.24, -.42), (.2, -.36)], (0, 0, c.nz + .5), mat(g, .9, noise=.08), c.body, sc=(1, .9, 1))
        o = cap_hair(c.head, g); o.scale = (.525, .5, .575); lathe([(.12, 0), (.07, .13), (.02, .22)], (0, .28, .42), mat(g, .9), c.head, rot=(-1.1, 0, 0))
        tufts(c.head, HAIR, [(-.16, -.38, .34, .62), (0, -.4, .36, .7), (.15, -.38, .35, .6)])
    c.hair = HAIR; return c
def dave():
    c = Char(skin='#e49d7b', top='#a8452f', legs='#4b4236', shoe='#3a2618', fat=1.5, tall=1.12, nose=1.45, jaw=1.14, eye='#3f6f8f')
    shell([(.44, -.32), (.46, -.18), (.475, -.02), (.485, .1)] + bodyprof(1.5, .2), pi * 1.1, pi * 1.9, mat('#efe0bb', .9, noise=.08), c.body, (0, 0, c.h0 - .1), grow=.035)
    lathe([(.46, .02), (.5, .06), (.46, .1)], (0, 0, c.h0 - .1), '#6b4428', c.body, sc=(1.02, .87, 1))
    for x, z, r in ((-.2, .2, .06), (.24, .3, .045), (-.13, .27, .03)):
        y = -.84 * math.sqrt(max(.01, .5 ** 2 - x * x)); ball((r, .012, r * .8), (x, y - .03, c.h0 + z - .02), mat('#9c2a22', .5), c.body, (0, 0, x * 1.6))
    G = '#c8622a'; tufts(c.head, G, [(-.47, .02, .2, .95), (-.5, .14, .06, .9), (.47, .02, .2, .95), (.5, .14, .06, .9), (0, .42, .1, 1.7), (-.3, .36, .08, 1.4), (.3, .36, .08, 1.4)])
    for x in (-1, 1):
        for k, (a, z, r) in enumerate(((.07, -.175, .078), (.16, -.185, .07), (.245, -.175, .055), (.31, -.14, .038))): ball((r * 1.15, r * .8, r), (x * a, c.surf(x * a, z) - .02, z), mat(G, .7), c.head)
    for b in c.brows: b.data.materials[0] = mat(G, .7); b.data.bevel_depth = .045
    return c
def doctor():
    c = Char(skin='#f1c9a8', top='#9b2335', robe=True, nose=1.25, tall=1.14, jaw=.88, eye='#46603a')
    lathe([(.4, -.6), (.33, -.5), (.24, -.42)], (0, 0, c.nz + .5), mat('#f1ead9', .95, noise=.08), c.body, sc=(1, .9, 1))
    o = cap_hair(c.head, '#f1ead9'); o.scale = (.52, .49, .56)
    lathe([(0, .3), (.34, .28), (.42, .14), (.4, .0), (.37, 0)], (0, .02, .4), mat('#6d1624', .85, noise=.1), c.head)
    lathe([(.02, 0), (.09, .1), (.13, .22), (.05, .3)], (0, -.36, -.72), mat('#b9b2a4', .8), c.head, sc=(1, .7, 1))
    for b in c.brows: b.data.materials[0] = mat('#b9b2a4', .8); b.data.bevel_depth = .036
    return c
def villager(i, med):
    R = random.Random(i * 7 + 3); sk = R.choice(['#eeb08a', '#c98a5e', '#8d5a3a', '#f3c6a5', '#dd9e78'])
    top = R.choice(['#7c6a9c', '#a4673f', '#5e7f6b', '#8f8a5a', '#9c5a52'] if med else ['#89b6a5', '#d9a441', '#b77fb0', '#7da7d9', '#e08d79'])
    c = Char(skin=sk, top=top, legs=top if not med else '#574a3a', shoe='#4a3322' if med else '#efe7da', fat=R.uniform(.9, 1.35), tall=R.uniform(.88, 1.15), nose=R.uniform(.8, 1.5), jaw=R.uniform(.9, 1.1), robe=med and i % 3 == 1)
    h = R.choice(['#3a2415', '#8a5a2b', '#c9c2b5', '#1f1713', '#b5642e'])
    if med and i % 2: o = cap_hair(c.head, R.choice(['#efe6d2', '#a8894f', '#6b4a3a'])); o.scale = (.525, .5, .57)
    else: cap_hair(c.head, h); tufts(c.head, h, [(R.uniform(-.25, .25), R.uniform(-.3, .1), .5, R.uniform(.8, 1.4)) for _ in range(5)])
    return c

def phone(m='#1c1c22'):
    e = empty(); box((.17, .035, .34), (0, 0, 0), mat(m, .25), e, bev=.03); box((.145, .01, .3), (0, -.019, 0), mat('#9fd4ff', .3, 1.2), e, bev=.01); return e
def knife(L=.5):
    e = empty(); cyl(.035, .2, (0, 0, 0), '#5a3318', e)
    pts = [(-.045, 0), (.05, 0), (.06, L * .7), (.02, L), (-.045, L * .98)]; v = [(x, y, z + .1) for y in (-.008, .008) for x, z in pts]; n = 5
    add(mesh(v, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat('#dfe5ea', .18, metal=.9), False), par=e); return e
def flask(k=1.):
    e = empty(); g = lathe([(0, 0), (.13, .02), (.18, .14), (.13, .27), (.05, .36), (.05, .46), (.075, .5)], (0, 0, 0), mat('#dff3ee', glass=.13), e)
    lathe([(0, .01), (.12, .03), (.168, .13), (.15, .2), (0, .2)], (0, 0, 0), mat('#d88200', .15, .25), e); e.scale = (k, k, k); return e
def bowl(par=None, loc=(0, 0, 0)):
    e = empty(loc, par); lathe([(0, .0), (.16, .0), (.26, .12), (.29, .2), (.26, .2), (.24, .14)], (0, 0, 0), mat('#b98d5a', .5, noise=.1), e)
    d = cyl(.245, .01, (0, 0, .165), mat('#a51c1c', .12), e, bev=0); return e
def chicken():
    e = empty(); w = mat('#f6efe0', .8); ball((.17, .24, .17), (0, 0, .25), w, e); ball((.1, .1, .12), (0, -.2, .44), w, e); ball((.08, .1, .14), (0, .22, .38), w, e, (-.5, 0, 0))
    for z, y in ((.56, -.23), (.58, -.17), (.55, -.12)): ball(.035, (0, y, z), '#d23c30', e)
    ball((.03, .06, .03), (0, -.32, .43), '#eaa12c', e); ball((.02, .025, .045), (0, -.29, .36), '#d23c30', e)
    for x in (-1, 1): ball(.024, (x * .075, -.26, .47), '#17110e', e); tube([(x * .07, 0, .12), (x * .07, 0, 0), (x * .07, -.07, 0)], .013, '#eaa12c', e)
    wg = [ball((.04, .15, .1), (x * .17, .02, .28), w, e) for x in (-1, 1)]; return e, wg

def timber(p, q, r=.09, m=DARK, par=None):
    p, q = Vector(p), Vector(q); d = q - p; o = box((r * 2, r * 1.6, d.length), (p + q) / 2, mat(m, .85, noise=.12), par, bev=.025); o.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler(); return o
def room(w, d, h, wall, floor, beams=True):
    box((w, .1, h), (0, d, h / 2), mat(wall, .9, noise=.07), bev=0)
    for x in (-1, 1): box((.1, d + 6, h), (x * w / 2, d / 2 - 3, h / 2), mat(wall, .9, noise=.07), bev=0)
    box((w, d + 8, .02), (0, d / 2 - 3.5, -.09), '#22140c', bev=0); n = int(w / .42)
    for i in range(n): box((.405, d + 8, .08), (-w / 2 + (i + .5) * w / n, d / 2 - 3.5, -.04), mat(shade(floor, .88 + .2 * ((i * 37) % 7) / 7), .75, noise=.1), bev=.012)
    box((w, d + 6, .1), (0, d / 2 - 3, h), mat(shade(wall, .55), .9), bev=0)
    for y in (d - .9, d - 2.1): timber((-w / 2, y, h - .12), (w / 2, y, h - .12), .11)
    if beams:
        for x in (-w / 2 + .12, -w / 6, w / 6, w / 2 - .12): timber((x, d - .08, 0), (x, d - .08, h), .1)
        timber((-w / 2, d - .1, h * .52), (w / 2, d - .1, h * .52), .08); timber((-w / 2, d - .1, h - .1), (w / 2, d - .1, h - .1), .12)
def window(x, y, z, w=.9, h=1.1, glow='#bfe0f5', e=1.4, rot=0):
    q = empty((x, y, z)); q.rotation_euler = (0, 0, rot); box((w, .04, h), (0, 0, 0), mat(glow, .6, e), q, bev=0)
    for a in (-1, 1): box((.09, .14, h + .16), (a * w / 2, -.03, 0), mat(WOOD, .8), q); box((w + .16, .14, .09), (0, -.03, a * h / 2), mat(WOOD, .8), q)
    box((.05, .08, h), (0, -.03, 0), mat(WOOD, .8), q); box((w, .08, .05), (0, -.03, 0), mat(WOOD, .8), q); return q
def house(x, y, w=2.4, h=2.3, rz=0, wall=PLAS, roof='#a9793b', door=True):
    q = empty((x, y, 0)); q.rotation_euler = (0, 0, rz); box((w, 2, h), (0, 1, h / 2), mat(wall, .95, noise=.08), q, bev=.05)
    for a in (-w / 2 + .06, 0, w / 2 - .06): timber((a, -.03, 0), (a, -.03, h), .085, par=q)
    for z in (.06, h * .55, h - .05): timber((-w / 2, -.04, z), (w / 2, -.04, z), .075, par=q)
    timber((-w / 2 + .1, -.02, h * .57), (-.08, -.02, h - .1), .055, par=q); timber((w / 2 - .1, -.02, h * .57), (.08, -.02, h - .1), .055, par=q)
    o = w / 2 + .3; R = h + w * .62; v = [(-o, -.4, h - .15), (0, -.4, R), (o, -.4, h - .15), (-o, 2.3, h - .15), (0, 2.3, R), (o, 2.3, h - .15)]
    r = add(mesh(v, [(0, 1, 4, 3), (1, 2, 5, 4)], mat(roof, .95, noise=.2), False), par=q); d = r.modifiers.new('s', 'SOLIDIFY'); d.thickness = .24
    b = r.modifiers.new('b', 'BEVEL'); b.width = .06; b.segments = 2
    add(mesh([(-w / 2, 0, h), (0, 0, h + w * .5), (w / 2, 0, h)], [(0, 1, 2)], mat(wall, .95)), par=q)
    if door: box((.62, .08, 1.35), (-w / 4, -.05, .68), mat('#5d3a20', .8, noise=.15), q); ball(.04, (-w / 4 + .2, -.11, .7), mat('#caa24c', .3, metal=.8), q)
    return q
def cloud(x, y, z, k):
    for a, b, r in ((0, 0, 1), (-.9, -.15, .7), (.9, -.12, .75), (.4, .3, .7), (-.4, .25, .75)): ball((r * k, r * k * .6, r * k * .7), (x + a * k, y, z + b * k), mat('#ffffff', 1))

# ---------------------------------------------------------------- sets
use('NOW')
box((60, 60, .1), (0, 20, -.05), mat('#38b3ac', .8), bev=0); box((60, .1, 30), (0, 26, 15), mat('#4cc4bb', .9), bev=0)
sun((.75, -.3, .4), 2.5); area((-3, -4, 4), (0, 0, 1.3), 90, 3, '#fff0dc')
NH = hero(); NP = phone(); NQ = []
for i in range(15):
    c = villager(i, False); x = -.72 - i * .62 + (.12 if i % 2 else 0); y = 1.15 + i * 1.12; c.home = (x, y, 0); NQ.append(c)
gd = empty((-10.4, 19.6, 0)); gd.rotation_euler = (0, 0, .35); box((2.4, .3, 3.9), (0, 0, 1.95), '#ffffff', gd); box((1.8, .1, 3.2), (0, -.2, 1.6), '#2f7fc1', gd); text('GP', (0, -.32, 4.7), mat('#ffffff', .5, .6), 1.7, gd, font=FONT, ext=.08)
badge = empty((0, 0, 0)); cyl(.42, .1, (0, 0, 0), mat('#e23b2e', .4), badge, (pi / 2, 0, 0), .04); text('47', (0, -.08, -.02), '#ffffff', .5, badge, font=FONT, ext=.02)
hole = cyl(.9, .02, (0, -.05, .012), mat('#12201f', .9), bev=0)

use('STREET')
box((60, 60, .1), (0, 10, -.05), mat('#8a6b47', .95, noise=.18), bev=0)
for i in range(14): R = random.Random(i); ball((R.uniform(.25, .6), R.uniform(.15, .4), .025), (R.uniform(-2.6, 2.6), R.uniform(-1, 7), .0), mat('#5d4429', .25))
for i in range(3): house(-3.3, 1.5 + i * 3.1, rz=pi / 2 - .12, wall=[PLAS, '#d9b98c', '#efe2c4'][i], roof=['#a9793b', '#8c6a3a', '#b58443'][i]); house(3.3, .8 + i * 3.1, rz=-pi / 2 + .12, wall=['#efe2c4', PLAS, '#cfa878'][i], roof=['#8c6a3a', '#b58443', '#a9793b'][i])
ball((16, 8, 5), (4, 30, -1), mat('#7fa05a', .95)); ball((14, 8, 4), (-9, 28, -1), mat('#93b066', .95))
for x, h in ((1.6, 3.4), (3.6, 4.4), (5.6, 3.4)): cyl(.7, h, (x, 24, 3.4 + h / 2), mat('#b9b4a8', .9), r2=.62); cyl(.95, 1.5, (x, 24, 3.4 + h + .7), mat('#a5483a', .9), r2=.02, bev=0)
box((4.4, .8, 2.2), (3.6, 24.2, 4.4), mat('#c6c1b4', .9))
cloud(-3, 27, 12, 1.5); cloud(4.5, 30, 14.5, 1.8); cloud(-7, 30, 16, 1.4)
for x, y in ((-1.75, 1.2), (-1.55, 1.85), (1.8, 3.6)): lathe([(0, 0), (.24, .0), (.31, .3), (.31, .42), (.24, .72), (0, .72)], (x, y, 0), mat(WOOD, .8, noise=.12)); [lathe([(r, 0), (r + .012, .03), (r, .06)], (x, y, z), mat('#4a4a4c', .4, metal=.7)) for r, z in ((.3, .18), (.3, .5))]
sun((.7, -.35, .3), 3.6, '#ffe9c4'); area((-2, -4, 3), (0, 0, 1.2), 90, 3, '#cfe3ff')
SH = hero(True); CK, CW = chicken(); SQ = []
for i in range(9):
    c = villager(i + 20, True); c.home = (-.78 - (i % 2) * .16 + i * .12, 1.0 + i * 1.0, 0); SQ.append(c)
sg = empty(); box((.5, .05, .36), (0, 0, .0), mat('#b98a52', .85, noise=.12), sg); text('XLVII', (0, -.035, -.01), '#2b1a10', .17, sg, font=FONT); cyl(.022, .5, (0, .03, -.35), WOOD, sg)
spl = [ball(.07 * random.Random(i).uniform(.5, 1.3), (0, 0, -9), mat('#5d4429', .4)) for i in range(16)]

use('DOC')
room(4.4, 2.2, 3.4, '#a3b48f', '#93613a'); window(.95, 2.1, 1.75, 1.0, 1.3, '#fff0c8', 2.2); area((.95, 1.8, 1.8), (.1, -.6, 1.4), 90, 1.0, '#ffe6b0')
area((-2, -3.2, 2.8), (0, 0, 1.3), 170, 1.6, '#ffe6c8'); area((2, -1.5, 3), (0, 0, 1.2), 45, 1, '#a9c4ff')
for z in (1.35, 2.05):
    box((1.5, .3, .06), (-1.25, 2.0, z), WOOD)
    for i in range(6): R = random.Random(i + z); (lathe([(0, 0), (.08, .0), (.1, .1), (.05, .2), (.06, .24)], (-1.85 + i * .24, 1.95, z + .03), mat(R.choice(['#7fa06a', '#c98a3a', '#6d8fa8', '#a8524a']), .3)) if i % 3 else box((.08, .2, .28), (-1.85 + i * .24, 1.95, z + .17), R.choice(['#7a2e2e', '#2f4d6a', '#5d6a34'])))
DR = doctor(); FL = flask(.9); DH = hero(True)

use('SHOP')
room(4.8, 2.3, 3.3, '#ecd2a0', '#a06b3f'); wn = window(1.35, 2.2, 1.8, 1.05, 1.25, '#ffe9bd', 2.4)
kd = area((-2.2, -3.4, 3.0), (0, 0, 1.2), 230, 1.6, '#ffe9cc'); kf = area((2.4, -2, 2.6), (0, .2, 1.1), 60, 1.2, '#bcd0ff'); area((1.35, 1.9, 1.9), (0, 0, 1), 60, 1, '#ffe3b0')
box((1.7, .5, .09), (-1.35, 1.75, .95), mat(WOOD, .7, noise=.1))
for x in (-2.05, -.65): box((.1, .4, .92), (x, 1.75, .46), DARK)
bowl(None, (-1.65, 1.65, 1.0)); lathe([(0, 0), (.1, 0), (.12, .14), (.06, .28), (.07, .32)], (-1.1, 1.7, 1.0), mat('#4f7f86', .25))
for i, x in enumerate((-1.95, -1.6, -1.25, -.9)):  # tools on the wall
    k = knife(.45 + .1 * (i % 2)); k.location = (x, 2.12, 2.55); k.rotation_euler = (0, pi, 0)
def chair():
    e = empty(); m = mat('#8a5a30', .7, noise=.1); box((.8, .7, .1), (0, 0, .58), m, e); box((.8, .1, 1.0), (0, .34, 1.1), m, e)
    for x in (-1, 1): box((.09, .62, .08), (x * .42, 0, .92), m, e); box((.08, .08, .36), (x * .42, -.26, .76), m, e); [box((.1, .1, .56), (x * .33, y, .28), m, e) for y in (-.28, .28)]
    return e
CH = chair(); PH = hero(True); D = dave(); KN = knife(.62); KB = knife(1.05)
TOOTH = empty(); lathe([(0, .34), (.1, .33), (.13, .22), (.09, .12), (.05, .0), (0, -.02)], (0, 0, 0), mat('#fff6dc', .3), TOOTH); box((.04, .04, .34), (.05, 0, .5), mat('#8d949b', .3, metal=.9), TOOTH, (0, .25, 0)); box((.04, .04, .34), (-.05, 0, .5), mat('#8d949b', .3, metal=.9), TOOTH, (0, -.25, 0))
SAW = empty(); box((.1, .04, .22), (0, 0, 0), '#5a3318', SAW)
add(mesh([(-.07, 0, .1), (.09, 0, .1)] + [p for i in range(12) for p in ((.09 + (.045 if i % 2 else 0), 0, .1 + .055 * (i + 1)),)] + [(-.02, 0, .8)], [tuple(range(15))], mat('#cfd6dc', .25, metal=.9), False), par=SAW).modifiers.new('s', 'SOLIDIFY').thickness = .012
SCI = empty(); SB = []
for q in (-1, 1): e = empty(par=SCI); SB.append(e); box((.04, .015, .42), (0, 0, .22), mat('#dfe5ea', .2, metal=.9), e, bev=.006); tube([(.055 * math.cos(a) * 1 + q * .05, 0, -.08 + .07 * math.sin(a)) for a in [2 * pi * i / 14 for i in range(15)]], .014, mat('#3b3b40', .4, metal=.6), e)
SNIP = [ball((.03, .012, .05), (0, 0, -9), HAIR) for _ in range(10)]
BW = bowl(); STR = tube([(0, 0, 0)] * 8, .017, mat('#a51c1c', .15)); PIL = None

use('FRONT')
box((60, 60, .1), (0, 10, -.05), mat('#8a6b47', .95, noise=.18), bev=0)
for a, b in (((6, .3, 1.02), (0, .5, .51)), ((6, .3, 2.0), (0, .5, 3.42)), ((1.9, .3, 1.5), (-2.05, .5, 1.72)), ((1.9, .3, 1.5), (2.05, .5, 1.72))): box(a, b, mat('#f0dcb2', .95, noise=.08), bev=0)
box((5, .1, 5), (0, 2.4, 2), mat('#a87c4e', 1, noise=.12), bev=0); area((0, .9, 2.4), (0, 1.9, 1.0), 14, 1, '#ffd9a0')
for x in (-1.55, 1.55): timber((x, .3, 0), (x, .3, 4), .11)
for z in (.95, 2.5): timber((-3, .28, z), (3, .28, z), .1)
box((2.5, .5, .1), (0, .2, 1.02), WOOD)
for x in (-1.13, 1.13): box((.1, .2, 1.45), (x, .28, 1.74), WOOD)
box((2.0, .1, .56), (0, .1, 2.95), mat('#6a2f22', .8, noise=.1)); text("DAVE'S", (0, .03, 3.02), '#f4dfae', .34, font=FONT); text('HAIR  TEETH  LEGS', (0, .03, 2.78), '#f4dfae', .13, font=FONT)
sun((.8, -.4, .3), 2.7, '#ffe9c4'); area((-2, -4, 3), (0, 0, 1.6), 50, 2, '#dbe8ff')
FB = bowl(None, (0, .12, 1.07)); FB.scale = (1.35, 1.35, 1.35); FD = dave(); NOTE = empty(); box((.95, .03, 1.1), (0, 0, 0), mat('#f0e0b6', .9, noise=.06), NOTE, bev=.01)
for k, (w, z, q) in enumerate((('BY ORDER', .38, .13), ('NO BLOOD', .13, .19), ('IN YOUR', -.1, .19), ('WINDOWS', -.33, .19))): text(w, (0, -.02, z), '#7d1c17' if k else '#2b1a10', q, NOTE, font=FONT, ext=.004)
NAIL = ball(.05, (0, -.03, .49), mat('#3a3a3d', .3, metal=.8), NOTE); FLY = [ball(.02, (0, 0, 0), '#14100e') for _ in range(3)]

use('NIGHT')
MO = empty((0, 14, 6.2)); ball(3.1, (0, 0, 0), mat('#ffe9a8', .8, 1.0), MO)
for x, z, r in ((-1.9, 1.2, .4), (1.7, -1.3, .5), (.4, 2.2, .3), (-1.5, -1.6, .32), (2.1, .9, .28)): ball((r, .1, r), (x, -math.sqrt(9.61 - x * x - z * z) + .03, z), mat('#e6c873', .9, .3), MO)
for x in (-1, 1): ball((.3, .1, .38), (x * .85, -2.98, .35), '#2a1a12', MO); tube([(x * (2.1 + .95 * math.sin(a) * (1 - a / 9)), -1.6, 1.9 + .95 * math.cos(a) * (1 - a / 9)) for a in [i * .38 for i in range(17)]], .42, mat('#b58c5a', .7, noise=.15), MO, (1, .35))
MM = tube([(-.6 + i * .12, -3.05, -.75 + .1 * abs(i - 5) ** 1.3 * .3) for i in range(11)], .07, '#2a1a12', MO); ball((.3, .25, .25), (0, -3.1, -.15), mat('#f3d684', .8, .4), MO)
for i in range(60): R = random.Random(i + 5); ball(R.uniform(.03, .08), (R.uniform(-11, 11), 20, R.uniform(1, 18)), mat('#ffffff', 1, 4))
for i in range(5): house(-5.2 + i * 2.6, 6 + (i % 2), 2.3, 1.2 + .3 * (i % 3), wall='#5c6485', roof='#363d5c', door=False); window(-5.2 + i * 2.6 + .5, 5.9 + (i % 2), .75, .3, .36, '#ffc45a', 5)
box((60, 40, .1), (0, 10, -.05), mat('#39415f', 1), bev=0); area((0, 4, 6), (0, -.5, 1.6), 260, 4, '#ffe9b0'); area((-2, -4, 2.4), (0, 0, 1.5), 95, 1.5, '#ffb877'); area((3, -2, 4), (0, 0, 1.4), 60, 2, '#8fa8ff')
ND = dave(); NN = hero(True)

DAY = ('#3f9be0', '#d5ecf5', .9); ROOM = ('#c9b79c', '#b08d68', .75); NT = ('#161d3d', '#3a4470', .6)
ALL_PROPS = (KN, KB, TOOTH, SAW, SCI, BW, STR, FL, badge, hole)
def vis(o, on):
    for x in [o] + list(o.children_recursive): x.hide_render = not on
def props(*on):
    for p in ALL_PROPS: vis(p, p in on)

# ---------------------------------------------------------------- shots: f(t absolute, l local, d duration, u 0..1)
def queue(chars, t, face=2.9):
    for i, c in enumerate(chars): c.pose(loc=c.home, rz=face + .1 * math.sin(i * 2.3), t=t + i, head=(.25 * math.sin(t * .7 + i * 1.7), 0, .08 * math.sin(i)), lid=.35)
def s0(t, l, d, u):
    show('NOW'); world(*('#cfeeea', '#e9f7f2', .6)); n = W(0, 'forty'); r = ss(t, W(0, 'number') - .25, n + .45); props(NP, *([badge] if t > n - .05 else []))
    queue(NQ, t); vis(hole, False)
    pre = ss(t, W(0, 'ring') - .3, W(0, 'ring') + .1)
    NH.pose(loc=(0, 0, 0), rz=lerp(0, -.25, r), t=t, head=(.1 - .5 * r, .05 + .08 * math.sin(t * 5) * (1 - r), -.16), look=(-.3 * r, .05), lid=lerp(.42, .1, r), brow=(lerp(.2, .9, r), -.75), mouth=dict(open=.0 if r < .5 else .35, wide=.12, smile=-.9), R=(.52, -.1, 1.42 + .01 * math.sin(t * 9)), Rr=(0, 0, 0), L=(-.36, -.34, .92))
    NP.parent = NH.body; NP.location = (.535, -.08, 1.55); NP.rotation_euler = (0, -.12, pi / 2)
    k = back(t, n - .05, n + .35); badge.location = (.62, -.1, 2.72); badge.scale = (k, k, k); badge.rotation_euler = (0, .1 * math.sin(t * 6), 0)
    look(cam, V(.12 - .05 * l, -2.15 - .1 * l, 1.62).lerp(V(2.7, -5.2, 4.1), r), V(0, 0, 1.52).lerp(V(-1.2, 1.6, 1.0), r), lerp(40, 34, r), t=t, dof=(0, 0, 1.5))
def s1(t, l, d, u):
    show('NOW'); world('#cfeeea', '#e9f7f2', .6); f = W(1, 'bad') + .22; props(NP, hole) if t > f - .1 else props(NP); queue(NQ, t)
    k = max(0, t - f); z = -9 * k * k
    hole.scale = [back(t, f - .1, f + .12)] * 3
    NH.pose(loc=(0, 0, z if k > .18 else 0), rz=0, t=t, head=(0, -.05 if k <= 0 else .25, .1), look=(0, .0 if k <= 0 else -.5), lid=.3 if k <= 0 else -.05, brow=(.5 + (.6 if k > 0 else 0), -.2 if k <= 0 else -.8), mouth=dict(open=0 if k <= 0 else .9, wide=.1, smile=-.3), R=(.52, -.1, 1.42) if k < .15 else (.75, -.1, 2.0), L=(-.4, -.3, .9) if k < .15 else (-.75, -.1, 2.0), squash=1.0)
    NP.parent = NH.body; NP.location = (.535, -.08, 1.55) if k < .15 else (.8, -.15, 2.1); NP.rotation_euler = (0, -.12 + k * 4, pi / 2)
    look(cam, (.0, -3.3 + .25 * l, 1.75), (0, 0, 1.25), 36, t=t)
def s1b(t, l, d, u):
    show('STREET'); world(*DAY); props(); [c.pose(loc=(0, -40, 0)) for c in SQ]; sg.location = (0, -40, 0)
    h = .34; k = l - h; z = 5.4 * (1 - l / h) if k < 0 else 0; q = 1.25 if k < 0 else 1 - .5 * math.exp(-k * 7) * math.cos(k * 20)
    SH.pose(loc=(0, 0, z), rz=0, t=t, squash=q, head=(0 if k < .9 else .5 * math.sin((k - .9) * 3), .1 if k < .8 else 0, .1), look=(.4 * math.sin(k * 4) if k > 0 else 0, 0), lid=-.05 if k < 1.2 else .1, brow=(1, -.6), mouth=dict(open=.95 if k < .15 else (0 if k < .5 else .25), wide=.1, smile=-.7), L=(-.75, -.1, 1.9) if k < 0 else (-.6, -.25, .75), R=(.75, -.1, 1.9) if k < 0 else (.6, -.25, .75))
    for i, b in enumerate(spl):
        a = i * 2.4; v = 1.2 + (i % 5) * .35; b.location = (0, 0, -9) if k < 0 else (math.cos(a) * v * k * 1.3, math.sin(a) * v * k - .1, max(-.2, .1 + v * 2.2 * k - 4.9 * k * k))
    p = max(0, k); CK.location = (.95 + p * .5, -.1 + p * .25, .55 * abs(math.sin(p * 9)) * math.exp(-p * 1.1)); CK.rotation_euler = (0, 0, 2.2 + .4 * math.sin(p * 9))
    for w, sgn in zip(CW, (-1, 1)): w.rotation_euler = (0, sgn * (-.6 - .8 * abs(math.sin(p * 26))) * math.exp(-p * .8), 0)
    SHAKE[0] = .05 * math.exp(-k * 9) if k > 0 else 0
    look(cam, (.5 - .25 * u, -4.4 + .5 * u, 1.25), (0, 0, 1.35 + .1 * u), 36, t=t); SHAKE[0] = 0
def docset(t): show('DOC'); world(*ROOM); props(FL)
def s2(t, l, d, u):
    docset(t); w = W(2, 'He', 1); r = ss(t, w - .1, w + .5)
    DR.pose(loc=(.1, .25, 0), rz=.0, t=t, head=(-.32 * (1 - r) + .22 * r, -.1 + .1 * r, 0), look=(-.4 * (1 - r) + .5 * r, -.1), lid=.42, brow=(.55, 0), mouth=dict(smile=-.5, wide=.09), R=(.5, -.42, lerp(1.05, 1.72, r)), L=(-.4, -.3, 1.0))
    FL.parent = DR.body; FL.location = (.5, -.46, lerp(1.08, 1.74, r)); FL.rotation_euler = (0, .12 * math.sin(t * 3), 0)
    wee = ss(t, W(2, 'wee') - .1, W(2, 'wee') + .12)
    DH.pose(loc=(-.95, -.75, -.25), rz=.75, t=t, head=(.1, .0, .05), look=(.5 - .3 * wee, .2 - .4 * wee), lid=.0, brow=(.8, -.6), mouth=dict(smile=-.6, wide=.08), L=(-.15, -.4, .55), R=(.12, -.4, .55))
    look(cam, V(.05, -4.0, 1.75).lerp(V(.3, -3.0, 1.72), u), V(-.18, 0, 1.45).lerp(V(.12, 0, 1.6), u), 38, t=t)
def s3(t, l, d, u):
    docset(t); a, b = W(3, 'sniffs'), W(3, 'then'); sn = ss(t, a - .35, a); dr = ss(t, b - .05, b + .55)
    DR.pose(loc=(0, 0, 0), rz=0, t=t, head=(.12 * (1 - dr), -.12 + .1 * sn - .12 * dr, .04), look=(.35 * (1 - sn), .15 * (1 - sn) - .1), lid=(.3 + .25 * sn + .2 * dr, .3 + .25 * sn + .2 * dr), brow=(.5 + .5 * dr, 0), mouth=dict(open=.5 * dr, wide=.075, smile=0), R=(lerp(.32, .2, max(sn, dr)), lerp(-.5, -.72, max(sn, dr)), lerp(1.55, 1.42, sn) + .22 * dr), L=(-.4, -.3, 1.0))
    P0, P1, P2 = V(.3, -.75, 1.42), V(.05, -.78, 1.25), V(.0, -1.0, 1.7); p = P0.lerp(P1, sn).lerp(P2, dr)
    FL.parent = DR.root; FL.location = p; FL.rotation_euler = (-1.85 * dr, lerp(.1, 0, sn) + .15 * math.sin(l * 12) * sn * (1 - dr), 0); DH.pose(loc=(0, -40, 0))
    look(cam, V(.35, -2.95, 1.75).lerp(V(-.75, -2.45, 1.62), u), (.1, 0, 1.6), 38, t=t)
def s3b(t, l, d, u):
    docset(t); props(); DR.pose(loc=(0, 40, 0)); g = l
    DH.pose(loc=(0, 0, 0), rz=.1, t=t, head=(.05 * math.sin(g * 26) * math.exp(-g * 2), .05, .12), look=(.35, .1), lid=(-.05, .35), low=.2, brow=(1.0, -.5), brow2=(.1, .6), mouth=dict(open=.32, wide=.17, smile=-1.0, teeth=1), L=(-.42, -.5, 1.28), R=(.42, -.5, 1.28), Lr=(1.2, 0, 0), Rr=(1.2, 0, 0))
    k = ss(l, 0, .16); look(cam, (0, lerp(-3.2, -2.15, k) + .12 * l, 1.55), (0, 0, 1.45), 38, roll=.06, t=t)
def s4(t, l, d, u):
    show('STREET'); world(*DAY); props(); [c.pose(loc=(0, -40, 0)) for c in SQ]; sg.location = (0, -40, 0); [setattr(b, 'location', (0, 0, -9)) for b in spl]
    k = ss(l, .1, .4); CK.location = (-.8, .5, 0); CK.rotation_euler = (.35 * abs(math.sin(t * 6)), 0, .6)
    SH.pose(loc=(0, 0, 0), rz=0, t=t, head=(.1, .05, .14 * k), look=(0, 0), lid=.32, brow=(.4 + .4 * k, -.8), mouth=dict(smile=-1, wide=.14), L=(-.72, -.35, lerp(.6, 1.02, k)), R=(.72, -.35, lerp(.6, 1.02, k)), Lr=(1.3, 0, .3), Rr=(1.3, 0, -.3), bob=.03 * k)
    look(cam, (-.3 + .3 * u, -3.4 + .4 * u, 1.4), (0, 0, 1.18), 36, t=t)
def shop(t, *p, night=False): show('SHOP'); world(*ROOM); props(*p); CH.location = (0, .35, 0); PH.pose(loc=(0, 40, 0)); [setattr(b, 'location', (0, 0, -9)) for b in SNIP]
def davep(t, **k):
    b = dict(loc=(0, 0, 0), rz=0, t=t, lid=.12, brow=(.5, .25), mouth=dict(open=.75, wide=.19, smile=1)); b.update(k); D.pose(**b)
def s4b(t, l, d, u):
    shop(t, KN, SCI); CH.location = (-9, 9, 0); k = back(l, 0, .3); w = ss(t, W(4, 'barber') - .1, W(4, 'barber') + .2)
    davep(t, loc=(0, -.1, -1.2 * (1 - k)), head=(.12 * math.sin(l * 2), -.05, .1 * math.sin(l * 3)), brow=(.6 + .4 * w, .25), R=(.62, -.6, 1.3 + .03 * math.sin(t * 7)), L=(-.62, -.6, 1.3 + .03 * math.sin(t * 7 + 1)), Lr=(pi, 0, 0), Rr=(pi, 0, 0))
    KN.parent = D.body; KN.location = (.62, -.7, 1.37); KN.rotation_euler = (0, .3 + .12 * math.sin(t * 5), 0); SCI.parent = D.body; SCI.location = (-.62, -.7, 1.42); SCI.rotation_euler = (0, -.3, 0)
    for q, e in zip((-1, 1), SB): e.rotation_euler = (0, q * .28 * abs(math.sin(t * 11)), 0)
    look(cam, (.15 - .3 * u, -4.0 + .5 * u, .95), (0, 0, 1.42), 36, roll=-.04 + .06 * u, t=t)
def seated(t, **k):
    b = dict(loc=(0, .22, .02), rz=0, t=t, sit=True, feet=[(-.17, -.42, 0), (.17, -.42, 0)], L=(-.42, -.3, .92), R=(.42, -.3, .92), lid=.0, brow=(.8, -.6), mouth=dict(smile=-.7, wide=.1)); b.update(k); PH.pose(**b)
def s5(t, l, d, u):
    a, b, c, e = W(5, 'teeth'), W(5, 'surgery'), W(5, 'Dave'), W(5, 'Same')
    if t < a - .06:
        shop(t, SCI); seated(t, head=(.06 * math.sin(t * 9), .1, 0), look=(0, .5)); x = .12 * math.sin(t * 9)
        davep(t, loc=(.25, .85, .32), lid=.3, head=(.0, .15, .1), look=(-.2, -.4), mouth=dict(smile=1, wide=.15), L=(-.62 + x, -.72, 1.42), R=(.25, -.7, 1.35)); SCI.parent = CH; SCI.location = (-.3 + x, -.42, 2.0); SCI.rotation_euler = (0, 1.9, 0)
        for q, z in zip((-1, 1), SB): z.rotation_euler = (0, q * .32 * abs(math.sin(t * 14)), 0)
        for i, o in enumerate(SNIP): f = (t * 1.3 + i * .1) % 1; o.location = (-.4 + .09 * i + .1 * f, -.4, 1.95 - 1.1 * f * f); o.rotation_euler = (f * 5, i, 0)
        look(cam, (.3 - .2 * l, -3.2 + .3 * l, 1.85), (0, .3, 1.62), 38, t=t)
    elif t < b - .06:
        q = t - a + .06; k = back(q, 0, .22); shop(t, TOOTH); seated(t, loc=(-.05, .22, .02), head=(-.2, -.1, -.2), lid=(.9, .9), mouth=dict(open=.8, wide=.13, smile=-.2, teeth=0))
        davep(t, loc=(.5, .8, .2), head=(-.3, 0, .1), look=(-.35, .1), R=(-.15, -.95, 1.5 + .35 * k), L=(-.75, -.4, .95)); TOOTH.parent = CH; TOOTH.location = (.32, -.75, 1.45 + .32 * k); TOOTH.scale = [1.25] * 3; TOOTH.rotation_euler = (0, .25 * math.sin(q * 14), 0)
        look(cam, (.55, -2.75 + .3 * q, 1.75), (.18, .2, 1.72), 38, roll=.06, t=t)
    elif t < c - .05:
        q = t - b; shop(t, SAW); seated(t, head=(.35, .0, .15), look=(.5, .3), lid=-.05, mouth=dict(open=.7, wide=.12, smile=-.8), brow=(1, -.8)); y = .13 * math.sin(q * 15)
        davep(t, loc=(.6, .75, .15), head=(-.35, .05, 0), look=(-.4, -.3), R=(.2, -.8 + y, 1.75), L=(-.75, -.5, 1.0)); SAW.parent = CH; SAW.location = (.75, -.45, 1.78); SAW.rotation_euler = (0, .2 + .3 * math.sin(q * 6), 0); SAW.scale = [1.2] * 3
        look(cam, (-.45, -2.9 + .4 * q, 1.7), (.18, .2, 1.68), 38, roll=-.06, t=t)
    elif t < e - .04:
        q = t - c; shop(t); CH.location = (-9, 9, 0); davep(t, head=(0, -.05 + .1 * math.sin(q * 8), 0), brow=(.9, .1), mouth=dict(smile=1.1, wide=.2), L=(-.75, -.35, 1.0), R=(.75, -.35, 1.0), Lr=(0, 0, .6), Rr=(0, 0, -.6))
        look(cam, (0, -2.7 + .3 * q, 1.75), (0, 0, 1.7), 38, t=t)
    else:
        k2 = W(5, 'Same', 1); D.pose(loc=(0, 40, 0))
        if t < k2 - .05:
            q = t - e; shop(t); D.pose(loc=(0, 40, 0)); CH.rotation_euler = (0, 0, .5 - .25 * q); look(cam, (.6, -3.2 + .5 * q, 1.7), (0, .3, .85), 38, t=t)
        else:
            q = t - k2; shop(t, KN); CH.rotation_euler = (0, 0, 0); CH.location = (-9, 9, 0); w = .14 * math.sin(q * 13)
            davep(t, loc=(0, 0, 0), head=(.1, .3, 0), look=(.2, -.6), lid=.25, mouth=dict(smile=.9, wide=.16), R=(.36 + w, -.72, 1.05), L=(-.05 + w * .3, -.66, .9), Rr=(1.2, 0, 0)); KN.parent = D.body; KN.location = (.3 + w, -.8, 1.08); KN.rotation_euler = (0, -1.15, 0)
            look(cam, (.3, -2.7 + .3 * q, 1.75), (.02, 0, 1.4), 38, t=t)
def front(t):
    show('FRONT'); world(*DAY); props(); FB.location = (0, .12, 1.07); NOTE.location = (0, -40, 0); FD.pose(loc=(0, 40, 0))
    for i, f in enumerate(FLY): a = t * (7 + i) + i * 2; f.location = (.42 * math.cos(a), .05 + .25 * math.sin(a), 1.5 + .16 * math.sin(a * 1.7))
def s6(t, l, d, u):
    front(t); k = ss(t, W(6, 'bowl') - .5, W(6, 'bowl') + .3)
    look(cam, V(.9, -5.2, 1.6).lerp(V(.35, -2.0, 2.0), k) + V(-.15 * l, 0, 0), V(0, .2, 2.05).lerp(V(0, .15, 1.32), k), 36, t=t)
def s7(t, l, d, u):
    front(t); b = W(7, 'ban') - .1; n = back(l, 0, .22); NOTE.location = (.42, -.05, 2.05 + .5 * (1 - n)); NOTE.rotation_euler = (0, .05 + .12 * math.sin(l * 9) * math.exp(-l * 3), 0); NOTE.scale = [.9] * 3
    g = ss(t, b + .15, b + .75); FB.location = (lerp(-.25, -1.9, g), .12, 1.07); k = ss(l, .15, .45)
    FD.pose(loc=(-.42 - .9 * g, 1.15, .3 - .8 * (1 - k)), t=t, head=(.25, .05, -.05), look=(.6 * (1 - g) + 0, .1), lid=.15, low=.15, brow=(.9, -.5), mouth=dict(open=.0, smile=-.2, wide=.2), L=(-.1, -1.0, .92), R=(.42, -1.0, .92))
    look(cam, (.05, -3.3 + .25 * u, 1.75), (0, .2, 1.72), 38, t=t)
def s8(t, l, d, u):
    shop(t); seated(t, head=(.25, .02, .2), look=(.45, .25), lid=.3, brow=(.6, -.9), mouth=dict(smile=-.8, wide=.1), R=(.46, -.28, 1.72), Rr=(0, 0, 0)); davep(t, loc=(1.15, -.35, 0), rz=-1.0, head=(-.15, .1, 0), mouth=dict(smile=.6, wide=.16), lid=.3)
    look(cam, (-.25 + .2 * u, -2.6 + .2 * u, 1.65), (.1, 0, 1.5), 36, t=t)
def s9(t, l, d, u):
    shop(t, KB); CH.location = (-9, 9, 0); k = back(t, W(9, 'get') - .1, W(9, 'get') + .3); m = talk(t)
    davep(t, loc=(-.13, 0, 0), head=(.1 * math.sin(l * 4), -.06, .08), brow=(.7 + .3 * k, .3), lid=.05, mouth=dict(open=max(.1, m), wide=.18, smile=.9), R=(.5, -.72, lerp(.5, 1.12, k)), Rr=(pi, 0, 0), L=(-.6, -.5, 1.0))
    KB.parent = D.body; KB.location = (.5, -.8, lerp(-.1, 1.18, k)); KB.rotation_euler = (0, -.1 + .05 * math.sin(t * 20) * (1 - ss(l, 1.4, 2)), 0)
    look(cam, (-.25, -3.5 + .5 * u, 1.35), (.07, 0, 1.68), 36, roll=.05, t=t)
def night(t): show('NIGHT'); world(*NT); props(); MO.rotation_euler = (0, .06 * math.sin(t * 1.3), 0)
def s10(t, l, d, u):
    night(t); c = ss(t, W(10, 'Wrong') - .2, W(10, 'Wrong') + .3); NN.pose(loc=(-.62, .15, 0), rz=2.6 + .6 * c, t=t, head=(.1, -.15, 0), look=(0, .2), lid=.1); ND.pose(loc=(.62, .1, 0), rz=pi + .15 - 1.6 * 0, t=t, head=(.1, -.3, 0), R=(.35, -.6, 1.35 + .9 * ss(l, .5, .9)), L=(-.6, -.2, .8))
    look(cam, (.0, -4.6 + .9 * u, 1.35), (0, 3, lerp(2.0, 2.7, u)), 34, t=t, dof=(0, 1, 1.4))
def s11(t, l, d, u):
    night(t); a, b = W(11, 'Aries'), W(11, "Can't"); c = W(11, 'Come')
    if l < W(11, 'Moon') - A(11) - .1 or t > b - .05:
        k = ss(t, c - .1, c + .2); NN.pose(loc=(0, 40, 0)); m = talk(t); ND.pose(loc=(0, 0, 0), rz=0, t=t, head=(.2 * math.sin(l * 2.2), .02, .16 * (1 - k)), look=(.1, .25 * (1 - k)), lid=.25, brow=(.7, -.45), mouth=dict(open=m, wide=.14, smile=-.2 + .8 * k), R=(.45, -.75, 1.18 + .08 * math.sin(l * 8)), Rr=(1.2, 0, 0), L=(-.7, -.4, .95))
        look(cam, (-.1 + .15 * u, -2.75, 1.6), (0, 0, 1.72), 38, t=t)
    else:
        ND.pose(loc=(0, 40, 0)); NN.pose(loc=(0, 40, 0)); q = t - W(11, 'Moon'); look(cam, (0, -2 + 1.2 * q, 3.2), (0, 14, 6.4), 46 + 4 * q, t=t, dof=(0, 11, 6))
def s12(t, l, d, u):
    show('STREET'); world(*DAY); props(); [setattr(b, 'location', (0, 0, -9)) for b in spl]; queue(SQ, t, 3.0); r = ss(t, W(12, 'still') - .5, W(12, 'still') + .5); CK.location = (.75, .35, 0); CK.rotation_euler = (.35 * abs(math.sin(t * 5)), 0, -.5)
    SH.pose(loc=(0, 0, 0), rz=-.1, t=t, head=(-.05, .03, -.12), look=(0, 0), lid=.45, brow=(.1, -.5), mouth=dict(smile=-.9, wide=.13), R=(.42, -.5, .95), L=(-.38, -.1, .75)); sg.parent = SH.body; sg.location = (.42, -.56, 1.42); sg.rotation_euler = (0, .08 * math.sin(t * 2), 0)
    look(cam, V(.1, -2.5, 1.5).lerp(V(1.5, -4.6, 3.3), r), V(.08, 0, 1.42).lerp(V(-.3, 1.4, 1.0), r), 36, t=t, dof=(0, 0, 1.4))
def s13(t, l, d, u):
    f = W(13, 'faint'); b = W(13, 'drains'); shop(t, BW, STR); p = ss(t, b, f); g = ss(t, f + .02, f + .45)
    seated(t, loc=(-.1, .22, .02), head=(-.1 + .25 * math.sin(l * 2.5) * p, .1 * p - .35 * g, .5 * g), look=(.3 * (1 - p), .2 + 1.4 * p), lid=lerp(.0, .55, p) + .6 * g, brow=(.8, -.7), mouth=dict(open=.0 if g < .3 else .4, smile=-.7 + 1.0 * p, wide=.12), L=(-.62, -.52, .98), Lr=(0, 0, 0), side=.22 * g)
    davep(t, loc=(.72, .55, 0), head=(-.28, .1, 0), look=(-.45, -.35), lid=.2, mouth=dict(smile=.9, wide=.17), L=(-.5, -.35, 1.12), R=(.6, -.5, 1.0))
    BW.parent = CH; BW.location = (-.75, -.55, .35); BW.scale = [.95] * 3; STR.parent = CH
    e = ss(t, b - .1, b + .2) * (1 - ss(t, f + .3, f + .5)); STR.hide_render = e < .02; set_tube(STR, [(-.72 - .05 * math.sin(i * .6), -.68, lerp(.97, lerp(.97, .52, e), i / 7)) for i in range(8)])
    look(cam, V(.35, -3.7, 1.75).lerp(V(-.05, -3.1, 1.6), u), (-.02, .1, 1.35), 36, t=t)
def s14(t, l, d, u):
    shop(t); m = talk(t); CH.location = (-.62, .75, 0); seated(t, loc=(-.62, .62, .02), side=-.12, head=(.1, .25, -.55), lid=1.0, brow=(.5, -.8), mouth=dict(open=.35, wide=.1, smile=.3), L=(-.62, -.1, .45), R=(.5, -.1, .5))
    k = back(t, W(14, 'Stopped') - .1, W(14, 'Stopped') + .2); davep(t, loc=(.22, -.25, 0), head=(-.05, -.04, .1), brow=(.8 + .3 * k, .0), lid=(.1, .1 + .9 * ss(t, W(14, 'comp') + .2, W(14, 'comp') + .35)), mouth=dict(open=max(.12, m), wide=.18, smile=1.1), R=(.2, -.95, lerp(.6, 1.08, k)), L=(-.6, -.35, .95))
    THUMB.parent = D.body; THUMB.scale = [1.25] * 3; THUMB.location = (.2, -.95, lerp(.6, 1.08, k)); vis(D.hands[1], False); look(cam, (.0, -3.7 + .3 * u, 1.6), (.02, 0, 1.45), 36, t=t)
def s15(t, l, d, u):
    n, f = W(15, 'Number'), W(15, 'first')
    if t < n - .08:
        shop(t, KN); CH.location = (-9, 9, 0); davep(t, head=(0, -.03, .12 * math.sin(l * 4)), brow=(1, .1), lid=.05, mouth=dict(smile=1.1, wide=.2), R=(.55, -.65, 1.15), Rr=(pi, 0, 0), L=(-.6, -.6, 1.1), Lr=(1.2, 0, 0)); KN.parent = D.body; KN.location = (.55, -.75, 1.21); KN.rotation_euler = (0, .2 + .15 * math.sin(l * 6), 0); look(cam, (0, -3.3 + .2 * l, 1.6), (0, 0, 1.6), 38, t=t)
    elif t < f - .12:
        show('NOW'); world('#cfeeea', '#e9f7f2', .6); props(NP, badge); vis(hole, False); queue(NQ, t); q = t - n; NH.pose(loc=(0, 0, 0), rz=-.1, t=t, head=(-.1, .04, -.14), look=(0, 0), lid=.42, brow=(.2, -.6), mouth=dict(smile=-.8, wide=.13), R=(.52, -.1, 1.42), L=(-.36, -.34, .92))
        NP.parent = NH.body; NP.location = (.535, -.08, 1.55); NP.rotation_euler = (0, -.12, pi / 2); badge.location = (.55, -.1, 2.5); badge.scale = [1] * 3; badge.rotation_euler = (0, .1 * math.sin(t * 6), 0)
        look(cam, (.8 - .2 * q, -3.6 + .2 * q, 2.0), (0, .3, 1.55), 36, t=t, dof=(0, 0, 1.5))
    else:
        shop(t, KB); q = t - f; dv = W(15, 'Dave'); z = ss(t, dv - .1, dv + .15); k = ss(t, f, f + .3); davep(t, loc=(.06, .05 - .35 * z, 0), head=(-.1, .02, .1 * math.sin(q * 5)), brow=(1, .3), lid=.0, mouth=dict(open=.9, wide=.2, smile=1), L=(-.62, -.75, 1.0), Lr=(1.2, 0, 0), R=(.42, -.7, 1.12), Rr=(pi, 0, 0)); CH.location = (-.85, .75, 0); CH.rotation_euler = (0, 0, .3); KB.parent = D.body; KB.location = (.42, -.78, 1.18); KB.rotation_euler = (0, .0 + .1 * math.sin(q * 9), 0)
        look(cam, (.1, -4.0 + .7 * ss(q, 0, 1.6), 1.45), (.03, 0, 1.5), 34, roll=.05, t=t)
use('SHOP'); THUMB = empty(); ball((.035, .035, .1), (0, -.02, .1), mat('#e49d7b', .55), THUMB); ball((.105, .08, .09), (0, 0, 0), mat('#e49d7b', .55), THUMB); THUMB.location = (0, 0, -9)

CUT = [(0, s0), (A(1), s1), (W(1, 'Try') - .08, s1b), (A(2), s2), (A(3), s3), (W(3, 'oh') - .06, s3b), (A(4), s4), (W(4, 'So') - .05, s4b), (A(5), s5), (A(6), s6), (A(7), s7), (A(8), s8), (A(9), s9), (A(10), s10), (A(11), s11), (A(12), s12), (A(13), s13), (A(14), s14), (A(15), s15)]
END = E(15)
def frame(f):
    t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CH.rotation_euler = (0, 0, 0); CH.location = (0, .35, 0); PH.root.rotation_euler = (0, 0, 0); THUMB.parent = None; THUMB.location = (0, 0, -9); sg.parent = None
    vis(D.hands[1], True)
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] != 'c' else [int(lerp(a, b, k) * FPS) for (a, _), (b, _) in zip(CUT, CUT[1:] + [(END, 0)]) for k in ((.2, .85) if m == 'cc' else (.5,))]
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
