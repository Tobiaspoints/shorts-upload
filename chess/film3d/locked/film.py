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
# You (White) sit at the bottom. Positions and mates checked with python-chess.
def fen(rows):
    d = {}
    for r_, row in enumerate(rows.split('/')):
        x = 0
        for ch in row:
            if ch.isdigit(): x += int(ch); continue
            q = 'abcdefgh'[x] + str(8 - r_); d[('w' if ch.isupper() else 'b') + ch.upper() + q] = q; x += 1
    return d
WIN = fen('r4r1k/pp4pp/2p4N/q7/2Q5/8/PP3PPP/3R2K1'); HIS = fen('3r2k1/pp3ppp/8/2q5/Q7/2P4n/PP4PP/R4R1K')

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
DAYS = ['DAY 1', 'DAY 2', 'DAY 14', 'DAY 90', 'DAY 365', 'DAY 730', 'DAY 1,041']; box((2.0, .16, .6), (0, 3.3, 4.26), mat('#16161e', .5), bev=.05); DT = {d: text(d, (0, 3.2, 4.26), mat('#ffd92e', .4, 2.2), .42 if len(d) < 10 else .34, font=FONT, ext=.02) for d in DAYS}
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
TOP = .83; B1 = Board((0, 0, TOP), .128, POS, pi / 2)
for x in (-1, 1): box((.62, .7, .1), (x * 1.3, 0, .46), mat('#e8584a' if x > 0 else '#3f6fd8', .6), bev=.05); box((.1, .66, 1.0), (x * 1.66, 0, .95), mat('#e8584a' if x > 0 else '#3f6fd8', .6), bev=.05); cyl(.06, .42, (x * 1.3, 0, .22), mat('#9aa2b4', .3, metal=.8))
FURN = [o for o in bpy.data.objects if o not in F0 and o.parent is None]
PLATE = [box((.34, .26, .09), (-2.6 + (i % 3) * .37, 2.5 + .1 * (i % 2), .06 + .1 * (i // 3)), mat(['#ff8a3a', '#f3e6c8', '#ffd05a'][i % 3], .7), rot=(0, 0, .3 * math.sin(i * 7)), bev=.02) for i in range(12)]  # takeaway boxes
BOOKS = [box((.5, .36, .09), (2.75 + .05 * math.sin(i * 5), 2.3 + .04 * math.cos(i * 3), .06 + .092 * i), mat(['#ff5f7a', '#ffd92e', '#3f6fd8', '#f7ead2', '#7fd84a'][i % 5], .7), rot=(0, 0, .35 * math.sin(i * 4)), bev=.02) for i in range(14)]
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
HORSE = piece('N', 'w', None); HORSE.scale = (.001,) * 3; QW = _piece('Q', 'b', None); QW.scale = (.001,) * 3
area((-1.8, -3.6, 4.2), (0, 0, 1.2), 260, 1.6, '#ffe8cc'); area((2.8, -2.4, 3.4), (0, 0, 1.2), 150, 1.2, '#cfdcff'); area((0, 1.6, 4.9), (0, 0, 1.2), 150, 1.2, '#ffd9a0'); area((0, .6, 4.8), (0, 3.5, 2.4), 150, 2, '#ffe9c8')
GLOW = area((0, 3.0, 1.8), (0, -2, 1), 320, 1.6, '#fff0b8')
ORB = []
for i, (k_, c_) in enumerate(zip('NQPRKBPN', 'wbwbwbbw')): o = piece(k_, c_, None); o.scale = (.001,) * 3; ORB.append(o)
LAMPS = [o for o in bpy.data.collections['ROOM'].objects if o.type == 'LIGHT' and o is not GLOW]
MOON = area((2.6, -1.6, 3.6), (0, 0, .9), 95, .8, '#6f9bff'); MOON.hide_render = True
CONF = [(box((.06, .01, .035), (0, 0, -9), mat(['#ffd92e', '#ff4f8b', '#3fd0c0', '#7fa8ff', '#ff8a3a'][i % 5], .6), bev=0), random.Random(i).random(), random.Random(i + 99).random(), random.Random(i + 7).random()) for i in range(90)]

# ---------------------------------------------------------------- big board, bars, pawns, study
BD = {}
for name, pos in (('B_START', POS), ('B_HIS', HIS), ('B_WIN', WIN)):
    use(name); box((30, 30, .1), (0, 0, -.36), mat('#35509c', .85, noise=.05), bev=0); BD[name] = Board((0, 0, 0), .5, pos, 0, True)
    area((-3.5, -3, 6), (0, 0, 0), 520, 2.2, '#fff0d8'); area((4, 3, 5), (0, 0, 0), 230, 2, '#cfdcff'); area((0, -7, 4.5), (0, 0, 0), 120, 2, '#ffffff')
BD['B_WIN'].arrow('f7', 'h8'); use('B_HIS'); BD['B_HIS'].arrow('f2', 'h1')
def tree(o): return [o] + [y for x in o.children for y in tree(x)]
for c, cs in ((MC, tuple(BD)),):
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
def room(day='DAY 1', tally=0, hair=0, hairM=None, open_=0., boxes=0, books=0):
    show('ROOM'); SG[0].hide_render = open_ > .05; SG[1].hide_render = open_ <= .05
    for d, o in DT.items(): o.hide_render = d != day
    for i, g in enumerate(TAL):
        for k, o in enumerate(g): o.hide_render = i * 5 + k >= tally
    for i, o in enumerate(BOOKS): o.hide_render = i >= books
    for i, o in enumerate(PLATE): o.hide_render = i >= boxes
    hairy(BU, hair); hairy(BM, hair if hairM is None else hairM); DOOR.rotation_euler = (0, 0, -1.75 * open_); VOID.hide_render = open_ <= 0; GLOW.hide_render = open_ <= .05; LOCK.hide_render = open_ > 0
    for o in LOCK.children: o.hide_render = open_ > 0
    for d in SW: d.scale = (0, 0, 0)
    for o in ORB: o.scale = (.001,) * 3
    MOON.hide_render = True
    HORSE.scale = QW.scale = (.001,) * 3; MC.root.scale = U.root.scale = (1, 1, 1); B1.play(0)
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
def horse(t, u, D, k):
    a_ = [t - u]
    room(); T = a_[0] - .05; sit(MC, t, 1.2); b = back(t, T, T + .3); w = V(.93, -.75, lerp(1.0, 1.45, b)); sit(U, t, -.12, lean=.03, head=(-.08, -.02, .08 * math.sin(t * 5)), look=(-.3 * (1 - k) - .05, .0), lid=.03, brow=(1.2, -.3), mouth=GRIN); sit(U, t, -.12, lean=.03, head=(-.08, -.02, .08 * math.sin(t * 5)), look=(-.2, -.05), lid=.03, brow=(1.2, -.3), mouth=GRIN, L=hand_to(U, w + V(.02, .03, -.08)), Lr=(2.8, 0, 0))
    HORSE.location = w; HORSE.scale = (.34,) * 3; HORSE.rotation_euler = (0, .15 * math.sin(t * 9), .9); look(cam, (1.05, lerp(-2.85, -2.5, k), 1.6), (1.18, 0, 1.45), 34, t=t, dof=(1.2, -.5, 1.55))
Y, RD, G = '#ffd92e', '#ff4a3a', '#7fd84a'
def peek(t, mood, bd, lv=0):
    show(bd); hairy(BM, lv); [setattr(d, 'scale', (0, 0, 0)) for d in SW]; m = dict(calm=dict(mouth=SMILE, brow=(.4, .8), lid=.2), happy=dict(mouth=GRIN, brow=(1., -.2), lid=.08), worry=dict(mouth=SAD, brow=(.8, -1.1), lid=.05), gasp=dict(mouth=GASP, brow=(1.4, -.9), lid=0.))[mood]
    MC.root.scale = (1.75,) * 3; MC.pose(loc=(0, 3.0, -2.45), rz=0, lean=-.1, t=t, head=(.05 * math.sin(t * 1.3), -.5, 0), look=(.1, -.5), L=(-.72, -.42, 1.5), R=(.72, -.42, 1.5), Lr=(-.9, 0, 0), Rr=(-.9, 0, 0), **m)
def top(t, k, z=1.): look(cam, (lerp(-.1, .1, k), -3.8 * z, 8.95 * z), (0, -.35, 0), 38, t=t, hand=.006, dof=(0, 0, .2))
G1 = [('wPe', 'e4', None), ('bPe', 'e5', None), ('wPh', 'h3', None), ('bBf', 'c5', None), ('wPa', 'a3', None), ('bQd', 'h4', None), ('wNb', 'c3', None)]
def b_game1(t, u, D, k):
    b = BD['B_START']; X = W(1, 'takes') + .1; C = W(1, 'Checkmate'); t0 = t - u; dt = (X - .45 - t0) / len(G1); b.play(t, [(t0 + (i + 1) * dt, *m) for i, m in enumerate(G1)] + [(X, 'bQd', 'f2', 'wPf')], ([(G, 'f2', t - X)] + ([(RD, 'e1', t - C)] if t > C else [])) if t > X - .4 else []); peek(t, 'happy' if t > X else 'calm', 'B_START'); top(t, k)
def b_ital(t, u, D, k):
    b = BD['B_START']; t0 = t - u; M_ = [('wPe', 'e4', None), ('bPe', 'e5', None), ('wNg', 'f3', None), ('bNb', 'c6', None), ('wBf', 'c4', None)]; dt = min(.42, (D - .35) / 5); T = t0 + 5 * dt; b.play(t, [(t0 + (i + 1) * dt, *m) for i, m in enumerate(M_)], [(Y, 'c4', t - T)] if t > T - .1 else []); peek(t, 'calm', 'B_START', 0); top(t, k)
def b_his(t, u, D, k):
    a, b_, c, m = W(5, 'free') - .1, W(5, 'take') + .05, W(6, 'knight') + .25, W(6, 'checkmates'); b = BD['B_HIS']
    marks = [] if t < a - .3 else [(Y, 'g1', t - a)] if t < c - .3 else [(G, 'f2', t - c), (RD, 'h1', t - m)] + ([(Y, q, t - W(6, 'own') - .12 * i) for i, q in enumerate(('g1', 'g2', 'h2'))] if t > W(6, 'own') else [])
    b.play(t, [(a, 'bQc5', 'g1', None), (b_, 'wRf1', 'g1', 'bQg1'.replace('bQg1', 'bQc5')), (c, 'bNh3', 'f2', None)], marks); b.point('f2h1', (t - m) / .25 if t > m else 0, 1.1); peek(t, 'happy' if t > c else 'calm', 'B_HIS', 1); top(t, k)
def b_see(t, u, D, k): BD['B_WIN'].play(t); peek(t, 'worry' if t < E(12) - .6 else 'worry', 'B_WIN', 2); top(t, k)
def b_sac(t, u, D, k):
    X, Z = W(13, 'queen'), W(13, 'take') + .05; BD['B_WIN'].play(t, [(X, 'wQc4', 'g8', None), (Z, 'bRf8', 'g8', 'wQc4')], [(G, 'g8', t - X)] if t < Z else [(RD, 'g8', 1)]); peek(t, 'worry', 'B_WIN', 2); top(t, k)
def b_mate(t, u, D, k):
    X, C = W(14, 'f7') + .1, W(14, 'Checkmate'); b = BD['B_WIN']; b.play(t, [(-2, 'wQc4', 'g8', None), (-1, 'bRf8', 'g8', 'wQc4'), (X, 'wNh6', 'f7', None)], [(G, 'f7', t - X)] + ([(RD, 'h8', t - C)] if t > C else [])); b.point('f7h8', (t - C) / .25 if t > C else 0, 1.1); peek(t, 'gasp' if t > X else 'worry', 'B_WIN', 2); SHAKE[0] = .03 * bounce(t, C); top(t, k); SHAKE[0] = 0

GM = {1: ('DAY 1', 0, 0, 0, 0), 2: ('DAY 2', 1, 0, 1, 1), 14: ('DAY 14', 13, 0, 3, 3), 90: ('DAY 90', 89, 1, 5, 5), 365: ('DAY 365', 280, 1, 8, 9), 730: ('DAY 730', 400, 2, 11, 12), 1041: ('DAY 1,041', 450, 2, 12, 14)}  # sign, tally marks, hair, takeaway boxes, chess books
def night(k=.17):
    for o in LAMPS: o.data.energy *= k
    MOON.hide_render = False
def rm(n, **k): d, ta, h, bx, bk = GM[n]; room(d, ta, h, boxes=bx, books=bk, **k); middle(0)
def two(t, k, x=.0, push=0.): look(cam, (lerp(x - .15, x + .15, k), lerp(-4.9, -4.6, k) + push, 2.05), (x, .3, 1.75), 26, t=t, dof=(x, -.2, 1.4))
def duo(n, m, y, x=0., push=0.):
    """Both players at the table: m and y are pose dicts (or functions of t, u, D)."""
    def f(t, u, D, k):
        rm(n); g = lambda q: q(t, u, D) if callable(q) else q; sit(MC, t, **{**dict(rz=.95, head=(-.2, .02, 0), look=(.3, -.05), lid=.22, brow=(.5, .4), mouth=SMILE), **g(m)}); sit(U, t, **{**dict(rz=-.9, head=(.2, .05, 0), look=(-.2, -.4), lid=.1, brow=(.3, .4), mouth=FLAT), **g(y)}); two(t, k, x, push)
    return f
def grab(t, T): return ss(t, T - .35, T)
SHOCK = dict(rz=-.6, lean=-.05, look=(-.1, -.3), lid=0, brow=(1.4, -.9), mouth=GASP, L=(-.4, -.4, 1.45), R=(.4, -.4, 1.45), Lr=(2.7, 0, 0), Rr=(2.7, 0, 0))
def shock1(t, u, D, k):
    rm(1); sit(MC, t); sit(U, t, **{**SHOCK, 'rz': -.3, 'head': (0, 0, .06 * math.sin(t * 9))}); look(cam, (.95, lerp(-2.8, -2.3, k), 1.7), (1.2, 0, 1.5), 34, t=t, dof=(1.2, -.45, 1.55))
def smug10(t, u, D): return dict(rz=-.6, lean=.0, head=(.05, -.06, .08), look=(-.25, .0), lid=.3, brow=(.4, .5), brow2=(1.2, -.2), mouth=SMILE, L=(-.16, -.42, 1.02), R=(.16, -.42, 1.0))
def m10(t, u, D): g = ss(u, .1, .4); return dict(rz=1.1, lean=.28, reach=B1.world('e3') + V(0, 0, .35 - .12 * g), mouth=GRIN, head=(-.3, .05, 0))
def u10(t, u, D): return SHOCK if u > .5 else smug10(t, u, D)
def last20(t, u, D): p = abs(math.sin(t * 8)); return dict(rz=-.6, lean=.0, head=(.05, -.08, .08 * math.sin(t * 8)), look=(-.05, .05), lid=.05, brow=(1.1, -.2), mouth=GRIN, L=(-.5, -.3, 1.55 + .12 * p), R=(.5, -.3, 1.55 + .12 * p), Lr=(2.7, 0, 0), Rr=(2.7, 0, 0))
def know(t, u, D): return dict(rz=-1.0, lean=.2, reach=B1.world('e4') + V(.05, 0, .25 + .06 * math.sin(t * 9)), head=(.25, .05, 0), look=(-.2, -.3), lid=.12, brow=(.5, .4), mouth=SMILE)
DOWN = dict(rz=-.7, lean=.3, head=(0, .5, 0), look=(0, -.4), lid=.6, brow=(.8, -1.3), mouth=SAD, L=(-.2, -.6, 1.02), R=(.2, -.6, 1.02))
HEAD = lambda t, u, D: dict(rz=-.65, lean=.0, head=(.18 * math.sin(t * 14), -.05, 0), look=(0, .1), lid=.05, brow=(.8, -1.3), mouth=dict(open=1., wide=.15, smile=-1.), L=(-.44, -.3, 1.72), R=(.44, -.3, 1.72), Lr=(2.6, 0, .4), Rr=(2.6, 0, -.4))
def focus(n, sweat=False):
    def f(t, u, D, k):
        rm(n); sit(MC, t); g = ss(k, .1, .6); sit(U, t, -.28, lean=lerp(.05, .25, g), head=(-.05, -.1 * g, .0), look=(-.02, .02), lid=.1 + .16 * g, brow=(.1, 1.3 * g), mouth=SMILE if g > .5 else FLAT, L=(-.14, -.52, 1.0), R=(.14, -.52, 1.0)); look(cam, (1.0, lerp(-3.1, -2.4, k), 1.65), (1.2, -.1, 1.42), 32, t=t, dof=(1.2, -.55, 1.5))
    return f
def draw_m(t, u, D): return dict(rz=.8, lean=-.05, head=(-.05, 0, 0), look=(.3, .0), lid=0, brow=(1.4, -.6), mouth=GASP)
def draw_u(t, u, D): p = abs(math.sin(t * 9)); return dict(rz=-.6, lean=0, head=(0, -.12, .08 * math.sin(t * 9)), look=(0, .05), lid=.03, brow=(1.2, -.3), mouth=dict(open=1., wide=.18, smile=1.1), L=(-.8, -.3, 1.4 + .16 * p), R=(.8, -.3, 1.4 + .16 * p))
def worried(t, u, D, k):
    rm(365); sit(U, t); sit(MC, t, .15, lean=.12, head=(.04 * math.sin(t * 7), .06, 0), look=(.3 * math.sin(t * 5), -.05), lid=.03, brow=(1.0, -1.1), mouth=dict(open=0, wide=.1, smile=-1.), L=(-.16, -.5, 1.0), R=(.16, -.5, 1.0))
    for i, d in enumerate(SW): v = (t * .8 + i * .5) % 1; z = lerp(.3, -.1, v); x = (-.33, .33)[i]; d.scale = (.035, .022, .052); d.location = (x, MC.surf(x, z) - .02, z)
    look(cam, (-1.0, lerp(-3.1, -2.4, k), 1.7), (-1.22, 0, 1.47), 32, t=t, dof=(-1.25, -.45, 1.5))
def scratch(t, u, D, k):
    rm(1041); clear(); n = 447 + int(u / .5); [setattr(o, 'hide_render', i * 5 + j >= n) for i, g in enumerate(TAL) for j, o in enumerate(g)]; MC.root.location = (0, 0, -30); v = math.sin(u / .4 * 2 * pi)
    U.pose(loc=(2.75, 2.5, 0), rz=-1.95, lean=.05, t=t, head=(.7, .05, .05), look=(-.1, -.05), lid=.25, brow=(-.2, -.9), mouth=SAD, L=(-.42, -.05, .85), R=(-.2, -.72, 1.45 + .1 * v)); look(cam, (lerp(1.2, 1.5, k), lerp(-1.7, -1.2, k), 1.9), (2.15, 2.9, 1.9), 27, t=t, dof=(2.7, 2.2, 1.6))
def slip(t, u, D, k):
    rm(1041); sit(MC, t); g = ss(t, W(11, 'seen') - .15, W(11, 'seen') + .1); sit(U, t, -.4, lean=lerp(.22, .1, g), head=(.0, lerp(.15, 0, g), 0), look=(-.15, lerp(-.5, -.2, g)), lid=lerp(.25, 0, g), brow=(lerp(.1, 1.5, g), lerp(.9, -.5, g)), mouth=dict(open=.45, wide=.12, smile=.6) if g > .5 else FLAT); look(cam, (.85, lerp(-2.9, -2.35, k), 1.65), (1.2, 0, 1.47), 33, t=t, dof=(1.2, -.45, 1.55))
def Mgasp(t, u, D, k):
    rm(1041); sit(U, t); U.root.location.z = -30; sit(MC, t, .15, lean=-.03, head=(0, 0, .06 * math.sin(t * 10)), look=(.1, -.25), lid=0, brow=(1.5, -.9), mouth=GASP, L=(-.42, -.4, 1.42), R=(.42, -.4, 1.42), Lr=(2.7, 0, 0), Rr=(2.7, 0, 0)); look(cam, (-1.05, lerp(-2.9, -2.45, k), 1.65), (-1.25, 0, 1.5), 32, t=t, dof=(-1.25, -.45, 1.55))
def opened(t, u, D, k):
    o = back(u, .05, .8) if u > .05 else .01; rm(1041, open_=max(.01, o)); sit(MC, t, .7, head=(1.1, -.05, 0), look=(.2, .1), brow=(1.2, -.4), mouth=GRIN, lid=.05); sit(U, t, -.7, head=(-1.1, -.05, 0), look=(-.2, .1), brow=(1.4, -.6), mouth=GASP, lid=0); look(cam, (0, lerp(-5.0, -4.3, k), 2.1), (0, 1.5, 1.9), 25, t=t, dof=(0, 2, 1.6))
def free(t, u, D, k):
    rm(1041, open_=1.); clear(); confetti(u + 1); j = abs(math.sin(t * 7)); sit(MC, t); MC.root.location = (0, 0, -30); U.pose(loc=(0, 1.0 - .7 * k, .22 * j), rz=0, t=t, squash=.96 + .06 * j, head=(.1 * math.sin(t * 7), -.12, .08 * math.sin(t * 7)), look=(0, .05), lid=.04, brow=(1.2, -.3), mouth=dict(open=1., wide=.19, smile=1.1), L=(-.86, -.2, 1.5 + .16 * j), R=(.86, -.2, 1.5 + .16 * j)); look(cam, (.15, lerp(-3.4, -3.0, k), 1.55), (0, 1, 1.72), 26, t=t, dof=(0, .2, 1.6))
def outro(t, u, D, k):
    rm(1041, open_=1.); clear(); confetti(u + 3); p = .5 + .5 * math.sin(t * 6)
    MC.pose(loc=(-.52, .4, 0), rz=.12, t=t, head=(.12, .12, .05 * math.sin(t * 2)), look=(.15, .02), lid=.2, brow=(.7, -.2), mouth=SMILE); U.pose(loc=(.52, .4, 0), rz=-.12, t=t, head=(.05, 0, -.07 * math.sin(t * 4)), look=(-.02, .02), lid=.06, brow=(1., -.2), mouth=dict(open=.25 + .45 * p, wide=.16, smile=1.), R=(.45, -.5, 1.4 + .05 * p), Rr=(1.6, 0, 0)); look(cam, (lerp(.12, -.1, k), lerp(-3.3, -2.8, k), 1.75), (0, .8, 1.72), 26, t=t, dof=(0, -.05, 1.55))
def again(t, u, D, k):
    rm(1); i = int(u / .55); v = u / .55 - i; h = abs(math.sin(pi * v)); sit(MC, t, .95, head=(-.2, .02, 0), look=(.3, -.05), lid=.22, brow=(.5, .4), mouth=SMILE); sit(U, t, -.95, lean=.24, reach=B1.world('abcdefgh'[(i * 3) % 8] + '2') + V(0, 0, .16 + .3 * h), head=(.2, .15, 0), look=(-.15, -.5), lid=.2, brow=(.3, -.6), mouth=FLAT); two(t, k, .3)
def losses(t, u, D, k): rm(1); sit(MC, t, .95, head=(-.2, .02, 0), look=(.3, -.05), lid=.22, brow=(.5, .4), mouth=GRIN); sit(U, t, **DOWN); two(t, k, .3, 1.2 * k)
def getq(t, u, D, k):
    rm(90); T = W(5, 'gives'); g = ss(t, T - .3, T + .2); h = V(-.5, -.45, 1.05).lerp(V(-.02, -.5, 1.42), g); sit(U, t, -.65, look=(-.3, .0), lid=lerp(.15, 0, g), brow=(1.3 * g, -.4 * g), mouth=dict(open=.7 * g + .01, wide=.13, smile=.5), head=(.1, 0, 0)); sit(MC, t, .8, lean=.12); sit(MC, t, .8, lean=.12, reach=h + V(-.06, .0, -.06), head=(-.1, 0, .05), look=(.25, .02), lid=.2, brow=(.5, .5), brow2=(1.1, -.2), mouth=GRIN, Rr=(0, 0, 0), Lr=(2.6, 0, 0))
    QW.location = h; QW.scale = (.3,) * 3; QW.rotation_euler = (0, .12 * math.sin(t * 8), 0); two(t, k, .1, .9 * ss(k))
def shock90(t, u, D, k): rm(90); sit(MC, t); sit(U, t, **{**SHOCK, 'rz': -.3, 'head': (0, 0, .06 * math.sin(t * 9))}); look(cam, (.95, lerp(-2.8, -2.4, k), 1.7), (1.2, 0, 1.5), 34, t=t, dof=(1.2, -.45, 1.55))
def sleepless(t, u, D, k):
    rm(90); night(); sit(MC, t, .8, lean=.5, head=(-.1, .45, .2), lid=1., brow=(.3, 0), mouth=dict(open=.22 + .14 * math.sin(t * 2.5), wide=.07, smile=0), L=(-.2, -.6, .95), R=(.2, -.62, .92), bob=.012 * math.sin(t * 2.5)); q = .5 - .5 * math.cos(u * 4.2); a, b = B1.world('g4'), B1.world('f7'); w = a.lerp(b, q) + V(0, 0, .12 * math.sin(pi * q)); e = B1.p['wNg']; e.location = ((w.y - B1.root.location.y) / B1.sq, -(w.x - B1.root.location.x) / B1.sq, (w.z - TOP) / B1.sq + .03)
    sit(U, t, -.85, lean=.26, reach=w + V(.02, 0, .2), head=(.2, .12, 0), look=(-.15, -.5), lid=.08, brow=(.6, .5), mouth=FLAT); two(t, k, .05, .7 * ss(k))
def dropdraw(t, u, D): g = ss(t, W(9, 'But') - .1, W(9, 'draw') + .1); p = abs(math.sin(t * 9)) * (1 - g); return dict(rz=-.6, lean=.18 * g, head=(-.35 * g, -.1 + .3 * g, 0), look=(-.2 * g, .1), lid=.05 + .25 * g, brow=(1.2 - .4 * g, -.3 - 1. * g), mouth=dict(open=1. * (1 - g), wide=.17, smile=lerp(1.1, -1.2, g)), L=(lerp(-.8, -.4, g), -.3, lerp(1.4, .95, g) + .16 * p), R=(lerp(.8, .4, g), -.3, lerp(1.4, .95, g) + .16 * p))
def jump(t, u, D, k):
    rm(365); sit(MC, t, .8, head=(-.05, 0, 0), look=(.3, .1), lid=.05, brow=(1.2, -.4), mouth=FLAT); g = ss(t, W(9, 'But') - .15, W(9, 'draw') + .15); j = abs(math.sin(u * 7)) * (1 - g)
    U.pose(loc=(1.25, .35, .3 * j), rz=-.25, t=t, lean=.15 * g, head=(-.1 * g, -.1 + .32 * g, 0), look=(-.05, .05 - .2 * g), lid=.04 + .25 * g, brow=(1.2, -.3 - 1. * g), mouth=dict(open=1. * (1 - g), wide=.17, smile=lerp(1.1, -1.2, g)), L=(lerp(-.84, -.45, g), -.2, lerp(1.45, .85, g) + .16 * j), R=(lerp(.84, .45, g), -.2, lerp(1.45, .85, g) + .16 * j)); two(t, k, .35)
def lockshot(t, u, D, k): rm(365); clear(); MC.root.location = U.root.location = (0, 0, -30); LOCK.rotation_euler = (0, .12 * math.sin(u * 22) * max(0, 1 - u * 1.6), 0); look(cam, (lerp(.9, .7, k), lerp(.9, 1.4, k), 1.6), (.45, 3.2, 1.65), 30, t=t, dof=(.6, 3.1, 1.5))
def shaving(t, u, D, k):
    rm(730); sit(MC, t); w = .5 + .5 * math.sin(t * 5); sit(U, t, -.25, lean=.05, head=(.08 * math.sin(t * 1.5), .0, 0), look=(.25 * math.sin(t * 2.3), .05), lid=(.05, .4), brow=(.9, -.5), brow2=(.2, .5), mouth=dict(open=0, wide=.14, smile=.5), R=(.12, -.6, .95 + .12 * w), L=(-.16, -.5, 1.0)); look(cam, (1.0, lerp(-3.2, -2.7, k), 1.65), (1.2, -.1, 1.42), 31, t=t, dof=(1.2, -.55, 1.5))
def orbit(t, u, D, k):
    rm(730); clear(); MC.root.location = (0, 0, -30); U.pose(loc=(0, .3, 0), rz=0, t=t, head=(.35 * math.sin(t * 3), -.12, 0), look=(.35 * math.sin(t * 3 + .6), .2), lid=(.0, .12), brow=(1.4, -.8), mouth=dict(open=.35, wide=.13, smile=-.4), L=(-.4, -.4, 1.35), R=(.4, -.4, 1.35), Lr=(2.7, 0, 0), Rr=(2.7, 0, 0))
    for i, o in enumerate(ORB): a = t * 1.5 + i * pi / 4; g = max(.001, back(u, .04 * i, .04 * i + .3)); o.location = (.95 * math.cos(a), .5 + .7 * math.sin(a), 2.25 - .22 * math.sin(a) + .06 * math.sin(t * 3 + i * 1.9)); o.scale = (.36 * g,) * 3; o.rotation_euler = (.5 * math.sin(t * 2 + i), t * 1.2 + i, t + i)
    look(cam, (lerp(-.2, .2, k), lerp(-3.9, -3.4, k), 1.8), (0, .5, 1.85), 25, t=t, dof=(0, -.1, 1.6))
def proud(t, u, D, k):
    rm(1041); sit(U, t); U.root.location.z = -30; g = ss(t, W(15, 'smiles') - .3, W(15, 'smiles') + .2); n_ = math.sin(u * 6) * ss(t, W(15, 'taught') - .2, W(15, 'taught')) * .1; sit(MC, t, .25, lean=.04, head=(-.0, .02 + n_, .05 * g), look=(.12, .0), lid=lerp(0, .24, g), brow=(lerp(1.4, .7, g), -.5), mouth=dict(open=0, wide=lerp(.1, .17, g), smile=lerp(-.4, 1.2, g)), L=(-.16, -.5, 1.0), R=(.16, -.5, 1.0)); look(cam, (-1.0, lerp(-3.0, -2.3, k), 1.65), (-1.22, 0, 1.47), 32, t=t, dof=(-1.25, -.45, 1.55))
CUT = [(0, slamdoor), (W(0, 'until') - .06, beatM), (A(1), horse), (W(1, 'Queen') - 1.0, b_game1), (W(1, 'in') - .06, shock1), (A(2), again), (W(2, 'Ninety', 1) - .06, losses),
       (A(3), duo(2, {}, smug10, .35)), (W(3, "You're") - .06, duo(2, {}, last20, .35)), (W(3, 'So', 1) - .04, duo(2, m10, u10)), (A(4), duo(14, {}, know)), (W(4, 'the') - .3, b_ital), (W(4, 'You', 2) - .1, duo(14, dict(mouth=GRIN), DOWN, .3)),
       (A(5), getq), (W(5, 'for') - .45, b_his), (E(6) - .75, shock90), (A(7), sleepless), (A(8), focus(365)), (W(8, 'And') - .06, duo(365, draw_m, draw_u)), (A(9), jump), (W(9, "doesn't") - .1, lockshot), (A(10), shaving), (W(10, 'You', 1) - .06, orbit),
       (A(11), focus(1041)), (W(11, 'his') - .1, b_see), (W(11, "You've") - .1, slip), (A(12), b_see), (A(13), b_sac), (A(14), b_mate), (E(14) - .85, Mgasp), (A(15), proud), (A(16), opened), (W(16, 'So') - .1, free), (W(16, 'days') - .1, outro)]
END = E(16)
def frame(f):
    RESET(); t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = [c[0] for c in CUT] + [END]
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .6) * FPS) for a, b in zip(pts, pts[1:])]
    if m == 'h': fs = [0, 4] + list(fs)
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
