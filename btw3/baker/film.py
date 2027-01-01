"""First Day Gone Wrong: the Titanic baker, seen through your eyes. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(HERE, 'base.py'); exec(open(__file__).read())
import numpy as np
_e = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'env.npy'); ENV = np.load(_e) if os.path.exists(_e) else None   # loudness of the voice for every frame
NZ = lambda t, sd, f=1.: mn.noise(Vector((t * f + sd * 3.7, sd * 7.31, sd * 1.93 + .5))) * 1.4
CREAM, PANEL, WHITE_ = '#efe4c8', '#f3ead6', '#f6f2e8'
night = lambda e=.62, top='#0d3d6b', bot='#3f86a0': world(top, bot, e)

# ------------------------------------------------------------ people
def vest(c):
    v = mat('#ecdfc0', .95, noise=.08); z = c.h0 + .12
    for x in (-.125, .125): [box((.21, .11, .2), (x, -.27 * c.fat, z + .22 * i), v, c.body, bev=.045) for i in (0, 1)]; box((.21, .11, .42), (x, .27 * c.fat, z + .1), v, c.body, bev=.045); box((.13, .5, .06), (x * 1.3, 0, c.nz - .13), v, c.body, bev=.025)
    torus(.3 * c.fat, .018, (0, 0, z + .11), '#b59a63', c.body, (1.06, 1.12, 1))
def cap(c, col):  # flat cap
    ball((.54, .54, .17), (0, .0, .34), mat(col, .95, noise=.15), c.head, (.12, 0, 0)); ball((.34, .22, .035), (0, -.43, .27), mat(shade(col, .8), .95), c.head, (.3, 0, 0))
def bowler(c, col): torus(.52, .06, (0, .02, .27), mat(col, .7), c.head, (1.05, 1, 1)); dome(1, mat(col, .7), c.head, (0, .02, .27)).scale = (.5, .48, .42); torus(.505, .03, (0, .02, .33), '#6a2a2a', c.head)
def bun_hair(c, col): hairc(c, col); cap_hair(c.head, col); back_hair(c, col); ball(.2, (0, .3, .42), mat(col, .8), c.head)
def man(coll, skin, top, hair, hat=None, hc='#444444', tch=0, vst=True, bd=False, **k):
    use(coll); c = Char(skin=skin, top=top, **{'legs': '#1d2433', **k}); hairc(c, hair); back_hair(c, hair)
    if hat: hat(c, hc)
    else: cap_hair(c.head, hair)
    if tch: tache(c, hair, tch)
    if bd: beard(c, hair)
    if vst: vest(c)
    return c
OF = man('OFF', '#e8a884', '#1b2438', '#5b3a22', lambda c, h: peaked(c), tch=1.2, vst=False, legs='#1b2438', fat=1.08, nose=1.25, eye='#3b6fa0'); buttons(OF, n=4); lathe([(.19, 0), (.21, .08), (.2, .13)], (0, -.02, OF.nz - .05), '#ffffff', OF.body, sub=2)
BK = man('BAKER', '#f2b896', WHITE_, '#7a4a28', tch=1.0, vst=False, legs='#5a6478', fat=1.18, nose=1.2, eye='#4b7a4a')
cyl(.47, .26, (0, .03, .42), mat('#ffffff', .9), BK.head, r2=.49); [ball((.27, .27, .22), (.3 * math.cos(a), .03 + .3 * math.sin(a), .62), mat('#ffffff', .95), BK.head) for a in [i * pi / 3 for i in range(6)]]; ball((.36, .36, .24), (0, .03, .68), mat('#ffffff', .95), BK.head)
box((.44, .05, .62), (0, -.27 * 1.18, BK.h0 + .06), mat('#dfe6ea', .95), BK.body, (.06, 0, 0), bev=.02); buttons(BK, '#3a4d6a', 2)
CK = man('COOK', '#f6c3a2', '#f1ede2', '#c4632a', fat=.95, vst=True, eye='#3b6fa0'); [ball((.017, .008, .017), (sg * (.13 + .05 * j), CK.surf(.13 + .05 * j, -.1 - .03 * (j % 2)) - .004, -.1 - .03 * (j % 2)), '#c9824f', CK.head) for sg in (-1, 1) for j in range(4)]
SA = [man('SAIL', '#e0a07c', '#26406a', '#2f2620', beanie, '#26375a', tch=1.1, bd=True, fat=1.1, nose=1.35), man('SAIL', '#f0b896', '#3a4a5e', '#8a5a30', beanie, '#7a3a30', fat=1.), man('SAIL', '#c98a62', '#2d3a35', '#1a1512', cap, '#4a4a44', tch=.9, fat=.95)]
CR = [man('CROWD', '#f0b896', '#4a3a30', '#6b4a2c', bowler, '#2a2623', tch=1.3, fat=1.15), man('CROWD', '#e6a27c', '#5a4a6a', '#d8d5cf', bowler, '#3a3f4a', tch=1.4, bd=True, fat=1.2, nose=1.3), man('CROWD', '#f3b995', '#6a3a34', '#3b2a20', cap, '#7a6a50', fat=.95)]
use('CROWD'); q = Char(skin='#f5c4a4', top='#3f6a68', robe=True, fat=.95, nose=.8, eye='#5a3b22'); bun_hair(q, '#3b2418'); scarf(q, '#e8d8b0'); CR.append(q); q = Char(skin='#eab08c', top='#8a5a3a', robe=True, fat=1.0, nose=.85, eye='#4b7a4a'); bun_hair(q, '#b0722e'); scarf(q, '#f0f0e8'); CR.append(q)
use('BOAT_P'); LA = Char(skin='#f5c4a4', top='#7a3f5a', robe=True, fat=.95, nose=.8, eye='#3b6fa0'); hairc(LA, '#8a5a30'); tufts(LA.head, '#8a5a30', [(.47 * math.sin(a), .05 - .42 * math.cos(a), .32, 1.1) for a in (-1.6, -1.2, -.8, .8, 1.2, 1.6, 2.2, 2.9, -2.2)]); back_hair(LA, '#8a5a30')
cyl(.7, .05, (0, .02, .42), mat('#5a2a44', .9), LA.head, bev=.02); ball((.42, .4, .24), (0, .02, .48), mat('#5a2a44', .9), LA.head); torus(.42, .05, (0, .02, .47), '#e8c8d0', LA.head); scarf(LA, '#efe6d8')
[setattr(o, 'scale', (.8, .8, .9)) for o in LA.head.children[-3:-2]]
def shoulder(c, sg): bpy.context.view_layer.update(); return c.body.matrix_world @ Vector((sg * .22, -.02, c.nz - .14))
def noarm(c, i):
    for o in (*c.arms[i], *c.hands[i].children): o.hide_render = True

OB = man('OLD', '#f2b896', WHITE_, '#e9e6df', tch=1.15, vst=False, legs='#5a6478', fat=1.25, nose=1.3, eye='#4b7a4a'); cyl(.47, .26, (0, .03, .42), mat('#ffffff', .9), OB.head, r2=.49); [ball((.27, .27, .22), (.3 * math.cos(a), .03 + .3 * math.sin(a), .62), mat('#ffffff', .95), OB.head) for a in [i * pi / 3 for i in range(6)]]; ball((.36, .36, .24), (0, .03, .68), mat('#ffffff', .95), OB.head); buttons(OB, '#3a4d6a', 2)
DART = random.Random(4); DR = [(DART.uniform(-1, 1), DART.uniform(-1, 1), DART.random()) for _ in range(400)]
VOW = dict(a=(1, .14), e=(.72, .16), i=(.6, .165), o=(.95, .1), u=(.6, .085), y=(.5, .16))
def talk(i, t, amp=1.):
    """(opening, width) of the lips: shape from the letters, size from how loud the voice is right now"""
    for w, a, b in TL[i]['words']:
        u = t - TL[i]['at']
        if a - .04 <= u <= b + .05:
            n = norm(w) or 'a'; p = cl((u - a) / max(.06, b - a)) * (len(n) - 1); vs_ = [k for k, ch in enumerate(n) if ch in VOW]; k = min(vs_, key=lambda v: abs(v - p)) if vs_ else 0; o, wd = VOW.get(n[k], (.5, .13))
            near = 1 - .55 * cl(abs(k - p) / 1.6); ch = n[int(round(p))]; e = float(ENV[min(len(ENV) - 1, int(t * FPS))]) if ENV is not None else .55 + .45 * abs(math.sin(u * 13)); return (0. if ch in 'mbp' and len(n) > 1 else amp * o * near * (.25 + .85 * e)), wd
    return 0., .13
def loud(t): return float(np.mean(ENV[max(0, int(t * FPS) - 3):int(t * FPS) + 2])) if ENV is not None and int(t * FPS) < len(ENV) else .5 + .4 * math.sin(t * 5)
def act(c, t, i=None, sd=1, fr=0, loc=(0, 0, 0), rz=0., head=(0, 0, 0), look=(0, 0), e=1., amp=1., smile=.1, lid=.14, brow=(.3, 0), L=None, R=None, lean=0., side=0., bob=0., mouth=None, jit=.02, **k):
    """A body that is never still: weight shifts, breathing, small head turns, eye darts, nods on the loud words."""
    sp = i is not None and max(fr, TL[i]['at'] - .05) <= t <= S_(i) + .1; v = loud(t) if sp else 0.
    j = int(t * 1.35 + sd * .77); f = t * 1.35 + sd * .77 - j; a, b = DR[(j + sd * 31) % 400], DR[(j + 1 + sd * 31) % 400]; q = ss(f, .9, 1.); dx, dy = (lerp(a[m], b[m], q) * (.16, .07)[m] for m in (0, 1))
    hd = (head[0] + e * (.13 * NZ(t, sd, .7) + .05 * NZ(t, sd + 9, 2.1)) + dx * .35, head[1] + e * (.06 * NZ(t, sd + 1, .9) + .10 * v - .03), head[2] + e * (.10 * NZ(t, sd + 2, .6) + .03 * NZ(t, sd + 7, 2.4)))
    o, wd = talk(i, t, amp) if sp else (0., .13); mo = mouth or dict(open=o, smile=smile * (.6 if o > .1 else 1), wide=wd)
    H = [None if h is None else tuple(Vector(h) + Vector((NZ(t, sd + 11 + m, 1.1), NZ(t, sd + 15 + m, .9), NZ(t, sd + 19 + m, 1.3) + 1.2 * v)) * jit) for m, h in enumerate((L, R))]
    c.pose(loc=loc, rz=rz, t=t, head=hd, look=(look[0] + dx, look[1] + dy), lid=lid + .04 * NZ(t, sd + 3, 1.2), brow=(brow[0] + .5 * v * e + .15 * NZ(t, sd + 4, .8), brow[1]), mouth=mo, L=H[0], R=H[1], lean=lean + e * (.05 * NZ(t, sd + 5, .55) + .05 * v), side=side + e * .05 * NZ(t, sd + 6, .45), bob=bob - .02 * e * v, **k)

# ------------------------------------------------------------ props
def loaf(par, loc, rot=(0, 0, 0), k=1.):
    e_ = empty(loc, par); e_.rotation_euler = rot; e_.scale = (k, k, k); ball((.085, .19, .075), (0, 0, 0), mat('#c67d34', .6, noise=.18), e_); [box((.09, .022, .02), (0, y, .067), mat('#f0cf94', .8), e_, (0, 0, .5), bev=.008) for y in (-.1, -.03, .04, .11)]; return e_
use('BUN'); BUN = empty(); ball((.085, .085, .06), (0, 0, 0), mat('#c9803a', .45, noise=.15), BUN); [box((.115, .017, .014), (0, 0, .055), mat('#f5dfb0', .8), BUN, (0, 0, a), bev=.006) for a in (0, pi / 2)]
use('LOAVES'); LV = empty(); [loaf(LV, p, r, 1.15) for p, r in (((-.2, 0, 0), (0, 0, 1.3)), ((.02, -.03, .02), (0, 0, 1.75)), ((.22, .0, .0), (0, 0, 1.45)), ((-.1, .02, .13), (0, 0, 1.6)), ((.12, .02, .13), (0, 0, 1.35)), ((.0, .02, .25), (0, 0, 1.7)))]
use('TABLE'); box((2.4, .8, .08), (0, .75, .82), mat('#b8814a', .5, noise=.12), bev=.02); [loaf(None, (x, y, z), (0, 0, r), 1.25) for x, y, z, r in ((-.75, .6, .95, 1.2), (-.42, .8, .95, 1.5), (.55, .62, .95, 1.8), (.82, .85, .95, 1.4), (-.62, .7, 1.1, 1.35), (.7, .72, 1.1, 1.6))]
use('GLASS'); GL = empty(); g_ = lathe([(.0, 0), (.036, .0), (.04, .01), (.046, .12)], (0, 0, 0), mat('#dff0f5', .05, glass=.28), GL, sub=3); cyl(.039, .055, (0, 0, .036), mat('#d07a1e', .1, .5), GL, r2=.042, bev=.003)
use('CHAIR'); CHR = empty(); wd_ = mat('#b98645', .6, noise=.12)
for sg in (-1, 1): tube([(sg * .27, -.62, 0), (sg * .27, .1, .04), (sg * .27, .62, .42)], .022, wd_, CHR); tube([(sg * .27, -.4, .02), (sg * .27, -.45, -.28)], .02, wd_, CHR); tube([(sg * .27, .1, .04), (sg * .27, .28, -.28)], .02, wd_, CHR)
[box((.56, .055, .015), (0, y, z + .02), wd_, CHR, (r, 0, 0), bev=.005) for y, z, r in [(-.6 + .1 * i, .003 * i, .05) for i in range(7)] + [(.14 + .085 * i, .07 + .063 * i, .64) for i in range(6)]]
def dup(root):
    n = empty(); [setattr(COL[0].objects.link(k) or k, 'name', 'd') for k in ()]
    for c in root.children: d = c.copy(); COL[0].objects.link(d); d.parent = n
    return n
use('FLOATERS'); FC = [dup(CHR) for _ in range(14)]
use('AIRCH'); AC = [dup(CHR) for _ in range(3)]
use('LID'); LU, LD = box((3, .02, 1), (0, 0, -90), mat('#000000', 1), bev=0), box((3, .02, 1), (0, 0, -90), mat('#000000', 1), bev=0)
def eyelids(k):
    """k 1 = eyes shut"""
    for o, sg in ((LU, 1), (LD, -1)): o.matrix_basis = cam.matrix_basis @ Matrix.Translation((0, sg * (.5 + .062 * (1 - k)), -.05)) @ Matrix.Rotation(pi / 2, 4, 'X')

# ------------------------------------------------------------ the stern: open railing, name on the hull, light
use('SHIP'); RY = [-190, -196, -202, -207, -212, -216, -219.5, -222.5, -225, -226.6, -227.5, -227.9]; RP = [(-hw(y) + .12, y) for y in RY] + [(hw(y) - .12, y) for y in RY[::-1]]
def dense(P, st=1.0):
    o = []
    for (a, b), (c, d) in zip(P, P[1:]): n = max(1, int(math.hypot(c - a, d - b) / st)); o += [(lerp(a, c, i / n), lerp(b, d, i / n)) for i in range(n)]
    return o + [P[-1]]
RD = dense(RP); [tube([(x, y, -16 + h) for x, y in RD], r, mat('#f4efe2', .35), SH) for h, r in ((1.12, .05), (.78, .028), (.44, .028))]
for x, y in RD[::2]: cyl(.032, 1.12, (x, y, -15.44), mat('#f4efe2', .35), SH, bev=0)
def onhull(s_):  # arc length from the very end of the stern -> point and outward normal
    ys_ = [-227.9 + .02 * i for i in range(900)]; P = [(-hw(y), y) for y in ys_][::-1] + [(-.8 + .02 * i, -228.03) for i in range(81)] + [(hw(y), y) for y in ys_]; m = len(P) // 2; d = 0; i = m; st = 1 if s_ > 0 else -1
    while d < abs(s_): d += math.hypot(P[i + st][0] - P[i][0], P[i + st][1] - P[i][1]); i += st
    a, b = Vector(P[i - 3]), Vector(P[i + 3]); tg = (b - a).normalized(); return P[i], math.atan2(tg.y, tg.x)
box((1.7, .16, 13), (0, -227.95, -23.55), BLACK, SH, bev=0); box((1.7, .16, .95), (0, -227.95, -16.5), WHITE, SH, bev=0)
for y1, w, z0, z1 in ((-186, 13.6, -16, -12.8), (-178, 13.2, -12.8, -9.6), (-170, 12.6, -9.6, -6.4), (-160, 8.5, -6.4, -4.2)): quads([(x, y1 - .08, (z0 + z1) / 2 + .1) for x in [-w + 1.3 + 1.7 * j for j in range(int((2 * w - 1.6) / 1.7))]], 'y', .5, .62); o_ = area((0, y1 - 5, z1 + 2.5), (0, y1, z0 + 1), 900, 6, '#ffc67a'); o_.parent = SH; SHL.append((o_, 900))
for wd2, z, sz in (('TITANIC', -17.75, 1.05), ('LIVERPOOL', -18.75, .62)):
    wt = [{'I': .45, 'L': .8, 'E': .82, 'T': .92, 'R': .95, 'P': .9, 'O': 1.15}.get(c, 1.) for c in wd2]; ct = [sum(wt[:i]) + wt[i] / 2 - sum(wt) / 2 for i in range(len(wt))]
    for i, ch in enumerate(wd2): (x, y), an = onhull(ct[i] * sz * .9); text(ch, (x + .1 * math.sin(an), y - .1 * math.cos(an) - .03, z), mat('#f7dd9a', .4, 1.2), sz, SH, (pi / 2, 0, an), ext=.03)
for loc, tgt, e, sz, c in (((0, -200, -9), (0, -224, -15.5), 900, 4, '#ffcb80'), ((2.6, -233, -12.6), (0, -228, -15), 330, 1.4, '#ffd9a0'), ((-6, -234, -13), (0, -228, -16), 420, 3, '#8fc4ff')): o_ = area(loc, tgt, e, sz, c); o_.parent = SH; SHL.append((o_, e))
cyl(.09, 3.2, (0, -219, -14.4), WHITE, SH, bev=0); LMP2 = ball(.16, (0, -219, -12.7), mat('#ffe0a0', .3, 9), SH); [box((1.8, .5, .45), (x, -210, -15.7), mat('#a8713a', .6), SH, bev=.04) for x in (-3, 3)]
def ship(h, th, roll=0.):
    """put the middle of the stern deck h metres above the sea with the bow th radians down"""
    SH.rotation_euler = (-th, roll, 0); R = SH.rotation_euler.to_matrix(); SH.location = Vector((0, 0, -28 + h)) - R @ Vector((0, -227.5, -16)); SH.matrix_basis
    m = Matrix.Translation(SH.location) @ R.to_4x4(); return lambda *p: m @ Vector(p)

# ------------------------------------------------------------ your cabin
use('CABIN'); PW = mat(PANEL, .6); PD = mat('#b8814a', .5, noise=.12)
box((3.4, .08, 2.5), (0, 2.7, 1.25), PW, bev=0); box((.08, 4.6, 2.5), (-1.55, .5, 1.25), PW, bev=0); box((.08, 4.6, 2.5), (1.55, .5, 1.25), PW, bev=0); box((3.4, 4.6, .08), (0, .5, 2.42), mat('#fbf6e8', .8), bev=0); box((3.4, 4.6, .08), (0, .5, -.04), mat('#8a4a34', .8, noise=.12), bev=0)
for x in (-1.5, 1.5): [box((.03, .05, 2.4), (x, y, 1.2), mat('#dccba8', .6), bev=0) for y in (-.6, .2, 1., 1.8)]; box((.05, 4.6, .1), (x, .5, 1.05), PD, bev=.01)
HOLE = box((.86, .1, 2.0), (.35, 2.67, 1.0), mat('#ffd89a', .8, 1.5), bev=0); [box((.09, .14, 2.1), (.35 + x, 2.64, 1.05), PD, bev=.01) for x in (-.47, .47)]; box((1.03, .14, .1), (.35, 2.64, 2.08), PD, bev=.01)
DR_ = empty((-.08, 2.62, 0)); box((.86, .05, 2.0), (.43, 0, 1.0), PD, DR_, bev=.01); [box((.6, .02, .7), (.43, -.03, z), mat('#a06a38', .5), DR_, bev=.01) for z in (.5, 1.45)]; ball(.035, (.78, -.06, 1.0), mat(BRASS, .25, metal=.8), DR_)
box((.95, 2.3, .4), (-1.05, .1, .3), PD, bev=.03); box((.9, 2.2, .16), (-1.05, .1, .55), mat('#f4efe4', .9), bev=.06); BLK = ball((.44, .95, .17), (-1.02, .62, .66), mat('#3a5f8a', .95, noise=.15)); FT = [ball((.1, .1, .15), (-1.02 + x, 1.32, .76), mat('#3a5f8a', .95, noise=.15)) for x in (-.12, .12)]
box((.5, .6, .05), (1.24, 1.0, .82), PD, bev=.01); box((.44, .5, .78), (1.26, 1.0, .4), mat('#a06a38', .5), bev=.02); BOT = empty((1.2, 1.12, .85)); lathe([(0, 0), (.05, 0), (.052, .02), (.052, .16), (.018, .22), (.018, .3)], (0, 0, 0), mat('#2f5a34', .1, glass=.75), BOT, sub=3); box((.075, .012, .08), (0, -.05, .09), '#f3e6c2', BOT, bev=0)
CL_ = empty((1.2, .8, .85)); cyl(.055, .03, (0, 0, .015), mat(BRASS, .3, metal=.7), CL_); cyl(.035, .11, (0, 0, .085), mat('#ffdf9a', .3, 7), CL_)
cyl(.2, .05, (1.5, .1, 1.55), mat(BRASS, .3, metal=.8), rot=(0, pi / 2, 0)); cyl(.155, .06, (1.49, .1, 1.55), mat('#123a5c', .1), rot=(0, pi / 2, 0)); 
HATP = empty((-.62, 2.6, 1.75)); cyl(.15, .1, (0, -.12, 0), mat('#ffffff', .9), HATP); ball((.19, .19, .12), (0, -.12, .1), mat('#ffffff', .9), HATP); box((.26, .04, .6), (-.95, 2.62, 1.35), mat('#f4efe4', .95), bev=.02)
CK1 = area((.95, .75, 1.5), (-.4, 1.8, 1.0), 26, .5, '#ffcf8e'); CK2 = area((-.4, -.8, 2.1), (0, 2.2, 1.2), 20, 1.4, '#ffdcae'); COR = area((.6, 2.3, 2.15), (.2, 1.2, 1.0), 0, .8, '#ffe0a8')
def cabin(door=1., bed=True, lamp=1.):
    s.view_settings.exposure = .75; world('#3a2c20', '#3a2c20', .5); DR_.rotation_euler = (0, 0, 1.75 * door); CK1.data.energy = 26 * lamp; CK2.data.energy = 20 * lamp; COR.data.energy = 34 * door; OFFK = None
    if not bed: [setattr(o, 'location', (0, 0, -9)) for o in [BLK] + FT]

# ------------------------------------------------------------ the boat deck
use('DECK'); box((5.2, 40, .1), (-.75, 6, -.05), mat('#b98a55', .75, noise=.1), bev=0); [box((.02, 40, .012), (-3.2 + .22 * i, 6, .004), mat('#80603a', .9), bev=0) for i in range(23)]; box((.12, 40, .3), (1.86, 6, -.1), WHITE, bev=0); box((.4, 40, 6), (1.65, 6, -3.2), WHITE, bev=0)
box((.3, 40, 3), (-3.4, 6, 1.5), WHITE, bev=0); [box((.1, .85, .95), (-3.22, y, 1.65), mat('#ffc860', .4, 5), bev=.02) for y in [-4 + 2. * i for i in range(14)]]; [box((.12, 1.0, .07), (-3.2, y, 1.65 + z), mat('#c9b48a', .5), bev=0) for y in [-4 + 2. * i for i in range(14)] for z in (-.5, .5)]; box((1.7, 40, .12), (-2.6, 6, 2.95), mat('#d8ccb0', .7), bev=0)
[ball(.09, (-2.1, y, 2.82), mat('#ffe2a4', .3, 12)) for y in (1, 6, 11, 16)]; DKL = [area((-1.7, y, 2.75), (.3, y + .4, .8), 95, 1.0, '#ffcf8e') for y in (.4, 5, 11)] + [area((-.6, -2.2, 2.6), (0, 2.4, 1.2), 70, 1.4, '#ffdcb0'), area((4.6, 2, 4.4), (.6, 3, .8), 130, 2.4, '#8fc4ff')]
use('DOWNL'); area((.6, 2.2, 1.6), (3.3, 2.7, -4), 420, 1.6, '#ffcf96'); area((7, 0, -1), (3.3, 2.7, -4), 260, 2, '#8fc4ff')
use('RAILC'); [tube([(1.74, y0, h), (1.74, y1, h)], .03, WHITE) for h in (.5, 1.0) for y0, y1 in ((-9, -2.2), (7.6, 24))]
use('DAV')
for y in (-1.6, 6.6): tube([(1.55, y, 0), (1.55, y, 2.2), (1.7, y, 3.0), (2.3, y, 3.35), (3.2, y, 3.2)], .09, WHITE); ball(.13, (3.2, y, 3.1), mat('#5a5f6a', .4))
use('ROPES'); RPS = [tube([(0, 0, 0)] * 2, .025, mat('#e8d9b0', .9)) for _ in range(2)]
use('BOAT'); PLTN = empty(par=BO); text('10', (-1.02, -2.9, .52), mat('#1a2a44', .5), .42, BO, (pi / 2, 0, -1.02), ext=.012); CANV = None
BX = (3.45, 2.5)
def boat(z=.18, roll=0., pitch=0.):
    BO.location = (BX[0], BX[1], z); BO.rotation_euler = (pitch, roll, 0); [set_tube(r, [(3.2, y, 3.0), (BX[0], (y - BX[1]) * .98 + BX[1], z + .75)]) for r, y in zip(RPS, (-1.6, 6.6))]; OAR.location = (.0, 0, .55); OAR.rotation_euler = (0, 0, pi / 2); OAR.scale = (.9, .9, .9)
DECKS = ('DECK', 'RAILC', 'SEA', 'DAV')

# ------------------------------------------------------------ the window you throw chairs out of
use('PROM'); PY = 1.5; [box(sz, lc, WHITE, bev=0) for sz, lc in (((3.4, .22, 3.4), (-2.55, PY, 1.5)), ((3.4, .22, 3.4), (2.55, PY, 1.5)), ((1.7, .22, .86), (0, PY, .41)), ((1.7, .22, .9), (0, PY, 2.85)))]; [box(sz, lc, PD, bev=.02) for sz, lc in (((.12, .34, 1.7), (-.86, PY, 1.62)), ((.12, .34, 1.7), (.86, PY, 1.62)), ((1.84, .36, .1), (0, PY, .84)), ((1.84, .34, .1), (0, PY, 2.42)))]
box((7, 6, .1), (0, -1.4, -.05), mat('#b98a55', .75, noise=.1), bev=0); [box((.02, 6, .012), (-2.4 + .24 * i, -1.4, .004), mat('#80603a', .9), bev=0) for i in range(21)]; area((-.9, -.6, 2.7), (0, 1.3, 1), 60, 1., '#ffcf8e'); area((1.4, 0, 2.4), (0, 1.4, 1), 30, 1., '#ffdcae'); area((0, 5, 5), (0, 9, -8), 900, 5, '#a8d0ff')

# ------------------------------------------------------------ in the water
def wav(x, y, t): return .055 * math.sin(1.3 * x + .7 * y + 1.6 * t) + .045 * math.sin(-.9 * x + 1.5 * y + 2.1 * t + 1) + .022 * math.sin(2.7 * x + 2.2 * y - 2.6 * t) + .10 * math.sin(.35 * y + .2 * x + .9 * t)
use('WATER'); NG = 150; gx = [30 * math.copysign(abs(u) ** 2.2, u) for u in [2 * i / NG - 1 for i in range(NG + 1)]]; WM = seamat(); wn = WM.node_tree.nodes; wn['Principled BSDF'].inputs['Base Color'].default_value = lin('#0b3a52'); wn['Principled BSDF'].inputs['Roughness'].default_value = .12
[setattr(n.inputs['Scale'], 'default_value', 2.6) for n in wn if n.type == 'TEX_NOISE']; [(setattr(n.inputs['Strength'], 'default_value', .25), setattr(n.inputs['Distance'], 'default_value', .06)) for n in wn if n.type == 'BUMP']
WO = add(mesh([(x, y, 0) for y in gx for x in gx], [(j * (NG + 1) + i, j * (NG + 1) + i + 1, (j + 1) * (NG + 1) + i + 1, (j + 1) * (NG + 1) + i) for j in range(NG) for i in range(NG)], WM)); FARW = add(mesh([(-3000, -3000, -.32), (3000, -3000, -.32), (3000, 3000, -.32), (-3000, 3000, -.32)], [(0, 1, 2, 3)], WM, False)); SV = empty(); STR2 = None
def water(t): WO.data.vertices.foreach_set('co', [c for y in gx for x in gx for c in (x, y, wav(x, y, t))]); WO.data.update()
WL = [area((-2.4, -1.2, 3.2), (0, 2.4, .4), 95, 2.2, '#9fd0ff'), area((2.6, .6, 2.6), (0, 3.4, .9), 85, 1.4, '#ffcf96'), area((0, 9, 5), (0, 3, .5), 260, 4, '#6fb4e8')]
use('HULL'); HU = empty(); h_ = lathe([(0, .62), (.5, .57), (.9, .38), (1.12, .1), (1.18, -.35)], (0, 0, 0), mat('#e9e2d0', .55, noise=.06), HU, sub=5); h_.scale = (1.15, 3.4, 1); [tube([(1.36 * sg * k * math.sqrt(max(0, 1 - (y / 4.05) ** 2)), y, z) for y in [-3.9 + .39 * i for i in range(21)]], .02, mat('#b9ae94', .7), HU) for sg in (-1, 1) for k, z in ((.93, .16),)]; tube([(0, -3.9, .1), (0, -2.8, .45), (0, 0, .66), (0, 2.8, .45), (0, 3.9, .1)], .05, mat('#8a5a2e', .6), HU)
use('MYVEST'); MV = [box((.34, .22, .2), (0, 0, -90), mat('#ecdfc0', .95, noise=.08), bev=.06) for _ in range(2)]
def myvest(): [setattr(o, 'matrix_basis', cam.matrix_basis @ Matrix.Translation((x, -.62, -.5)) @ Euler((-.5, 0, x * .5)).to_matrix().to_4x4()) for o, x in zip(MV, (-.19, .19))]
use('OTHERHAND'); HK = Hand(-1); [o.data.materials.__setitem__(0, mat('#f1ede2', .9)) for o in (HK.sl, HK.cu)]
use('LANT'); LN = empty(); cyl(.11, .24, (0, 0, .12), mat('#ffd98a', .3, 14), LN); [cyl(.13, .03, (0, 0, z), mat(BRASS, .4, metal=.7), LN) for z in (0, .25)]; LNL = area((0, 0, 0), (0, 0, 1), 60, .4, '#ffcf80')

# ------------------------------------------------------------ directing
def scene(*n): show('HANDS', *n)
def face(a, b): return math.atan2(b[0] - a[0], -(b[1] - a[1]))
def pov(p, tgt, lens=22, roll=0., t=0., f=6., dof=None, sh=1.):
    """your eyes: a head on a body, so it drifts, breathes and rolls"""
    p = Vector(p) + Vector((NZ(t, 41, .8), NZ(t, 42, .6), NZ(t, 43, 1.1) + .5 * math.sin(t * 2.4))) * .022 * sh; tgt = Vector(tgt); d = (tgt - p).length; g = tgt + Vector((NZ(t, 44, .7) + .35 * NZ(t, 47, 2.), 0, NZ(t, 45, .8) + .35 * NZ(t, 48, 2.2))) * .035 * d * sh
    look(cam, p, g, lens, roll + .025 * sh * NZ(t, 46, .5), t, 0, dof or tgt); cam.data.dof.aperture_fstop = f; bpy.context.view_layer.update(); HR.off(); HL.off(); HK.off()
def grip(h, w, rot=(.1, 0, 0), curl=.85, k=1.6, el=None): h.pose(cam.matrix_basis.inverted() @ Vector(w), rot, curl, el or (h.sg * .5, -.95, .05), k=k)
def hnd(h, x, y, z, rot=(0, 0, 0), curl=.5, t=0., el=None, **k): h.pose((h.sg * x + .012 * NZ(t, 51 + h.sg, 1.1), y + .014 * NZ(t, 55 + h.sg, 1.3), z + .012 * NZ(t, 58 + h.sg, .9)), rot, curl, el or (h.sg * .5, -.85, .1), **k)
def attach(o, h, off=(0, 0, 0), rot=(0, 0, 0)): o.matrix_basis = Matrix.Translation(h.e.location) @ h.e.rotation_euler.to_matrix().to_4x4() @ Matrix.Translation(off) @ Euler(rot).to_matrix().to_4x4()

STERN = ('SHIP', 'SEA', 'NIGHT_L')
def on_rail(c, P, loc, t, sd, rz=0.):  # someone clinging on
    act(c, t, None, sd, loc=P(*loc), rz=rz, brow=(1.1, -.7), mouth=dict(open=.35 + .2 * math.sin(t * 3 + sd), smile=-.5, wide=.11), L=(-.35, -.42, 1.15), R=(.35, -.42, 1.15), lean=-.12)
def bedcam(t, sit=0., roll=0., tgt=None, sh=1.): pov((lerp(-1.02, -.8, sit), lerp(-.42, .0, sit), lerp(.98, 1.45, sit)), tgt or (.2, 2.6, lerp(1.2, 1.32, sit)), 21, roll, t, f=5, dof=(.3, 2.2, 1.5), sh=sh)
def off_door(t, i, **k): act(OF, t, i, 7, loc=k.pop('loc', (.34, 2.05, 0)), rz=face((.34, 2.05), cam.location) * .8, **k)
def deck(t, roll=.0, e=1.): night(.62); s.view_settings.exposure = .85
def inboat(t, z=.18, up=0.):
    LA.pose(loc=(BX[0] + .2, BX[1] + .6, z + .1), rz=face((BX[0], BX[1] + .6), cam.location), t=t, head=(0, -.3 * up, .1), brow=(.5, .9 - 1.5 * up), lid=.15, mouth=dict(open=.0, smile=-.8, wide=.1), L=(-.2, -.44, .98), R=(.2, -.44, 1.02) if up < .5 else (.5, -.3, 1.7 + .12 * math.sin(t * 9)))
def wet(t, e=.55): night(e, '#0a2c52', '#2f7390'); s.view_settings.exposure = 1.15; water(t)
def swimcam(t, tgt, z=.36, lens=21, roll=0., f=6, dof=None, y=0., sh=1.6): pov((0, y, z + wav(0, y, t)), tgt, lens, roll + .05 * math.sin(t * 1.1), t, f=f, dof=dof, sh=sh)
def paddle(t, sp=3.2, k=1.):
    for h in (HR, HL): p = t * sp + (0 if h.sg > 0 else pi); hnd(h, .17 + .05 * math.cos(p), -.30 + .07 * math.sin(p) * k, -.66 - .08 * math.cos(p) * k, (-.15 + .2 * math.sin(p), h.sg * .3, -h.sg * .25), .28, t, spread=.04)
def onhull_people(t, face_you=1., k=1.):
    HU.location = (0, HY[0], .02 + .05 * math.sin(t * 1.2)); HU.rotation_euler = (.02 * math.sin(t), .05 * math.sin(t * 1.1), 1.35)
    for n, (c, x, dy, z) in enumerate(((SA[1], -1.5, .25, .22), (CR[0], -.75, .35, .4), (SA[2], .85, .3, .42), (CR[2], 1.65, .2, .2), (CR[1], .1, .6, .42))): p = (x, HY[0] + dy, HU.location.z + z - .06); act(c, t, None, 70 + n, loc=p, rz=face(p, cam.location) * .7, side=.07 * math.sin(t * 1.1 + n), lid=.3, brow=(.7, -.7), smile=-.5, L=(-.1, -.4, 1.1 + .012 * math.sin(t * 31)), R=(.1, -.42, 1.08 + .012 * math.sin(t * 29)))
HY = [6.]
WET = ('WATER', 'NIGHT_L', 'STARS2', 'MYVEST')
def lant(p, e=60): LN.location = p; LNL.location = Vector(p) + V(0, -.25, .35); LNL.rotation_euler = (Vector((0, .9, .5)) - LNL.location).to_track_quat('-Z', 'Y').to_euler(); LNL.data.energy = e
def cook(t, i, y=1.35, x=.12, **k): p = (x, y + .55, -.62 + .03 * math.sin(t * 1.3)); kk = dict(lean=.38, lid=.05, brow=(1.1, -.6), smile=.1, L=(-.25, -.62, .72), R=(.42, -.3, .9)); kk.update(k); act(CK, t, i, 90, loc=p, rz=face(p, cam.location), **kk); noarm(CK, 0)
def hold_(t): I_ = cam.matrix_basis.inverted(); HR.pose((.07, -.33 + .008 * math.sin(t * 5), -.62), (.75, .15, .2), .85, (.42, -.95, .1)); HK.pose((.055, -.27 + .008 * math.sin(t * 5), -.66), (.35, pi, .25), .8, I_ @ shoulder(CK, -1)); noarm(CK, 0)
def s0(t, l, d, u):
    e = W(0, 'and') - .12; night(.6); s.view_settings.exposure = 1.2; P = ship(17 - .5 * l, .33)
    if t < e:
        scene(*STERN, 'BAKER', 'STARS'); q = ss(l, 0, e - A(0)); pov(P(lerp(1.5, .8, q), lerp(-233.0, -231.5, q), lerp(-14.5, -14.85, q)), P(-.05, -228.2, lerp(-15.7, -15.0, q)), lerp(23, 25, q), .05, t, f=5, dof=P(0, -228.6, -14.8), sh=.8)
        b = P(.0, -228.55, -16.15); act(BK, t, None, 3, loc=b, rz=.25, head=(.12, -.16, .06), look=(.15, .08 - .25 * ss(l, .1, .3) * (1 - ss(l, .75, .95))), lid=.02, brow=(1.0, -.5), smile=-.4, L=(-.52, .32, 1.12), R=(.52, .30, 1.12), Lr=(0, 0, 0), lean=.10 + .03 * math.sin(t * 2), jit=.004, feet=[(-.16, .06, 0), (.16, .06, 0)])
    else:
        scene(*STERN, 'CROWD', 'BUN'); q = ss(t, e, e + .5); pov(P(.05, -228.42, -14.35), P(0, lerp(-206, -214, q), -16.4), 20, -.05, t, f=9, dof=P(0, -226, -15)); r = lambda x: P(x, -227.72, -14.84)
        grip(HL, r(-.42), (.15, .2, .1), .95); up = ss(t, W(0, 'came') - .3, W(0, 'came') + .1); hnd(HR, .13, lerp(-.75, -.2, up), -.62, (.55, .1, -.25), .55, t); attach(BUN, HR, (0, .085, -.06), (.3, 0, .4))
        [on_rail(CR[k], P, loc, t, 5 + k, z) for k, loc, z in ((0, (-1.5, -223.4, -16), 1.1), (3, (1.45, -221.5, -16), -.9), (2, (2.6, -217, -16), -1.2), (1, (-2.4, -216.5, -16), 1.0), (4, (.3, -213, -16), .1))]
def s1(t, l, d, u):
    b = W(1, "You're", 1) - .08
    if t < b: scene('CABIN', 'LID'); cabin(0, lamp=.95); s.view_settings.exposure = 1.7; bedcam(t, .0, .32 - .2 * u, (.0, 2.6, 1.2)); eyelids(cl(1 - 1.0 * ss(l, .1, .5) + .45 * math.exp(-((l - .85) * 7) ** 2))); OF.pose(loc=(.35, 2.9, 0), t=t); return
    # you, at work, happy: the same table you end up at
    g = W(1, "Life's") - .1; v = t - b; scene('CABIN', 'BAKER', 'TABLE'); cabin(0., bed=False); HATP.location = (0, 0, -9); pov((.0, -.8 + .2 * ss(v / 1.9), 1.5), (.12, 1.5, 1.25), 23, 0, t, f=4, dof=(.1, 1.2, 1.5), sh=.8); p = (.12, 1.35, 0); k = ss(t, g, g + .2); w = math.sin(v * 9) * (1 - k)
    act(BK, t, None, 3, loc=p, rz=face(p, cam.location) * .6, lid=.12, brow=(.9, -.2), smile=.9, mouth=dict(open=.22 * k, smile=.9, wide=.15), head=(.1 * w * .5, -.04 * k, .10 * k), lean=.1 * (1 - k), L=(-.32, -.48 - .08 * w, lerp(1.02, 1.5, k)), R=(.3, -.48 + .08 * w, lerp(1.02, 1.5, k))); BUN.matrix_basis = Matrix.Translation((0, 0, -50))
def s2(t, l, d, u):
    scene('CABIN', 'OFF'); cabin(1.); o = ss(l, .1, .28); cabin(o); z = ss(l, .1, .6); bedcam(t, .35 * z, .1 * (1 - z), (.22, 2.4, 1.4)); g = ss(t, W(2, 'lifeboats') - .5, W(2, 'lifeboats') - .2); w = math.sin(t * 9) * (1 - g)
    if t > W(2, 'He') - .08: pov((-.55, .35, 1.5), (.3, 2.05, 1.52), 27 + 4 * ss(l, 2, 3.9), -.09, t, f=4, dof=(.3, 1.8, 1.5))
    off_door(t, 2, fr=W(2, 'get') - .05, amp=1.35, lid=.03, brow=(.9, .7), smile=-.2, lean=.12, R=(lerp(.5, .72, g), -.4, lerp(1.25, 1.75, g) + .06 * w), L=(-.46, -.1, 1.0), e=1.4)
def s3(t, l, d, u):
    w = W(3, 'what'); scene('CABIN', 'BAKER'); cabin(1.); s.view_settings.exposure = 1.25; HATP.location = (0, 0, -9); pov((.95, .75, 1.35), (-1.05, .0, lerp(1.28, 1.36, u)), lerp(25, 31, ss(u)), .05, t, f=4, dof=(-.9, .05, 1.4)); k = ss(t, w - .12, w + .08); p = (-1.02, -.1, -.12)
    act(BK, t, 3, 3, fr=w - .05, loc=p, rz=face(p, cam.location), lid=.3 - .3 * k, brow=(lerp(.2, 1.3, k), -.4), smile=-.2, amp=1.3, head=(.05, .02, .16 * k), look=(0, 0), L=(-.5, -.4, 1.0 + .2 * k), R=(.5, -.4, 1.0 + .2 * k)); BLK.location = (-1.02, .52, .72)
def s4(t, l, d, u):
    k = E(4) + 9; scene(*DECKS, 'BOAT', 'ROPES', 'CROWD', 'LOAVES', 'BOAT_P'); deck(t); boat(.18, .02 * math.sin(t)); st = .035 * abs(math.sin(l * 6.2)) * (1 - ss(t, W(4, 'nobody') - .3, W(4, 'nobody'))); y = lerp(-2.6, -1.1, ss(l, 0, W(4, 'nobody') - A(4))); pov((-.45, y, 1.58 + st), (lerp(2.6, .1, ss(t, W(4, 'nobody') - .7, W(4, 'nobody') - .1)), 3.2, 1.3), 21, .03, t, f=6, dof=(0, 2.2, 1.4))
    [act(CR[j], t, None, 20 + j, loc=p, rz=face(p, cam.location) * .8 + z, head=(sh_ * .42 * math.sin(t * 7 + j) * ss(t, W(4, 'nobody') - .1, W(4, 'nobody') + .15), .0, 0), smile=-.35, brow=(.3, .4), L=L_, R=R_) for j, p, z, sh_, L_, R_ in ((0, (-1.35, 1.5, 0), 0, 1, (-.08, -.42, 1.02), (.1, -.44, .95)), (3, (-.35, 2.2, 0), 0, 1, None, (.14, -.42, 1.05)), (1, (.62, 1.55, 0), 0, 1, (-.4, -.35, .95), (.42, -.4, 1.2)), (4, (-1.1, 3.3, 0), .2, 1, None, None), (2, (.45, 3.5, 0), -.2, 1, None, (.42, -.38, 1.35)))]
    LA.pose(loc=(0, -30, 0), t=t); LV.matrix_basis = cam.matrix_basis @ Matrix.Translation((.012 * NZ(t, 61), -.47 + .3 * st + .01 * NZ(t, 62), -.74)) @ Euler((-.9, 0, 0)).to_matrix().to_4x4(); hnd(HR, .25, -.44, -.62, (.2, .9, .5), .55, t); hnd(HL, .25, -.44, -.62, (.2, -.9, -.5), .55, t)
def s5(t, l, d, u):
    scene(*DECKS, 'BOAT', 'ROPES', 'BOAT_P', 'CROWD'); deck(t); boat(.18); pov((-.35, .1, 1.62), (.12, 2., 1.5), 23, .02, t, f=3.6, dof=(.1, 1.45, 1.6)); [act(CR[j], t, None, 20 + j, loc=p, rz=face(p, cam.location), smile=-.3, brow=(.6, -.3)) for j, p in ((0, (-1.3, 2.6, 0)), (3, (-.75, 3.6, 0)))]; [CR[j].pose(loc=(0, -30, 0), t=t) for j in (1, 2, 4)]
    g = ss(t, W(5, 'that') - .15, W(5, 'that') + .1); p = (.12, 1.5, 0); act(LA, t, 5, 30, fr=W(5, "I'm") - .05, loc=p, rz=face(p, cam.location) + .1, amp=1.35, lid=.08, brow=(.9, .6 - .9 * g), smile=-.5, head=(.75 * g * (1 - ss(t, W(5, 'thing') + .1, W(5, 'thing') + .3)), -.06, .05), L=(-.3, -.42, 1.02), R=(lerp(.3, .75, g), lerp(-.42, -.1, g), lerp(1.02, 1.32, g)), e=1.4)
def s6(t, l, d, u):
    scene(*DECKS, 'BOAT', 'ROPES', 'BOAT_P', 'CROWD'); deck(t); boat(.18, .1 * math.exp(-max(0, t - E(6) + .45) * 4) * math.sin(max(0, t - E(6) + .45) * 14)); [act(CR[j], t, None, 20 + j, loc=p, rz=face(p, cam.location), smile=-.3, brow=(1.2, -.5), mouth=dict(open=.4 * ss(u, .5, .7), smile=-.3, wide=.11)) for j, p in ((0, (-1.3, 2.6, 0)), (3, (-.75, 3.6, 0)))]; [CR[j].pose(loc=(0, -30, 0), t=t) for j in (1, 2, 4)]
    g = W(6, 'throw') - .3; a = ss(t, g, g + .35); b = cl((t - g - .35) / .75); p = Vector((.12, 1.5, 0)).lerp(Vector((.45, 1.35, .35)), a); q = p.lerp(Vector((3.3, 2.7, .55)), b) + Vector((0, 0, 1.5 * 4 * b * (1 - b) * .75)); pov((-.35, .1, 1.62), Vector((.12, 2, 1.5)).lerp(Vector((3.0, 2.8, 1.5)), ss(b)), 22, .02 - .1 * a, t, f=4, dof=q + V(0, 0, 1.4))
    fl = a > .3; act(LA, t, None, 30, loc=q, rz=face(q, cam.location) + b * 5.5, lid=-.0 if fl else .15, side=.5 * math.sin(b * pi), lean=-.4 * math.sin(b * pi), brow=(1.4, -.6) if fl else (.6, .3), mouth=dict(open=1. if fl else .1, smile=-.2, wide=.13), L=(-.6, -.2, 1.5 + .25 * math.sin(t * 25)) if fl else (-.3, -.42, 1.02), R=(.6, -.2, 1.5 - .25 * math.sin(t * 25)) if fl else (.3, -.42, 1.02), e=.5)
    r = ss(l, .1, .6); f = 1 - b; hd = q + V(0, 0, .95)
    if b < .25: [grip(h, Vector((-.35, .1, 1.1)).lerp(hd + V(h.sg * .24, -.22, 0), r), (.5, -h.sg * .5, h.sg * .3), .35, 1.7) for h in (HR, HL)]
    else: [hnd(h, .2, -.22 - .3 * ss(b, .5, 1), -.62, (.8, h.sg * .3, -h.sg * .3), .15, t) for h in (HR, HL)]
def s7(t, l, d, u):
    m = W(7, 'Boat') - .1; scene(*DECKS, 'BOAT', 'ROPES', 'BOAT_P', 'CROWD'); deck(t); boat(.18, .02 * math.sin(t * 1.4)); q = ss(t, m, m + .6); pov((-.3, .1 + .35 * u, 1.6), (lerp(3.3, 2.65, q), lerp(3.0, 1.2, q), lerp(1.1, .75, q)), lerp(21, 25, q), .02, t, f=6, dof=(2.6, 1, .8)); inboat(t)
    for j, (x, y) in ((3, (-.3, 2.2)), (4, (.15, -1.0))): act(CR[j], t, None, 20 + j, loc=(BX[0] + x, BX[1] + y, .3 - .18), rz=face((BX[0] + x, BX[1] + y), cam.location), smile=-.3, brow=(.8, -.5), L=(-.15, -.42, 1.05), R=(.15, -.42, 1.05))
    [CR[j].pose(loc=(0, -30, 0), t=t) for j in (0, 1, 2)]; c = .05 * math.sin(l * 16) * (1 - q); r = ss(t, W(7, 'meant') - .3, W(7, 'meant')); hnd(HR, lerp(.07, .1, r) + c, lerp(-.3, -.2, r), -.62, (.35 + .1 * r, .3, -.5 + .4 * r), (.4, .4, .4, .4) if r < .5 else (.03, 1, 1, 1), t, thumb=.6); hnd(HL, .07 - c, -.31 - .3 * r, -.63, (.35, -.3, .5), .4, t)
def s9(t, l, d, u):
    y0 = W(9, 'You', 1) - .1
    if t < y0:  # you, left behind, looking straight at us
        scene(*DECKS, 'BAKER'); deck(t); v = (t - A(9)) / (y0 - A(9)); pov((-.1, -1.0 + .55 * ss(v), 1.5), (.0, 1.0, 1.45), 25, .03, t, f=3.5, dof=(0, .7, 1.5), sh=.8); w = W(9, 'anyone'); act(BK, t, None, 3, loc=(0, 1.0, 0), rz=face((0, 1.0), cam.location), e=.35, lid=.42 - .25 * ss(t, w, w + .15), brow=(.1 + .8 * ss(t, w, w + .15), .1), smile=-.35, mouth=dict(open=0, smile=-.35, wide=.1), look=(0, 0), L=(-.5, -.1, .72), R=(.5, -.1, .72)); return
    u = min(1., (t - y0) / 1.6)
    h = W(9, 'back') - .15; k = W(9, 'have') - .45; scene('CABIN', 'GLASS'); cabin(.0, bed=False); BLK.location = (-1.02, .62, .5); r = ss(t, k, k + .5); dr = ss(t, W(9, 'drink') - .05, W(9, 'drink') + .35); pov((-.55, .15, 1.38), Vector((.75, 1.9, 1.0)) + V(0, 0, 1.1 * dr), 22, .16 + .03 * math.sin(t * .9), t, f=4, dof=(.9, 1.2, .95))
    if t < k - .15: pov(Vector((-.1, -.9, 1.6)).lerp(Vector((-.25, .1, 1.45)), ss(u, 0, .45)), Vector((1.15, 1.15, 1.0)), 23, .14 + .03 * math.sin(t * .9), t, f=4, dof=(1.1, 1.1, 1)); q = ss(t, k - .7, k - .2); hnd(HR, lerp(.3, .08, q), lerp(-.8, -.16, q), lerp(-.5, -.75, q), (.2, .3, -.1), lerp(.2, .6, q), t); GL.location = (1.12, .95, .85); GL.scale = (1.3, 1.3, 1.3); return
    DR_.rotation_euler = (0, 0, .25 + .2 * math.sin(t * 1.3)); COR.data.energy = 10; pr = ss(l, .15, .6) * (1 - ss(t, k - .1, k + .25)); hnd(HR, lerp(.13, .045, dr), lerp(lerp(-.3, -.19, r), -.05, dr), lerp(-.62, -.36, dr), (.35 + .75 * dr, .15, 1.25), .78, t); attach(GL, HR, (-.0, -.075, .06), (pi / 2 - .3 + .2 - .35, 0, -1.25) if 0 else (0, 0, 0)); m = cam.matrix_basis @ Matrix.Translation((lerp(.085, .0, dr), lerp(lerp(-.38, -.27, r), -.07, dr), lerp(-.62, -.33, dr))) @ Euler((.12 - 1.35 * dr * 0 + 1.05 * dr, 0, -.05)).to_matrix().to_4x4() @ Matrix.Rotation(-pi / 2, 4, 'X') @ Matrix.Rotation(0, 4, 'X'); GL.matrix_basis = m; GL.scale = (1.7, 1.7, 1.7)
    hnd(HL, .2, -.42, -.62, (.1, -.2, .2), .6, t)
def s12(t, l, d, u):
    h = W(12, 'crack') - .1; scene(*DECKS, 'CROWD', 'SAIL'); deck(t); fl = 1. if t < h or t > h + 1.0 else 1 - .55 * max(0, math.sin((t - h) * 4 * pi)) ** .7; [setattr(o.data, 'energy', o.data.energy * fl) for o in DKL]; j = .05 * math.exp(-max(0, t - h) * 2.2) * (t > h)
    pov((-.7 + j * math.sin(t * 60), -1.6 + .3 * u, 1.62 + j * math.cos(t * 51)), (lerp(.6, -.2, ss(t, h, h + .3)), 6, 1.0), 20, .06 + .12 * ss(t, h, h + .6), t, f=8, dof=(0, 3, 1.4), sh=1.5)
    r = W(12, 'crack') + .1
    for n, (c, x, st) in enumerate(((CR[0], -1.5, 0), (SA[1], .5, .35), (CR[3], -.5, .6), (CR[2], .9, .95), (SA[2], -1.7, 1.15), (CR[4], .1, 1.4), (CR[1], -1.0, 1.7), (SA[0], .7, 2.0))):
        y = 9.5 + st * 2.6 - 4.6 * max(0, t - r); ph = t * 13 + n * 1.7; y = y if t > r else 9.5 + st * 2.6; robe = c.robe; act(c, t, None, 60 + n, loc=(x + .12 * math.sin(ph * .5), y, 0), rz=.08 * math.sin(ph * .5), lean=.22, bob=.07 * abs(math.sin(ph)), brow=(1.3, -.8), lid=0., mouth=dict(open=.75, smile=-.3, wide=.12), L=(-.45, -.35 + .3 * math.sin(ph), 1.1), R=(.45, -.35 - .3 * math.sin(ph), 1.1), **({} if robe else dict(feet=[(-.16, -.3 * math.sin(ph), .14 * max(0, math.cos(ph))), (.16, .3 * math.sin(ph), .14 * max(0, -math.cos(ph)))])))
    q = ss(t, h, h + .2); hnd(HR, .2, lerp(-.8, -.2, q), -.6, (.6, .3, -.2), .12, t, spread=.1); hnd(HL, .2, lerp(-.8, -.24, q), -.6, (.6, -.3, .2), .12, t, spread=.1)
def s15(t, l, d, u):
    a, b = W(15, 'Most') - .15, E(15); wet(t, .5); scene(*WET); g = ss(t, a, a + .5)
    if t < a: swimcam(t, (0, 2.2, -.05), .42, 21, f=5, dof=(0, .7, .1)); myvest(); sh_ = .006 * math.sin(t * 38); [hnd(h, .13, -.2 + sh_, -.55, (.75, h.sg * .5, -h.sg * .5), .3, t) for h in (HR, HL)]
    else: swimcam(t, (lerp(-9, 9, ss(u, .25, 1)), 30, 3.2), .34, 20, f=11, dof=(0, 20, 0)); myvest(); paddle(t, 2.4)
def s20(t, l, d, u):
    g = W(20, 'grabs') - .1; HY[0] = 2.6; wet(t, .5); scene(*WET, 'HULL', 'COOK', 'OTHERHAND'); q = ss(t, g, g + .12); swimcam(t, Vector((0, 3, 2.2)).lerp(Vector((.0, 1.5, .85)), ss(t, g - .35, g + .1)), .26, 23, .08 * (1 - q), f=5, dof=(0, .9, .5)); HU.location = (0, HY[0] + .55, .02); HU.rotation_euler = (0, .04 * math.sin(t), 1.35); cook(t, None, 1.75)
    I_ = cam.matrix_basis.inverted(); r = ss(t, W(20, 'then') - .1, g); y = lerp(-.38, -.3, r) + .03 * math.exp(-max(0, t - g) * 6) * math.sin((t - g) * 30) * (t > g); HR.pose((.03, y, -.62), (.95, .15, .25), .35 + .5 * q, (.42, -.95, .1)); k = ss(t, g - .3, g); HK.pose((lerp(-.2, .03, k), lerp(-.2, y + .06, k), lerp(-.92, -.66, k)), (.35, pi, .25), .15 + .65 * q, I_ @ shoulder(CK, -1))
def s21(t, l, d, u):
    HY[0] = 2.4; wet(t); scene(*WET, 'HULL', 'COOK', 'OTHERHAND', 'LANT'); lant((-.75, 1.9, .55)); swimcam(t, (.12, 1.9, 1.12), .5, 25 + 3 * u, .03, f=3.2, dof=(.1, 1.1, 1.2)); HU.location = (0, HY[0] + .55, .02); HU.rotation_euler = (0, .04 * math.sin(t), 1.35); cook(t, None, 1.45, lid=.0, brow=(1.2, -.5), smile=lerp(.1, 1., ss(l, .3, .7)), mouth=None if l < .35 else dict(open=.25, smile=1., wide=.16)); hold_(t)
def s22(t, l, d, u):
    if t > W(22, 'And', 1) - .1: return bakery(t, l, d, u, (t - W(22, 'live') + .15) / (E(23) - W(22, 'live')))
    a = W(22, 'till') - .2; HY[0] = 2.4; wet(t)
    if t < a: scene(*WET, 'HULL', 'COOK', 'OTHERHAND', 'LANT'); lant((-.75, 1.9, .55)); swimcam(t, (.12, 1.9, 1.12), .5, 24, .03, f=3.2, dof=(.1, 1.1, 1.2)); HU.location = (0, HY[0] + .55, .02); HU.rotation_euler = (0, .04 * math.sin(t), 1.35); cook(t, None, 1.45, smile=1.0, brow=(.9, -.7), lid=.08, mouth=dict(open=.28, smile=1., wide=.17)); hold_(t)
    else:
        q = ss(t, a, W(22, 'live') - .1); scene(*WET, 'COOK', 'OTHERHAND', 'BOAT', 'SAIL', 'LANT', 'HULL'); BO.location = (1.2, lerp(9, 5.2, q), -.18 + .05 * math.sin(t * 1.5)); BO.rotation_euler = (0, .03 * math.sin(t * 1.2), .55); OAR.location = (0, 0, .5); OAR.rotation_euler = (0, 0, pi / 2); [act(c, t, None, 95 + j, loc=BO.location + V((-.55, .35, .1)[j], (-1.6, -.7, .8)[j], .05), rz=0, smile=.6, brow=(.7, -.2), R=(.5, -.35, 1.75) if j == 0 else None) for j, c in enumerate(SA)]
        lant(BO.location + V(-.3, -3.4, 1.0), 160); HU.location = (-2.6, 3.4, 0); HU.rotation_euler = (0, 0, .5); swimcam(t, (.35, 5, .95), .5, 21, .02, f=5, dof=(0, 2.5, 1)); cook(t, None, 1.75, -.62, lean=.1, rz=0, smile=.8, head=(-.5 * (1 - 0), 0, 0)) if 0 else act(CK, t, None, 90, loc=(-.55, 1.75, -.62), rz=face((-.72, 1.7), cam.location) + 1.1 * ss(q, .05, .3) * (1 - ss(q, .7, .9)), smile=.9, lid=.2, brow=(.9, -.4), L=(-.2, -.55, 1.15), R=(.3, -.5, 1.2)); hold_(t)
def bakery(t, l, d, u, a=0.):
    """forty-four years later: same face, white hair, bread"""
    scene('CABIN', 'OLD', 'TABLE'); cabin(0., bed=False); HATP.location = (0, 0, -9); pov((.0, -.75 + .35 * ss(a), 1.5), (.12, 1.5, 1.22), 23, 0, t, f=4, dof=(.1, 1.2, 1.5), sh=.8); p = (.12, 1.35, 0); k = ss(t, A(23) - .1, A(23) + .3)
    act(OB, t, None, 3, loc=p, rz=face(p, cam.location) * .6, lid=.2, brow=(.7, -.2), smile=.9, mouth=dict(open=.0 if k < .5 else .2, smile=.9, wide=.14), head=(0, .0, .06), L=(-.32, -.48, 1.08), R=(.3, -.5, lerp(1.08, 1.42, k))); BUN.matrix_basis = Matrix.Translation((0, 0, -50))
def s23(t, l, d, u): bakery(t, l, d, u, (t - W(22, 'live') + .15) / (E(23) - W(22, 'live')))
def n8a(t, l, d, u):
    w = W(8, 'leave') - .3; scene(*DECKS, 'BOAT', 'ROPES', 'OFF', 'SAIL', 'BOAT_P'); deck(t); boat(.18 - .9 * ss(t, w + .3, E(8))); p = (.55, 1.55, 0); pov((-.4, .1, 1.6), (lerp(.75, 1.2, ss(t, w, w + .3)), 2.2, 1.45), 21, .03, t, f=4.5, dof=(.5, 1.6, 1.6)); inboat(t, BO.location.z)
    a = ss(t, w - .1, w + .1); act(OF, t, None, 7, mouth=dict(open=.35 + .35 * abs(math.sin(t * 9)), smile=-.2, wide=.14), loc=p, rz=face(p, cam.location) * .8 - .5 * (1 - a) + .3 * a, amp=1.35, lid=.05, brow=(.7, .6), smile=-.2, e=1.4, head=(-.45 * (1 - a) + .3 * a, 0, 0), look=(-.3 + .5 * a, 0), R=(lerp(.35, .55, a), -.3, lerp(1.0, 1.9, a) + .05 * math.sin(t * 12) * a), L=(lerp(-.72, -.45, a), -.35, lerp(1.35, 1.0, a)))
    for j, c in enumerate(SA): h = ss(l, .15 + .2 * j, .8 + .2 * j); q = Vector((-.95 + .1 * j, 2.7 + .55 * j, 0)).lerp(Vector((BX[0] - .5 + .4 * j, BX[1] + 1.4 - 1.2 * j, BO.location.z + .3 - .1)), h) + V(0, 0, 1.6 * h * (1 - h)); act(c, t, None, 40 + j, loc=q, rz=lerp(face(q, cam.location), 1.2, ss(h, 0, .3) * (1 - ss(h, .8, 1))), smile=.6, brow=(.7, 0), bob=.04 * abs(math.sin(t * 9)) * (h > 0) * (h < 1))
def n8b(t, l, d, u):
    scene(*DECKS, 'BOAT', 'ROPES', 'SAIL', 'BOAT_P', 'DOWNL'); deck(t); z = -2.2 - 3.0 * u; boat(z, .03 * math.sin(t * 2)); q = ss(l, 0, .45); pov((lerp(.4, 1.72, q), 1.9, lerp(1.6, 1.72, q)), (3.1, 2.75, z + .8), 21, -.06, t, f=8, dof=(3, 2.7, z + 1)); inboat(t, z, 1. if t > W(8, 'without') else 0.)
    for j, c in enumerate(SA): p = (BX[0] - .35 + .3 * j, BX[1] + 1.9 - 1.75 * j - (.6 if j == 1 else 0), z + .2); act(c, t, None, 40 + j, loc=p, rz=face(p, cam.location), head=(0, -.45, 0), look=(0, .2), smile=.7, brow=(.8, 0), L=(-.35, -.3, 1.0), R=(.45, -.3, 1.75 + .1 * math.sin(t * 8 + j)) if j == 0 else (.35, -.3, 1.0))
    r = ss(t, W(8, 'without') - .3, W(8, 'without')); hnd(HR, .17, lerp(-.7, -.16, r), -.66, (.15, .1, -.1), .18, t, spread=.12); hnd(HL, .2, -.36, -.6, (.2, -.1, .15), .7, t)
def s8(t, l, d, u):
    e = W(8, 'leave') - .05
    if t < e: n8a(t, l, e - A(8), l / (e - A(8)))
    else: n8b(t, t - e, E(8) - e, (t - e) / (E(8) - e))
def chairs(t, l, d, u):
    c, f, th = W(10, 'chairs') - .15, W(10, 'Chairs', 1) - .15, W(11, 'throw') - .35
    if t < c:  # the idea arrives
        g = W(10, 'think') + .55; k = ss(t, g, g + .2); v = (t - A(10)) / (c - A(10)); scene('CABIN', 'BAKER'); cabin(.0); s.view_settings.exposure = 1.25; HATP.location = (0, 0, -9); pov((.75, .55, 1.4), (-1.05, .0, 1.38), lerp(28, 37, ss(v)), -.05, t, f=4, dof=(-.9, .05, 1.4)); p = (-1.02, -.1, -.12)
        act(BK, t, None, 3, loc=p, rz=face(p, cam.location), e=.5, lid=.04, brow=(lerp(.5, 1.5, k), -.2), look=(.45 * (1 - k), .22 * (1 - k)), mouth=dict(open=.0, smile=lerp(-.3, .8, k), wide=.11 + .03 * k), head=(.12 * (1 - k), .08 * (1 - k), .05), L=(-.5, -.4, 1.0), R=(.2, -.5, 1.12)); BLK.location = (-1.02, .52, .72); return
    if t < f:
        scene('PROM', 'SEA', 'CHAIR', 'NIGHT_L'); night(.6); s.view_settings.exposure = .95; q = ss(t, c - .1, c + .25); pov((-.3, -.9, 1.55), Vector((.1, 3, 1.3)).lerp(Vector((.75, .7, .45)), q), lerp(22, 27, q), .08, t, f=5, dof=(.7, .7, .5)); CHR.location = (.75, .75, .32); CHR.rotation_euler = (0, 0, 2.6); r = ss(t, c, c + .3); hnd(HR, .13, lerp(-.8, -.22, r), -.62, (.1, .1, -.1), (.03, .95, 1, 1), t, thumb=1.)
        return
    scene('PROM', 'SEA', 'CHAIR', 'FLOATERS', 'AIRCH', 'NIGHT_L'); night(.6); s.view_settings.exposure = .95; per = .5; k = int(max(0, t - th) / per); a = ((t - th) % per) / per if t > th else 0.; pov((0, .2 + (.12 * math.sin(a * pi) if t > th else 0), 1.72), (0, 6, -1.9 if t > th - .2 else .2), 20, .09, t, f=9, dof=(0, 1.6, 1.4), sh=1.6)
    n = 3 + int(ss(t, th, E(11)) * 11); R_ = random.Random(8)
    for i, o in enumerate(FC): x, y, z = R_.uniform(-3.6, 3.6), R_.uniform(3.6, 13), R_.uniform(0, 6); o.location = (x, y, -8 + .12 * math.sin(t * 1.6 + z)) if i < n else (0, 0, -90); o.rotation_euler = (.12 * math.sin(t * 1.3 + z), .15 * math.sin(t * 1.1 + z), z)
    SEA0.location = (0, 0, 19.9)
    if t < th: r = ss(t, f, f + .3); CHR.location = (0, 1.05, lerp(.3, 1.22, r)); CHR.rotation_euler = (.35, 0, pi)
    else:
        y = lerp(.75, 1.9, ss(a, .3, .75)); CHR.location = (0, y, lerp(.7, 1.35, ss(a, 0, .3))); CHR.rotation_euler = (.2 - .8 * ss(a, .5, 1), 0, pi)
        for j, o in enumerate(AC): v = (a + j) * per; ok = k - j >= 1; o.location = (.35 * (-1) ** (k - j), 2.1 + 3.2 * v, 1.3 - 4.9 * v * v) if ok else (0, 0, -90); o.rotation_euler = (-.6 - 3.5 * v, 1.2 * v * (-1) ** (k - j), pi)
    for h in (HR, HL): w_ = CHR.location + V(h.sg * .29, -.12, .03); grip(h, w_ if (t < th or a < .72) else Vector((h.sg * .3, 1.0, 1.15)), (.25, h.sg * .2, 0), .8 if t < th or a < .55 else .2)
s10 = s11 = chairs
def s13(t, l, d, u):
    a, b, c = W(13, 'ride') - .35, W(13, 'like') - .1, E(13); night(.6); s.view_settings.exposure = 1.2
    hl = W(13, 'rail') - .05
    if hl <= t < W(13, 'Titanic') - .1:  # hanging on, same as the first shot
        v = (t - hl) / (W(13, 'Titanic') - .1 - hl); P = ship(14, .36); scene(*STERN, 'BAKER', 'STARS'); pov(P(-1.5, lerp(-231.6, -231.1, v), -14.6), P(.05, -228.3, -15.0), 27, -.06, t, f=5, dof=P(0, -228.6, -14.8), sh=1.2)
        act(BK, t, None, 3, loc=P(.0, -228.55, -16.15), rz=-.3, head=(-.1, -.1, -.06), look=(-.1, .1 - .5 * ss(v, .5, .7)), lid=.0, brow=(1.2, -.5), smile=-.5, L=(-.52, .32, 1.12), R=(.52, .30, 1.12), Lr=(0, 0, 0), lean=.10 + .03 * math.sin(t * 3), jit=.01, feet=[(-.16, .06, 0), (.16, .06, 0)])
    elif t < a:
        scene(*STERN, 'STARS'); P = ship(16.5, .36); q = ss(l, .1, a - A(13) - .1); y = lerp(-226.3, -228.45, q); z = -14.3 + .75 * math.sin(q * pi); pov(P(.1, y, z), P(.1, -236, -19 - 6 * q), 20, .12 * math.sin(q * pi), t, f=9, dof=P(0, -228, -15), sh=1.4); [grip(h, P(-h.sg * .4, -227.75, -14.84), (.15, h.sg * .2, 0), .95) for h in (HR, HL)]
    elif t >= (o := W(13, 'Titanic') - .1):
        q = cl((t - o) / (c - o)); E_ = ship(1.2, .42); C = E_(2.1, -233.4, -14.6); P = ship(lerp(11, 1.2, q), lerp(.38, .42, q)); scene(*STERN, 'BAKER', 'STARS'); C.z = max(C.z, .9 - 28); pov(C, P(-.02, -228.5, lerp(-15.6, -15.1, q)), lerp(22, 27, q), .04, t, f=6, dof=P(0, -228.6, -14.8), sh=.8)
        act(BK, t, None, 3, loc=P(.0, -228.5, -16.48), rz=.3, head=(.25 * math.sin(t * 2), -.05, .05), look=(.5 * math.sin(t * 2.2), .25), lid=.22, brow=(.9, .2), mouth=dict(open=.16, smile=-.2, wide=.05), L=(-.16, -.5, .98), R=(.16, -.5, 1.04), Lr=(0, 0, 0), jit=.004, feet=[(-.16, .06, 0), (.16, .06, 0)])
    else:
        q = ss(t, a, c); scene(*STERN, 'CROWD'); P = ship(lerp(14, 1.6, q ** 1.4), .36 + .06 * q); pov(P(.05, -228.42, -14.3), P(0, lerp(-208, -214, q), -17), lerp(20, 18, q), -.05 + .03 * math.sin(t * 3), t, f=9, dof=P(0, -226, -15), sh=1.8); [grip(h, P(h.sg * .4, -227.72, -14.84), (.15, h.sg * .2, 0), .97) for h in (HR, HL)]
        lights(1 if t < b else (.05 if (math.sin(t * 40) > .3 or t > b + .7) else 1)); [on_rail(CR[k], P, loc, t, 5 + k, z) for k, loc, z in ((0, (-1.5, -223.4, -16), 1.1), (3, (1.45, -221.5, -16), -.9), (2, (2.6, -217, -16), -1.2), (1, (-2.4, -216.5, -16), 1.0), (4, (.3, -213, -16), .1))]
def s14(t, l, d, u):
    if 1:
        h_ = W(14, 'hair'); q = ss(l, 0, .5); wet(t); scene('WATER', 'NIGHT_L', 'STARS2', 'BAKER'); pov((.25, -1.15, .62), (0, .9, .62), 24, .03, t, f=4, dof=(0, .7, .8)); act(BK, t, None, 3, loc=(0, .75, -1.36 + wav(0, .75, t) + .13 + .5 * (1 - q) * -1), rz=-.1, head=(.1, .02, .05), look=(0, .3 * ss(t, h_ - .2, h_)), lid=.08, brow=(1., .1), smile=.35, L=(-.75, -.3, 1.32 + .06 * math.sin(t * 4)), R=(lerp(.75, .3, ss(t, h_ - .35, h_)), -.35, lerp(1.32, 2.0, ss(t, h_ - .35, h_))))
def s16(t, l, d, u):
    j = W(16, 'Just') - .12
    wet(t, .58); scene('WATER', 'NIGHT_L', 'STARS2', 'BAKER')
    if t < j: pov((.9, -2.4 + .3 * u, .75), (0, .9, .5), 24, .03, t, f=5, dof=(0, .7, .8))
    else: pov((-1.1, -.7, .5), (0, .75, .72), 24, -.04, t, f=4, dof=(0, .7, .8))
    p = t * 4.2; act(BK, t, None, 3, loc=(.05 * math.sin(t * .9), .75, -1.24 + wav(0, .75, t)), rz=.2 * math.sin(t * .7) if t < j else -.9, head=(.15 * math.sin(t * .8), -.1, .08 * math.sin(t * 1.4)), look=(.3 * math.sin(t * .9), .15), lid=.3, brow=(.5, 0), mouth=dict(open=.12 + .1 * max(0, math.sin(t * 5)), smile=.2, wide=.07), L=(-.72 + .1 * math.cos(p), -.35 + .2 * math.sin(p), 1.25), R=(.72 + .1 * math.cos(p), -.35 - .2 * math.sin(p), 1.25))
def n17a(t, l, d, u):
    q = ss(u, .05, 1); HY[0] = lerp(8.5, 3.3, q); wet(t); scene(*WET, 'HULL', 'SAIL', 'CROWD'); swimcam(t, (0, HY[0], lerp(1.2, 1.15, q)), .36, 21, f=8, dof=(0, HY[0], 1)); onhull_people(t); SA[0].pose(loc=(0, -30, 0), t=t); [c.pose(loc=(0, -30, 0), t=t) for c in (CR[3], CR[4])]; paddle(t, 6.0, 1.3); myvest()
def n17b(t, l, d, u):
    HY[0] = 2.5; wet(t); scene(*WET, 'HULL', 'SAIL', 'CROWD'); g = W(17, 'no') - .1; p = ss(t, g, g + .2); swimcam(t, (0, HY[0], 1.62), .5, 20, -.06 * p, f=4.5, dof=(0, 1.6, 1.2), y=-.5 * ss(t, g + .1, E(17))); onhull_people(t); [c.pose(loc=(0, -30, 0), t=t) for c in (CR[3], CR[4], CR[1])]
    q = (.05, HY[0] - .25, .12); act(SA[0], t, 17, 80, fr=W(17, 'no') - .05, loc=q, rz=face(q, cam.location), lean=.3 + .12 * p, amp=1.6, lid=.0, brow=(.8, .9), smile=-.3, e=1.5, L=(-.42, -.45 - .25 * p, .95), R=(.36, -.5 - .3 * p, 1.0 + .1 * p)); r = 1 - p; [grip(h, V(h.sg * .4, 1.25, .33), (.1, 0, 0), .45) if t < g + .1 else hnd(h, .26, -.1, -.6, (.7, h.sg * .4, -h.sg * .3), .1, t, spread=.12) for h in (HR, HL)]
def s17(t, l, d, u):
    e = W(17, 'they') - .25
    if t < e: n17a(t, l, e - A(17), l / (e - A(17)))
    else: n17b(t, t - e, E(17) - e, (t - e) / (E(17) - e))
def back2(t, l, d, u):
    HY[0] = 3.2 + 4.5 * ss(t, A(18), E(19)); k = W(19, 'well') - .2; wet(t, .5); scene(*WET, 'HULL', 'SAIL', 'CROWD'); q = ss(t, k, E(19)); swimcam(t, (0, HY[0], lerp(1.0, 3.4, q)), lerp(.36, .2, q), 21, .1 * q, f=8, dof=(0, HY[0], 1)); onhull_people(t); act(SA[0], t, None, 80, loc=(.05, HY[0] - .3, .3), rz=0, brow=(.3, .8), smile=-.5); [c.pose(loc=(0, -30, 0), t=t) for c in (CR[3], CR[4])]; paddle(t, lerp(2.6, 1.0, q), 1 - .6 * q); myvest()
s18 = back2
def s19(t, l, d, u):  # alone in the dark, going under
    w = W(19, "that's"); k = ss(t, w - .1, E(19) - .2); wet(t, .58); scene('WATER', 'NIGHT_L', 'STARS2', 'BAKER'); pov((.15, lerp(-1.5, -1.0, u), .5), (0, .75, lerp(.62, .5, k)), 25, .03, t, f=4, dof=(0, .5, .6))
    act(BK, t, None, 3, loc=(0, .75, -1.22 + wav(0, .75, t) - .55 * k), rz=-.12, e=.5, head=(.05 - .1 * k, 0, .07), look=(0, .12 * k), lid=.22 - .15 * k, brow=(lerp(.4, 1.3, k), -.9), mouth=dict(open=0, smile=-.6, wide=.1), L=(-.72, -.3, 1.3 + .05 * math.sin(t * 3)), R=(.72, -.3, 1.3 - .05 * math.sin(t * 3)))
# stars live in their own collections so near scenes stay clean
for nm, h in (('STARS', 0), ('STARS2', 28)):
    use(nm); e_ = STR.children[0].copy(); COL[0].objects.link(e_); e_.parent = None; e_.location = (0, 0, h)
[c.unlink(STR.children[0]) for c in list(STR.children[0].users_collection)] if False else setattr(STR.children[0], 'scale', (1, 1, 1))
SEA0 = [o for o in bpy.data.collections['SEA'].objects if o.type == 'MESH'][0]
L_ = len(TL); END = E(L_ - 1); CUT = [(A(i), globals()[f's{i}']) for i in range(L_)]
SUB = [W(0, 'and') - .12, W(1, "You're", 1) - .08, W(13, 'Titanic') - .1, W(2, 'He') - .08, W(5, 'One'), W(6, 'throw') + .3, W(7, 'Boat') + .3, W(8, 'leave'), W(9, 'have') - .2, W(10, 'Chairs', 1) - .2, W(12, 'crack') + .5, W(13, 'ride') - .35, W(15, 'Most') - .1, W(16, 'Just') - .1, W(17, 'they') - .2, W(20, 'grabs') - .1, W(22, 'till'), W(22, 'live')]
lights(1); BUN.scale = (1, 1, 1); RESET = freeze()
def frame(f):
    RESET(); s.view_settings.exposure = 1.; lights(1); SHAKE[0] = 0.; [setattr(o.data, 'energy', o.data.energy) for o in DKL]
    t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .6) * FPS) for a, b in zip(pts, pts[1:])]
    if m == 'list': print(','.join(map(str, fs))); fs = []
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
