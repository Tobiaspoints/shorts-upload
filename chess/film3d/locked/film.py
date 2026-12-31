"""Locked in a room until you beat Magnus Carlsen. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from set3d import *
import set3d
TL = json.load(open(sys.argv[1]))['lines']; FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 9); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s.view_settings.exposure = 1.2
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
world('#33407c', '#141a34', .6)

_piece = set3d.piece
def piece(k, col, par):
    if k != 'N': return _piece(k, col, par)
    e = empty(par=par); m = mat(WP if col == 'w' else BP, .32); lathe([(0, 0), (.36, .0), (.37, .07), (.31, .13), (.29, .17), (.24, .28), (.2, .36), (0, .38)], (0, 0, 0), m, e)
    P = [(-.2, .3), (.2, .3), (.21, .5), (.13, .68), (.16, .78), (.3, .72), (.4, .74), (.42, .86), (.3, 1.0), (.16, 1.14), (.12, 1.3), (.03, 1.2), (-.1, 1.14), (-.23, .98), (-.28, .74), (-.25, .5)]
    n = len(P); v = [(x, y, z) for y in (-.12, .12) for x, z in P]; f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    o = add(mesh(v, f, m, False), (0, 0, 0), (0, 0, -pi / 2 if col == 'w' else pi / 2), par=e); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    d = o.modifiers.new('b', 'BEVEL'); d.width = .045; d.segments = 3; o.rotation_euler.z += .5
    for y in (-.135, .135): ball(.035, (.17, y, .98), mat('#ffd92e' if col == 'b' else '#2a1c14', .4), o)
    return e
set3d.piece = piece
POS = {}
for i, c in enumerate('RNBQKBNR'):
    f = 'abcdefgh'[i]; POS[f'w{c}{f}'] = f + '1'; POS[f'wP{f}'] = f + '2'; POS[f'b{c}{f}'] = f + '8'; POS[f'bP{f}'] = f + '7'
# Gates v Carlsen 2014 after 8.hxg4 (checked with python-chess)
GATES = {}
for q, p in {'h8': 'r', 'f8': 'b', 'e8': 'k', 'a8': 'r', 'h7': 'p', 'g7': 'p', 'f7': 'p', 'e7': 'p', 'c7': 'p', 'b7': 'p', 'a7': 'p', 'f6': 'n', 'h5': 'q', 'e5': 'n', 'g4': 'P', 'f3': 'N', 'd3': 'B', 'c3': 'N', 'g2': 'P', 'f2': 'P', 'd2': 'P', 'c2': 'P', 'b2': 'P', 'a2': 'P', 'g1': 'K', 'f1': 'R', 'd1': 'Q', 'c1': 'B', 'a1': 'R'}.items(): GATES[('w' if p.isupper() else 'b') + p.upper() + q] = q

# ---------------------------------------------------------------- the room
use('ROOM')
WALL = '#3c8f95'; box((8.4, 10, .1), (0, 0, -.05), mat('#c98f58', .5, noise=.1), bev=0)
for i in range(9): box((.02, 10, .01), (-3.8 + i * .95, 0, .003), mat('#8a5a33', .7), bev=0)
box((8.4, .2, 9), (0, 3.5, 4.5), mat(WALL, .85, noise=.05), bev=0); box((8.4, .3, .28), (0, 3.36, .14), mat('#1f4d58', .6), bev=.03)
for x in (-1, 1): box((.2, 10, 9), (x * 4.1, 0, 4.5), mat('#2f757e', .85, noise=.05), bev=0)
# steel door in a hazard-striped frame
for x in (-1, 1): box((.24, .3, 3.1), (x * 1.0, 3.34, 1.55), mat('#ffc53a', .5), bev=.04)
box((2.24, .3, .24), (0, 3.34, 3.12), mat('#ffc53a', .5), bev=.04)
for i in range(9):
    for x in (-1, 1): box((.25, .02, .12), (x * 1.0, 3.18, .2 + i * .34), mat('#23202a', .6), rot=(0, .6 * x, 0), bev=0)
VOID = box((1.78, .05, 3.0), (0, 3.38, 1.5), mat('#fff3c4', .5, 5), bev=0)
DOOR = empty((-.88, 3.3, 0)); box((1.76, .12, 2.98), (.88, 0, 1.5), mat('#97a5b8', .35, metal=.5), DOOR, bev=.04)
for z in (.75, 2.2): box((1.4, .06, .95 if z > 1 else 1.0), (.88, -.07, z), mat('#7b8aa0', .4, metal=.5), DOOR, bev=.04)
for i in range(4): cyl(.03, .5, (.65 + i * .155, -.12, 2.3), '#38404e', DOOR, bev=0)
for x in (.12, 1.64):
    for z in (.2, 1.45, 2.8): ball(.045, (x, -.07, z), mat('#d5dde8', .3, metal=.6), DOOR)
LOCK = empty((1.5, -.13, 1.45), DOOR); box((.36, .14, .32), (0, 0, 0), mat('#ffc53a', .3, .2, metal=.4), LOCK, bev=.04); tube([(-.11, 0, .15), (-.11, 0, .3), (-.06, 0, .37), (.06, 0, .37), (.11, 0, .3), (.11, 0, .15)], .035, mat('#e4e9f0', .25, metal=.7), LOCK); ball((.04, .03, .05), (0, -.075, -.0), '#2b2118', LOCK)
box((1.9, .16, .52), (0, 3.3, 3.62), mat('#16161e', .5), bev=.05); SG = [text('LOCKED', (0, 3.2, 3.62), mat('#ff4a3a', .4, 3), .36, font=FONT, ext=.02), text('OPEN', (0, 3.2, 3.62), mat('#5dff8a', .4, 3), .38, font=FONT, ext=.02)]
DAYS = ['DAY 1', 'DAY 2', 'DAY 19', 'DAY 88', 'DAY 365', 'DAY 730']; box((1.9, .16, .6), (0, 3.3, 4.26), mat('#16161e', .5), bev=.05); DT = {d: text(d, (0, 3.2, 4.26), mat('#ffd92e', .4, 2.2), .42, font=FONT, ext=.02) for d in DAYS}
R = random.Random(2); TAL = []  # scratched tally marks, five to a group
CH_ = mat('#f5f3e6', .8, .35)
for r in range(9):
    for c in range(10):
        x = -3.7 + c * .5 if c < 5 else 1.45 + (c - 5) * .5; z = 3.5 - r * .32; g = []
        for k in range(4): g.append(box((.03, .02, .22), (x + k * .08, 3.385, z + R.uniform(-.015, .015)), CH_, rot=(0, R.uniform(-.12, .12), 0), bev=0))
        g.append(box((.03, .02, .4), (x + .12, 3.38, z), CH_, rot=(0, 1.15, 0), bev=0)); TAL.append(((r, abs(c - 4.5)), g))
TAL = [g for _, g in sorted(TAL, key=lambda q: q[0])]
# table, board, chairs
F0 = set(bpy.data.objects)
box((1.5, 1.3, .08), (0, 0, .74), mat('#7a4a2a', .45, noise=.1), bev=.03); [cyl(.05, .7, (x * .62, y * .5, .35), '#4d2f1c') for x in (-1, 1) for y in (-1, 1)]
TOP = .83; B1 = Board((0, 0, TOP), .128, POS, -pi / 2)
for x in (-1, 1): box((.62, .7, .1), (x * 1.3, 0, .46), mat('#e8584a' if x > 0 else '#3f6fd8', .6), bev=.05); box((.1, .66, 1.0), (x * 1.66, 0, .95), mat('#e8584a' if x > 0 else '#3f6fd8', .6), bev=.05); cyl(.06, .42, (x * 1.3, 0, .22), mat('#9aa2b4', .3, metal=.8))
FURN = [o for o in bpy.data.objects if o not in F0 and o.parent is None]
PLATE = [box((.34, .26, .09), (-2.6 + (i % 3) * .37, 2.5 + .1 * (i % 2), .06 + .1 * (i // 3)), mat(['#ff8a3a', '#f3e6c8', '#ffd05a'][i % 3], .7), rot=(0, 0, .3 * math.sin(i * 7)), bev=.02) for i in range(12)]  # takeaway boxes
MC = magnus(); U = Char(skin='#c98a5e', top='#ff8a2a', legs='#2f3a55', shoe='#f1efe9', eye='#3b2414', nose=1.05, fat=1.02); U.hair = '#2a1a14'; cap_hair(U.head, '#2a1a14')
tufts(U.head, '#2a1a14', [(-.32, -.27, .36, 1.1), (-.17, -.36, .43, 1.2), (0, -.38, .47, 1.25), (.17, -.36, .43, 1.2), (.32, -.27, .36, 1.1), (-.3, -.02, .5, 1.3), (0, -.12, .57, 1.4), (.3, -.02, .5, 1.3), (-.15, .2, .52, 1.3), (.15, .2, .52, 1.3), (0, .38, .25, 1.6)]); brows(U, '#2a1a14', .036)
tube([(-.2, -.2, U.h0 + .52), (-.09, -.29, U.h0 + .44), (.09, -.29, U.h0 + .44), (.2, -.2, U.h0 + .52)], .05, mat('#e0701a', .8), U.body); [tube([(x * .07, -.29, U.h0 + .44), (x * .075, -.32, U.h0 + .24)], .012, '#fff3e0', U.body) for x in (-1, 1)]
def beard(c, col):
    """level 1 = short beard, 2 = long beard and wild hair."""
    m = mat(shade(col, 1.15), .75); L = {1: [], 2: []}; J = c.jaw
    for i in range(11):
        a = lerp(-1.25, 1.25, i / 10); x = .43 * math.sin(a) * (1.02 if J > 1 else 1); z = -.12 - .36 * J * math.cos(a) ** .6 + .0; y = c.surf(x * .97, max(z, -.5)); L[1].append(ball((.1, .085, .1), (x, y + .02, z), m, c.head))
    for x in (-1, 1): L[1].append(ball((.095, .045, .036), (x * .085, c.surf(.08, -.17) - .015, -.185), m, c.head, (0, x * .3, 0)))
    L[2].append(ball((.33, .15, .34), (0, -.33, -.72 * J), m, c.head))
    for i in range(7): x = (i - 3) / 3; L[2].append(ball((.085, .1, .32 - .1 * x * x), (x * .3, -.4 + .12 * x * x, -.78 * J + .14 * x * x), m, c.head, (0, x * .35, 0)))
    for i in range(9): a = lerp(-2.5, 2.5, i / 8) + pi / 2; L[2].append(ball((.13, .13, .17), (.5 * math.cos(a), .06 + .42 * abs(math.sin(a)) * (1 if math.sin(a) > -.2 else 0), -.02 - .28 * (i % 2)), mat(col, .7), c.head)) if math.sin(a) > -.1 else None
    for i in range(7): a = i * 2 * pi / 7; L[2].append(ball((.1, .1, .2), (.3 * math.cos(a), .05 + .26 * math.sin(a), .66), mat(col, .7), c.head, (-.5 * math.sin(a), .5 * math.cos(a), 0)))
    return L
BU, BM = beard(U, '#2a1a14'), beard(MC, '#8a5f3a')
def hairy(L, n):
    for k, v in L.items():
        for o in v: o.hide_render = k > n
SW = [ball((.03, .02, .045), (0, 0, 0), mat('#8fd8ff', .08), c.head) for c in (MC, MC)]
HORSE = piece('N', 'w', None); HORSE.scale = (.001,) * 3
area((-1.8, -3.6, 4.2), (0, 0, 1.2), 260, 1.6, '#ffe8cc'); area((2.8, -2.4, 3.4), (0, 0, 1.2), 150, 1.2, '#cfdcff'); area((0, 1.6, 4.9), (0, 0, 1.2), 150, 1.2, '#ffd9a0'); area((0, .6, 4.8), (0, 3.5, 2.4), 150, 2, '#ffe9c8')
GLOW = area((0, 3.0, 1.8), (0, -2, 1), 320, 1.6, '#fff0b8')
CONF = [(box((.06, .01, .035), (0, 0, -9), mat(['#ffd92e', '#ff4f8b', '#3fd0c0', '#7fa8ff', '#ff8a3a'][i % 5], .6), bev=0), random.Random(i).random(), random.Random(i + 99).random(), random.Random(i + 7).random()) for i in range(90)]

# ---------------------------------------------------------------- big board, bars, pawns, study
use('BIG')
box((30, 30, .1), (0, 0, -.36), mat('#35509c', .85, noise=.05), bev=0); B2 = Board((0, 0, 0), .5, GATES, 0, True); B2.arrow('g4', 'h2')
area((-3.5, -3, 6), (0, 0, 0), 520, 2.2, '#fff0d8'); area((4, 3, 5), (0, 0, 0), 230, 2, '#cfdcff'); area((0, -7, 4.5), (0, 0, 0), 120, 2, '#ffffff')
use('BARS')
box((40, 40, .1), (0, 0, -.05), mat('#33407c', .7), bev=0); box((40, .2, 30), (0, 5, 10), mat('#3b4a93', .9, noise=.05), bev=0)
BU_ = empty((.95, 0, 0)); box((1.3, 1.3, 1), (0, 0, .5), mat('#ff8a2a', .5), BU_, bev=.0); BM_ = empty((-.95, 0, 0)); box((1.3, 1.3, 1), (0, 0, .5), mat('#3f6fd8', .5), BM_, bev=.0)
NU = text('800', (.95, -.67, .5), mat('#ffffff', .4, 1), .5, font=FONT, ext=.02); NM = text('2800', (-.95, -.67, .5), mat('#ffffff', .4, 1), .5, font=FONT, ext=.02)
area((-3, -6, 6), (0, 0, 2), 700, 2.5, '#fff0d8'); area((4, -4, 8), (0, 0, 4), 500, 2.5, '#cfdcff'); area((0, 3, 9), (0, 0, 4), 300, 2, '#ffd9a0')
use('PAWNS')
box((60, 60, .1), (0, 10, -.05), mat('#4d60b8', .8), bev=0); P0 = _piece('P', 'b', None); GOLD = empty((0, 0, 0)); PQ = _piece('P', 'w', GOLD)
for c in PQ.children: c.data = c.data.copy(); c.data.materials[0] = mat('#ffab00', .25, .15)
for i in range(33):
    for j in range(46):
        if (i, j) == (16, 9): GOLD.location = (0, j * .8, 0); continue
        for c in P0.children: o = add(c.data, c.location + V((i - 16) * .8, j * .8, 0), c.rotation_euler, c.scale)
P0.location = (0, -50, 0)
area((-5, -4, 9), (0, 8, 0), 1500, 4, '#fff0d8'); area((8, 14, 10), (0, 8, 0), 1500, 4, '#cfdcff'); area((0, 5, 5), (0, 7.2, 0), 160, .8, '#fff0c0')
use('STUDY')
box((20, 20, .1), (0, 0, -.05), mat('#8a5a3a', .6), bev=0); box((20, .2, 9), (0, 2.4, 4), mat('#6a4fa3', .85, noise=.05), bev=0)
for i, (x, z, w, c) in enumerate(((-1.5, 2.5, .8, '#ff8a3a'), (1.6, 2.7, .7, '#3fd0c0'), (-1.6, 3.6, .6, '#ffd92e'), (1.4, 3.75, .9, '#ff5f7a'))): box((w + .1, .06, .72), (x, 2.27, z), mat('#f7ead2', .5), bev=.02); box((w, .06, .62), (x, 2.24, z), mat(c, .6), bev=.02)
box((2.6, 1.0, .08), (0, -.75, .82), mat('#c98f58', .45, noise=.1), bev=.03); LAP = empty((0, -.62, .87)); box((.72, .46, .035), (0, 0, 0), mat('#c5ccd8', .3, metal=.6), LAP, bev=.015); LID = empty((0, -.23, .02), LAP); box((.72, .03, .48), (0, 0, .24), mat('#c5ccd8', .3, metal=.6), LID, bev=.015); ball((.05, .012, .06), (0, -.018, .26), mat('#ffffff', .4, .8), LID); SCR = area((0, -.75, 1.15), (0, .2, 1.5), 14, .5, '#9fc4ff')
area((-2.4, -3.6, 3.8), (0, 0, 1.2), 260, 1.6, '#ffe8cc'); area((2.8, -2.2, 3.2), (0, 0, 1.2), 140, 1.2, '#cfdcff'); area((0, 1.4, 4.4), (0, 0, 1.3), 120, 1.2, '#ffd9a0')
def tree(o): return [o] + [y for x in o.children for y in tree(x)]
for c, cs in ((U, ('BARS',)), (MC, ('BIG', 'BARS', 'STUDY'))):
    for o in tree(c.root):
        for n in cs: bpy.data.collections[n].objects.link(o)
RESET = freeze()

# ---------------------------------------------------------------- acting
def hand_to(c, w):
    a = c.root.rotation_euler[2]; p = Vector(w) - c.root.location; p = Vector((p.x * math.cos(a) + p.y * math.sin(a), -p.x * math.sin(a) + p.y * math.cos(a), p.z)) - c.body.location; return c.body.rotation_euler.to_matrix().inverted() @ p
def sit(c, t, rz=None, lean=.12, reach=None, **k):
    sg = -1 if c is MC else 1; k.setdefault('head', (0, .12, 0)); x = 1.3 * sg; c.root.location = (x, 0, 0); c.root.rotation_euler = (0, 0, rz if rz is not None else -sg * pi / 2); c.body.rotation_euler = (lean, 0, 0); c.body.location = (0, 0, 0)
    near, far = hand_to(c, (sg * .74, -.42, .84)), hand_to(c, (sg * .74, .42, .84)); H = dict(L=near, R=far) if sg < 0 else dict(L=far, R=near)
    if reach is not None: H['L' if sg < 0 else 'R'] = hand_to(c, reach)
    H.update({q: k.pop(q) for q in ('L', 'R') if q in k}); c.pose(loc=(x, 0, 0), rz=c.root.rotation_euler[2], lean=lean, t=t, sit=True, feet=[(-.16, -.45, 0), (.16, -.45, 0)], L=H['L'], R=H['R'], **k)
SMILE = dict(open=0, wide=.15, smile=1.1); GRIN = dict(open=.55, wide=.17, smile=1.1); FLAT = dict(open=0, wide=.1, smile=-.2); GASP = dict(open=1., wide=.1, smile=-.3); SAD = dict(open=0, wide=.13, smile=-1.2)
def room(day='DAY 1', tally=0, hair=0, hairM=None, open_=0., boxes=0):
    show('ROOM'); SG[0].hide_render = open_ > .05; SG[1].hide_render = open_ <= .05
    for d, o in DT.items(): o.hide_render = d != day
    for i, g in enumerate(TAL):
        for k, o in enumerate(g): o.hide_render = i * 5 + k >= tally
    for i, o in enumerate(PLATE): o.hide_render = i >= boxes
    hairy(BU, hair); hairy(BM, hair if hairM is None else hairM); DOOR.rotation_euler = (0, 0, -1.75 * open_); VOID.hide_render = open_ <= 0; GLOW.hide_render = open_ <= .05; LOCK.hide_render = open_ > 0
    for o in LOCK.children: o.hide_render = open_ > 0
    for d in SW: d.scale = (0, 0, 0)
    HORSE.scale = (.001,) * 3; MC.root.scale = U.root.scale = (1, 1, 1); B1.play(0)
def clear():
    for o in FURN: o.location.z -= 40
def confetti(u):
    for b, x, y, z in CONF: h = 4.2 - (u * (1.1 + .7 * z) + 4 * y) % 4.4; b.location = (lerp(-1.9, 1.9, x) + .1 * math.sin(u * 3 + z * 9), lerp(-1.8, 1.6, z), h); b.rotation_euler = (u * 4 + x * 9, u * 3 + y * 9, z * 6)
def bounce(t, T): return max(0, 1 - abs(t - T - .06) / .22) if t > T else 0
def middle(t, extra=()):
    """A plausible board: a few developed pieces."""
    B1.play(99, [(0, 'wPe', 'e4', None), (0, 'bPe', 'e5', None), (0, 'wNg', 'f3', None), (0, 'bNb', 'c6', None), (0, 'wBf', 'c4', None), (0, 'bBf', 'c5', None), *extra])

def slamdoor(t, u, D, k):
    room(); clear(); T = .22; DOOR.rotation_euler = (0, 0, -1.3 * (1 - ss(t, 0, T))); VOID.hide_render = t > T; GLOW.hide_render = t > T; SHAKE[0] = .05 * bounce(t, T); hit = ss(t, T, T + .1); sit(MC, t, mouth=FLAT)
    for o in [MC.root]: o.location = (0, 0, -30)
    U.pose(loc=(.05, .55, 0), rz=.12, lean=-.05 - .1 * hit, t=t, squash=1 - .06 * bounce(t, T), head=(.1 * math.sin(t * 8), .0, 0), look=(.25 * math.sin(t * 6), .05), lid=0, brow=(1.5, -.9), mouth=GASP, L=(-.42, -.4, 1.5 + .03 * math.sin(t * 22)), R=(.42, -.4, 1.5 - .03 * math.sin(t * 22)), Lr=(2.7, 0, 0), Rr=(2.7, 0, 0))
    look(cam, (lerp(-.25, .1, k), lerp(-2.7, -2.3, k), 1.75), (0, 1.5, 1.95), 27, t=t, dof=(0, .3, 1.6)); SHAKE[0] = 0
def getout(t, u, D, k):
    room(); clear(); MC.root.location = (0, 0, -30); g = math.sin(t * 16) * .04
    U.pose(loc=(1.15, 2.45, 0), rz=-1.75, lean=.12, t=t, head=(.75, -.02, .05), look=(.3 * math.sin(t * 3), .1), lid=.02, brow=(1.3, -.9), mouth=dict(open=.5, wide=.15, smile=-.8), L=(-.1, -.62, 1.3 + g), R=(-.32, -.6, 1.12 - g)); look(cam, (lerp(.1, .3, k), lerp(-1.6, -1.2, k), 1.7), (.6, 2.6, 1.75), 29, t=t, dof=(1.1, 2.1, 1.6))
def beatM(t, u, D, k):
    room(); sit(U, t); U.root.location.z = -30; T = W(0, 'Magnus'); g = back(t, T - .1, T + .2)
    sit(MC, t, .2, lean=.1, head=(-.05, .02, .04), look=(.05, 0), lid=.25, brow=(.4, .8), brow2=(1.1, -.2), mouth=SMILE, L=(-.14, -.52, 1.0), R=(.45, -.45, lerp(1.0, 1.2, g)), Rr=(1.2 * g, 0, 0)); look(cam, (-1.05, lerp(-2.7, -2.15, k), 1.65), (-1.25, 0, 1.42), 34, t=t, dof=(-1.25, -.45, 1.6))
def best(t, u, D, k):
    room(); sit(U, t); U.root.location.z = -30; sit(MC, t, .1, lean=.0, head=(.1 * math.sin(t * 2), -.04, 0), look=(0, .02), lid=.18, brow=(.7, 0), mouth=GRIN, L=(-.18, -.44, 1.0), R=(.18, -.44, 1.0)); look(cam, (lerp(-1.7, -1.1, k), -2.5, 1.5), (-1.28, 0, 1.52), 33, t=t, dof=(-1.28, -.45, 1.6))
def horse(t, u, D, k):
    room(); T = W(1, 'horse') - .1; sit(MC, t, 1.2); b = back(t, T, T + .3); w = V(.93, -.75, lerp(1.0, 1.45, b)); sit(U, t, -.12, lean=.03, head=(-.08, -.02, .08 * math.sin(t * 5)), look=(-.3 * (1 - k) - .05, .0), lid=.03, brow=(1.2, -.3), mouth=GRIN); sit(U, t, -.12, lean=.03, head=(-.08, -.02, .08 * math.sin(t * 5)), look=(-.2, -.05), lid=.03, brow=(1.2, -.3), mouth=GRIN, L=hand_to(U, w + V(.02, .03, -.08)), Lr=(2.8, 0, 0))
    HORSE.location = w; HORSE.scale = (.34,) * 3; HORSE.rotation_euler = (0, .15 * math.sin(t * 9), .9); look(cam, (1.05, lerp(-2.85, -2.5, k), 1.6), (1.18, 0, 1.45), 34, t=t, dof=(1.2, -.5, 1.55))
def game1(t, u, D, k):
    room(); T = W(2, 'one'); L = W(2, 'lose'); hit = ss(t, L - .1, L + .1); q = ss(t, T - .4, T); middle(t); w = B1.world('f7', .0).lerp(V(-.1, -.3, 1.35), 1 - q) + V(0, 0, .22); off = ss(t, T + .2, T + .7)
    e = B1.p['wQd']; p = w - V(0, 0, .2); e.location = (-(p.y) / B1.sq, p.x / B1.sq, (p.z - TOP) / B1.sq + .03)
    if t > T: p = B1.world('f7'); e.location = (-(p.y) / B1.sq, p.x / B1.sq, .03); B1.p['bPf'].scale = (.001,) * 3
    SHAKE[0] = .02 * bounce(t, T); sit(MC, t, 1.2, lean=.3 - .15 * off, reach=w + V(-.5 * off, 0, .05), head=(-.25, .05, 0), look=(.2, -.2), lid=.15, brow=(.5, .8), mouth=SMILE); sit(U, t, -1.05, lean=.12 - .2 * hit, head=(.3, .1 - .1 * hit, 0), look=(-.15, -.5), lid=0 if hit > .5 else .1, brow=(1.4 * hit, -.8 * hit), mouth=GASP if hit > .5 else FLAT); look(cam, (lerp(-.1, .05, k), lerp(-3.9, -3.5, k), 2.0), (.3, 0, 1.4), 28, t=t, dof=(.8, -.2, 1.3)); SHAKE[0] = 0
Y, RD, G = '#ffd92e', '#ff4a3a', '#7fd84a'
def peek(t, mood):
    show('BIG'); hairy(BM, 0); [setattr(d, 'scale', (0, 0, 0)) for d in SW]; m = dict(calm=dict(mouth=SMILE, brow=(.4, .8), lid=.2), happy=dict(mouth=GRIN, brow=(1., -.2), lid=.08))[mood]
    MC.root.scale = (1.75,) * 3; MC.pose(loc=(0, 3.0, -2.45), rz=0, lean=-.1, t=t, head=(.05 * math.sin(t * 1.3), -.5, 0), look=(.12, -.5), L=(-.72, -.42, 1.5), R=(.72, -.42, 1.5), Lr=(-.9, 0, 0), Rr=(-.9, 0, 0), **m)
def gates(t, u, D, k):
    a, b, c, m = W(2, 'Gates') + .1, W(2, 'nine') + .3, W(3, 'h2') + .05, W(3, 'Checkmate')
    marks = [(G, 'g4', t - a)] if t < b else [(RD, 'e5', t - b), (G, 'g4', 1)] if t < c - .4 else [(G, 'h2', t - c), (Y, 'h5', 1)] + ([(RD, 'g1', t - m)] if t > m else [])
    B2.play(t, [(a, 'bNf6', 'g4', 'wPg4'), (b, 'wNf3', 'e5', 'bNe5'), (c, 'bQh5', 'h2', None)], marks); B2.point('g4h2', (t - W(3, 'knight')) / .3 if t > W(3, 'knight') - .05 else 0, 1.15); peek(t, 'happy' if t > c else 'calm'); z = ss(t, c - .6, c + .4); show('BIG'); look(cam, (lerp(-.1, .1, z), -3.8, lerp(9.0, 8.8, z)), (0, -.35, 0), 38, t=t, hand=.006, dof=(0, 0, .2))
def bars(t, u, D, k):
    show('BARS'); hairy(BU, 0); hairy(BM, 0); [setattr(d, 'scale', (0, 0, 0)) for d in SW]; T = W(4, 'two') - .3; a = .1 + 1.0 * ss(t, W(4, 'eight') - .2, W(4, 'eight') + .3); b = .1 + 1.0 * ss(t, W(4, 'eight') - .2, W(4, 'eight') + .3) + 6.2 * ss(t, T, T + .9)
    BU_.scale.z = a; BM_.scale.z = b; NU.location.z = a * .5; NM.location.z = b - .5; up = ss(t, T, T + .9)
    U.pose(loc=(.95, 0, a), rz=lerp(0, .5, up) * 0 - .1, t=t, head=(-.35 * up, -.45 * up, 0), look=(-.3 * up, .5 * up), lid=.02, brow=(lerp(.4, 1.5, up), -.7 * up), mouth=SMILE if up < .3 else GASP)
    MC.pose(loc=(-.95, 0, b), rz=.1, t=t, lean=.05 * up, head=(.15 * up, .3 * up, 0), look=(.25 * up, -.5 * up), lid=.2, brow=(.5, .5), mouth=SMILE, L=(-.36, .05, .75), R=(.36, .05, .75))
    look(cam, (.0, lerp(-6.2, -9.6, up), lerp(2.2, 3.2, up)), (0, 0, lerp(1.75, 5.0, up)), 31, t=t, dof=(0, 0, lerp(1.8, 5, up)))
def pawns(t, u, D, k):
    show('PAWNS'); q = ss(k, .25, 1.); GOLD.location.z = .25 * abs(math.sin(t * 5)); GOLD.rotation_euler.z = t * 2; look(cam, (lerp(.5, -.4, k), lerp(3.6, -2.4, q), lerp(2.0, 5.2, q)), (0, lerp(7.3, 8.6, q), lerp(.6, 0, q)), 34, t=t, dof=(0, 7.2, .6))
def scratch(t, u, D, k):
    n = min(8, int(u / .36)); room('DAY 88', int(lerp(210, 330, ss(k))), 1, boxes=5); clear(); MC.root.location = (0, 0, -30); v = math.sin(u / .36 * 2 * pi)
    U.pose(loc=(2.75, 2.5, 0), rz=-1.95, lean=.05, t=t, head=(.7, .05, .05), look=(-.1, -.05), lid=.3, brow=(-.2, -.9), mouth=SAD, L=(-.42, -.05, .85), R=(-.2, -.72, 1.62 + .1 * v)); look(cam, (lerp(1.2, 1.5, k), lerp(-1.7, -1.2, k), 1.9), (2.15, 2.9, 1.9), 27, t=t, dof=(2.7, 2.2, 1.6))
def lose(n):
    day, tal, h, bx = [('DAY 2', 3, 0, 1), ('DAY 19', 19, 0, 3), ('DAY 88', 88, 1, 5), ('DAY 365', 250, 2, 9)][n]
    def f(t, u, D, k):
        room(day, tal, h, boxes=bx); middle(t); T = u - .0; z = back(u, 0, .22); a = [0, .8, -.6, 0][n]
        sit(MC, t, .95, lean=.05, head=(-.2, .02, 0), look=(.3, -.05), lid=.25, brow=(.5, .4), mouth=SMILE, L=(-.12, -.42, 1.0), R=(.14, -.4, 1.0))
        P = [dict(head=(.2, .05, 0), look=(-.2, -.4), lid=.1, brow=(.3, .9), mouth=FLAT, L=(-.1, -.5, 1.12)), dict(head=(.15 * math.sin(t * 14), .05, 0), look=(0, -.1), lid=.05, brow=(.6, -1.2), mouth=dict(open=.8, wide=.14, smile=-1.), L=(-.44, -.3, 1.72), R=(.44, -.3, 1.72), Lr=(2.6, 0, .4), Rr=(2.6, 0, -.4)),
             dict(head=(0, .5, 0), look=(0, -.4), lid=.6, brow=(.8, -1.3), mouth=SAD, L=(-.2, -.6, 1.02), R=(.2, -.6, 1.02)), dict(head=(.1, -.35, .15), look=(.1, .5), lid=.1, brow=(1.2, -1.2), mouth=dict(open=1., wide=.15, smile=-1.1), L=(-.62, -.35, 1.5), R=(.62, -.35, 1.5), Lr=(2.7, 0, 0), Rr=(2.7, 0, 0))][n]
        sit(U, t, -.75, lean=[.18, .0, .32, -.1][n], **P); look(cam, (lerp(.3, .4, k), lerp(-4.7, -4.4, z), 2.0), (.42, .4, 1.8), 26, t=t, dof=(1.1, -.3, 1.5))
    return f
def learn(t, u, D, k):
    room('DAY 365', 280, 2, boxes=9); middle(t); T = W(8, 'best'); b = B1.world('d4'); h = ss(u, .6, 1.0); sit(MC, t, 1.1, lean=.25, reach=b + V(-.02, -.03, .22 + .05 * math.sin(t * 6)), head=(-.3, .05, 0), look=(.25, -.1), lid=.12, brow=(.8, 0), mouth=dict(open=.3 + .3 * math.sin(t * 13), wide=.14, smile=.7)); sit(U, t, -1.05, lean=.22, head=(.25, .15 + .1 * math.sin(t * 5), 0), look=(-.2, -.5), lid=.05, brow=(.9, .1), mouth=SMILE); look(cam, (lerp(-.25, .25, k), -4.9, 2.2), (0, 0, 1.6), 26, t=t, dof=(0, -.3, 1.35))
def danger(t, u, D, k):
    room('DAY 730', 450, 2, boxes=12); middle(t); sit(MC, t); g = ss(t, W(8, 'actually') - .1, W(8, 'dangerous')); sit(U, t, -.28, lean=lerp(.05, .28, g), head=(-.05, -.12 * g, .0), look=(-.02, .04), lid=.1 + .18 * g, brow=(.1, 1.3 * g), mouth=SMILE if g > .5 else FLAT, L=(-.14, -.52, 1.0), R=(.14, -.52, 1.0), Lr=(0, 0, 0)); look(cam, (1.0, lerp(-3.0, -2.25, k), 1.65), (1.2, -.1, 1.4), 32, t=t, dof=(1.2, -.55, 1.5))
def notice(t, u, D, k):
    room('DAY 730', 450, 2, boxes=12); middle(t); sit(MC, t); g = ss(u, .35, .7); sit(U, t, -.55, lean=.15 * (1 - g), head=(-.35 * g, .15 * (1 - g), 0), look=(-.45 * g, -.45 * (1 - g)), lid=(.25, .02 + .2 * g), brow=(.2, .5), brow2=(1.3 * g, -.3), mouth=FLAT); look(cam, (.75, lerp(-2.7, -2.4, k), 1.65), (1.2, 0, 1.45), 33, t=t, dof=(1.2, -.45, 1.55))
def Mlocked(t, u, D, k):
    room('DAY 730', 450, 2, boxes=12); middle(t); sit(U, t); U.root.location.z = -30; T = W(9, 'locked'); sit(MC, t, .12, lean=.08, head=(.05 * math.sin(t * 3), .05, .06), look=(.03, .0), lid=(.3, .1), brow=(.6, -1.1), mouth=dict(open=0, wide=.12, smile=-.7), L=(-.18, -.46, .98), R=(.18, -.46, .98)); look(cam, (-1.0, lerp(-3.4, -2.4, ss(k)), 1.7), (-1.22, 0, 1.45), 31, t=t, dof=(-1.25, -.45, 1.5))
def atdoor(t, u, D, k):
    room('DAY 730', 450, 2, boxes=12); middle(t); sit(U, t, look=(-.1, -.5)); g = ss(u, .15, .5); sit(MC, t, .5, lean=.05, head=(.62 * g, -.06 * g, 0), look=(.45 * g, .1), lid=.05, brow=(1. * g, -.6), mouth=FLAT); look(cam, (lerp(-1.9, -1.8, k), -2.5, 1.7), (-.65, 1.2, 1.75), 25, t=t, dof=(-1.2, -.3, 1.5))
def atyou(t, u, D, k):
    room('DAY 730', 450, 2, boxes=12); middle(t); sit(U, t); U.root.location.z = -30; g = ss(u, .1, .4); sit(MC, t, .45, lean=.1, head=(lerp(.8, .25, g), .0, 0), look=(lerp(.3, .2, g), 0), lid=lerp(.05, .32, g), brow=(.3, .9 * g), brow2=(1.2 * g, -.2), mouth=SMILE if g > .6 else FLAT); look(cam, (-.5, lerp(-2.75, -2.45, k), 1.65), (-1.0, 0, 1.45), 32, t=t, dof=(-1.15, -.45, 1.55))
def resign(t, u, D, k):
    room('DAY 730', 450, 2, boxes=12); T = W(10, 'plays') + .55; X = W(10, 'resigns') + .05; B1.play(t, [(T, 'wPe', 'e4', None)]); sq = B1.world('e2').lerp(B1.world('e4'), ss(t, T - .38, T)); kg = B1.world('e1')
    a, b, c = ss(t, T - .8, T - .45), ss(t, T + .1, X - .8), ss(t, X + .2, X + .7); p = V(-.7, -.4, .95).lerp(sq + V(0, 0, .25), a).lerp(kg + V(-.12, 0, .3), b).lerp(V(-.75, -.5, 1.3), c); f = ss(t, X, X + .2); e = B1.p['wKe']; m = ss(t, X - .75, X - .1)  # he picks up his king, sets it down in the middle and tips it over
    e.location = (lerp(.5, -.3, m), lerp(-3.5, -.4, m), .03 + 1.6 * math.sin(pi * m) + .3 * f); e.rotation_euler = (-1.5 * f, 0, .45 * f); kw = B1.root.location + V(e.location.y, -e.location.x, e.location.z) * B1.sq; p = p.lerp(kw + V(-.05, 0, .26), ss(t, X - .9, X - .75) * (1 - c))
    sit(MC, t, 1.0, lean=.28 - .2 * c, reach=p, head=(-.3 + .1 * c, .1 - .1 * c, 0), look=(.2, -.45 + .5 * c), lid=.15, brow=(.6, .2), mouth=GRIN if t > X else SMILE); sit(U, t, -.95, lean=.15 - .15 * f, head=(.25, .1, 0), look=(-.2, -.5), lid=.0 if f > .5 else .12, brow=(.4 + 1.1 * f, -.5 * f), mouth=GASP if f > .5 else FLAT); look(cam, (lerp(.1, -.1, k), lerp(-4.3, -3.5, ss(k)), 2.5), (0, 0, 1.3), 27, t=t, dof=(-.3, -.1, 1.))
def topple(t, u, D, k):
    X = W(10, 'resigns') + .05; resign(t, u, D, k); look(cam, (lerp(.95, .85, k), lerp(-1.75, -1.55, k), 1.75), (-.58, 0, 1.17), 29, t=t, hand=.005, dof=(-.05, -.1, .95))
def study(t, u, D, k):
    show('STUDY'); hairy(BM, 0); [setattr(d, 'scale', (0, 0, 0)) for d in SW]; MC.root.scale = (1, 1, 1); C = E(11) - .5; T = W(11, 'one'); g = ss(t, C - .35, C); LID.rotation_euler = (lerp(-.25, 0, 1) * (1 - g) + 0, 0, 0); LID.rotation_euler = (lerp(.3, -1.52, g), 0, 0); SCR.hide_render = g > .6; ck = ss(t, T - .1, T + .05) - ss(t, T + .1, T + .25)
    hd = V(.12, -.85, .98).lerp(V(.0, -.84, lerp(1.42, 1.0, g)), ss(t, C - .75, C - .4)); MC.pose(loc=(0, 0, .12), rz=0, lean=.1, t=t, head=(0, .1 - .1 * g, 0), look=(0, -.35 * (1 - g)), lid=.15 + .1 * g, brow=(.4, .6), brow2=(.4 + .8 * g, .3), mouth=SMILE if g > .5 else FLAT, L=(-.3, -.62, .82), R=(hd.x, -.62, hd.z - .12 - .05 * ck)); look(cam, (lerp(-.35, .3, k), lerp(-3.5, -3.0, k), 1.85), (0, 0, 1.55), 32, t=t, dof=(0, -.5, 1.55))
def opened(t, u, D, k):
    o = back(u, .05, .8) if u > .05 else .01; room('DAY 730', 450, 2, open_=max(.01, o), boxes=12); middle(t); sit(MC, t, .7, head=(1.1, -.05, 0), look=(.2, .1), brow=(1.2, -.4), mouth=GRIN, lid=.05); sit(U, t, -.7, head=(-1.1, -.05, 0), look=(-.2, .1), brow=(1.4, -.6), mouth=GASP, lid=0); look(cam, (0, lerp(-5.0, -4.3, k), 2.1), (0, 1.5, 1.9), 25, t=t, dof=(0, 2, 1.6))
def free(t, u, D, k):
    room('DAY 730', 450, 2, open_=1., boxes=12); clear(); confetti(u + 1); j = abs(math.sin(t * 7)); sit(MC, t); MC.root.location = (0, 0, -30); w = .25 * math.sin(t * 7); U.pose(loc=(0, 1.0 - .7 * k, .22 * j), rz=0, t=t, squash=.96 + .06 * j, head=(.1 * math.sin(t * 7), -.12, .08 * math.sin(t * 7)), look=(0, .05), lid=.04, brow=(1.2, -.3), mouth=dict(open=1., wide=.19, smile=1.1), L=(-.86, -.2, 1.5 + .16 * j), R=(.86, -.2, 1.5 + .16 * j), Lr=(0, w, 0), Rr=(0, w, 0)); look(cam, (.15, lerp(-3.4, -3.0, k), 1.55), (0, 1, 1.72), 26, t=t, dof=(0, .2, 1.6))
def outro(t, u, D, k):
    room('DAY 730', 450, 2, open_=1., boxes=12); clear(); confetti(u + 3); p = .5 + .5 * math.sin(t * 6); q = .5 + .5 * math.sin(t * 6 + 2)
    MC.pose(loc=(-.52, .4, 0), rz=.12, t=t, head=(-.05, 0, .07 * math.sin(t * 4)), look=(.02, .02), lid=.12, brow=(.8, 0), mouth=SMILE, L=(-.5, -.3, 1.45 + .07 * q), Lr=(2.7, 0, 0)); U.pose(loc=(.52, .4, 0), rz=-.12, t=t, head=(.05, 0, -.07 * math.sin(t * 4)), look=(-.02, .02), lid=.06, brow=(1., -.2), mouth=dict(open=.25 + .45 * p, wide=.16, smile=1.), R=(.45, -.5, 1.4 + .05 * p), Rr=(1.6, 0, 0)); look(cam, (lerp(.12, -.1, k), lerp(-3.3, -2.8, k), 1.75), (0, .8, 1.72), 26, t=t, dof=(0, -.05, 1.55))
CUT = [(0, slamdoor), (W(0, 'and') - .08, getout), (W(0, 'beat') - .08, beatM), (A(1), best), (W(1, "You've") - .08, horse), (A(2), game1), (W(2, 'Bill') - .1, gates), (A(4), bars), (A(5), pawns), (A(6), scratch),
       (A(7), lose(0)), (W(7, 'And', 0) - .04, lose(1)), (W(7, 'And', 1) - .04, lose(2)), (W(7, 'And', 2) - .04, lose(3)), (A(8), learn), (W(8, 'By') - .08, danger), (A(9), notice), (W(9, 'Magnus') - .1, Mlocked), (A(10), atdoor), (W(10, 'He', 1) - .06, atyou), (W(10, 'He', 2) - .06, resign), (W(10, 'And') - .05, topple), (A(11), study), (A(12), opened), (W(12, 'You') - .08, free), (A(13), outro)]
END = E(13)
def frame(f):
    RESET(); t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = [c[0] for c in CUT] + [END]
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .6) * FPS) for a, b in zip(pts, pts[1:])]
    if m == 'h': fs = [0, 4] + list(fs)
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
