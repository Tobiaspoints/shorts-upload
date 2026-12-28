"""Shared set pieces and people (from the first Short)."""
from kit import *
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

