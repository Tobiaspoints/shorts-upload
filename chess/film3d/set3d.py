"""Chess things for the 3D kit: pieces, a board you can play moves on, peg-people crowd, cartoon players."""
import os
from kit import *
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'title.ttf')
LITE, DARKSQ, WP, BP = '#d8b27c', '#2a7352', '#fff8ea', '#241c1b'

def piece(k, col, par):
    """One Staunton-style piece, sized for squares of 1."""
    e = empty(par=par); m = mat(WP if col == 'w' else BP, .32); base = [(0, 0), (.36, .0), (.37, .07), (.31, .13), (.29, .17)]
    if k == 'P': lathe(base + [(.17, .28), (.12, .5), (.2, .56), (.1, .6)], (0, 0, 0), m, e); ball(.17, (0, 0, .72), m, e)
    if k == 'R':
        lathe(base + [(.22, .3), (.19, .7), (.27, .78), (.27, .98), (.2, .98), (.19, .9), (0, .9)], (0, 0, 0), m, e)
        for i in range(6): a = i * pi / 3; box((.12, .09, .12), (.225 * math.cos(a), .225 * math.sin(a), 1.02), m, e, (0, 0, a + pi / 2), .02)
    if k == 'B': lathe(base + [(.17, .3), (.12, .72), (.22, .78), (.1, .83), (.19, .98), (.14, 1.16), (0, 1.3)], (0, 0, 0), m, e); ball(.06, (0, 0, 1.33), m, e)
    if k == 'Q':
        lathe(base + [(.19, .32), (.13, .95), (.25, 1.02), (.12, 1.07), (.15, 1.16), (.27, 1.42), (.2, 1.42), (0, 1.36)], (0, 0, 0), m, e); ball(.085, (0, 0, 1.52), m, e)
        for i in range(8): a = i * pi / 4; ball(.058, (.25 * math.cos(a), .25 * math.sin(a), 1.45), m, e)
    if k == 'K':
        lathe(base + [(.2, .32), (.14, 1.0), (.26, 1.07), (.13, 1.12), (.16, 1.2), (.25, 1.46), (.12, 1.54), (0, 1.56)], (0, 0, 0), m, e)
        box((.075, .075, .32), (0, 0, 1.72), m, e, bev=.02); box((.24, .075, .08), (0, 0, 1.74), m, e, bev=.02)
    return e
class Board:
    """turn=0: White at the bottom of the frame (-Y). turn=-90: White sits at -X, h-file nearest the camera."""
    def __init__(s, loc, sq, pos, turn=0., labels=False):
        s.root = empty(loc); s.root.scale = (sq,) * 3; s.root.rotation_euler = (0, 0, turn); s.sq = sq; s.start = pos; s.labels = labels
        box((9.1, 9.1, .5), (0, 0, -.26), mat('#5a341d', .45, noise=.12), s.root, bev=.12)
        for f in range(8):
            for r in range(8): box((1, 1, .06), (f - 3.5, r - 3.5, 0), mat(DARKSQ if (f + r) % 2 == 0 else LITE, .5), s.root, bev=.012, seg=1)
        if labels:
            for i in range(8): text('abcdefgh'[i], (i - 3.5, -4.28, .01), mat('#f4e3bd', .6), .36, s.root, (0, 0, 0), FONT); text(str(i + 1), (-4.28, i - 3.5, .01), mat('#f4e3bd', .6), .36, s.root, (0, 0, 0), FONT)
        s.p = {n: piece(n[1], n[0], s.root) for n in pos}
        s.h = {c: [box((.98, .98, .02), (0, 0, -9), mat(c, .5, .55), s.root, bev=0) for _ in range(4)] for c in ('#ffd92e', '#ff4a3a', '#7fd84a')}; s.ar = {}
    def xy(s, q): return 'abcdefgh'.index(q[0]) - 3.5, int(q[1]) - 4.5
    def world(s, q, z=0.):
        x, y = s.xy(q); a = s.root.rotation_euler[2]; return s.root.location + Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z)) * s.sq
    def play(s, t, moves=(), marks=()):
        """moves: (time it lands, piece, square, captured piece or None[, time it is taken back])."""
        at = dict(s.start); gone = {}; mid = {}
        for q in moves:
            T, n, to, cap = q[:4]; k = ss(t, T - .38, T); 
            if len(q) > 4 and t > q[4]: k = 1 - ss(t, q[4], q[4] + .35)
            if k <= 0: continue
            x0, y0 = s.xy(at[n]); x1, y1 = s.xy(to); mid[n] = (lerp(x0, x1, k), lerp(y0, y1, k), .55 * math.sin(pi * k))
            if k >= .999: at[n] = to
            if cap: gone[cap] = ss(k, .6, 1)
        for n, e in s.p.items():
            x, y, z = mid.get(n) or (*s.xy(at[n]), 0); g = max(1e-3, 1 - gone.get(n, 0)); e.location = (x, y, z + .03); e.scale = (g, g, g * (.8 if s.labels else 1))
        for c, L in s.h.items():
            for b in L: b.location.z = -9
        used = {}
        for c, q, a in marks:
            i = used.get(c, 0); used[c] = i + 1; x, y = s.xy(q); b = s.h[c][i]; k = max(.02, back(a, 0, .25)) if a > 0 else 0; b.location = (x, y, .035 if k else -9); b.scale = (max(k, .01),) * 2 + (1,)
        return at
    def arrow(s, a, b, c='#ff4a3a'):
        (x0, y0), (x1, y1) = s.xy(a), s.xy(b); L = math.hypot(x1 - x0, y1 - y0) - .12; w = .1; v = [(0, -w, 0), (L - .42, -w, 0), (L - .42, -.28, 0), (L, 0, 0), (L - .42, .28, 0), (L - .42, w, 0), (0, w, 0)]
        o = add(mesh(v, [tuple(range(7))], mat(c, .5, .9), False), (x0, y0, .1), (0, 0, math.atan2(y1 - y0, x1 - x0)), par=s.root); d = o.modifiers.new('s', 'SOLIDIFY'); d.thickness = .06; o.hide_render = True; s.ar[a + b] = o
    def point(s, k, g, z=.1): o = s.ar[k]; o.hide_render = g <= 0; o.location.z = z; o.scale = (max(.01, ss(g)),) * 2 + (1,)

def shell(prof, a0, a1, m, par, loc, sy=.84, grow=.03, n=22):
    """Open jacket: part of a turned shape, from angle a0 to a1."""
    P = []
    for i in range(len(prof) - 1):
        for j in range(4): k = j / 4; P.append((lerp(prof[i][0], prof[i + 1][0], k) + grow, lerp(prof[i][1], prof[i + 1][1], k)))
    P.append((prof[-1][0] + grow, prof[-1][1])); v = []; f = []
    for r, z in P:
        for i in range(n + 1): a = lerp(a0, a1, i / n); v.append((r * math.cos(a), r * sy * math.sin(a), z))
    for i in range(len(P) - 1):
        for j in range(n): f.append((i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j))
    o = add(mesh(v, f, m), loc, par=par); o.modifiers.new('s', 'SOLIDIFY').thickness = .035; return o
def suit(c, col, fat=1.):
    m = mat(col, .8, noise=.08); shell([(.24 * fat, .02), (.32 * fat, .16), (.32 * fat, .34), (.25 * fat, .58), (.16, .69)], -pi * .4, pi * 1.4, m, c.body, (0, 0, c.h0 - .1))
def collar(c, col='#ffffff'):
    for x in (-1, 1): box((.13, .04, .09), (x * .07, -.17, c.h0 + .53), mat(col, .7), c.body, (.5, x * .5, x * .3), .02)
def brows(c, col, w=.03):
    for b in c.brows: b.data.materials[0] = mat(col, .7); b.data.bevel_depth = w
def magnus():
    c = Char(skin='#f0bb98', top='#f3f1ec', legs='#2a2f3d', shoe='#1d1a1c', sleeve='#33405c', jaw=1.1, nose=1.1, eye='#5b4a32'); H = '#7a5432'; c.hair = H
    suit(c, '#33405c'); collar(c); cap_hair(c.head, H)  # thick hair swept across to one side
    tufts(c.head, H, [(-.3, -.3, .38, 1.15), (-.14, -.37, .44, 1.25), (.05, -.37, .49, 1.35), (.24, -.3, .49, 1.35), (.36, -.12, .42, 1.2), (-.28, -.08, .5, 1.2), (.05, -.12, .57, 1.5), (.2, .1, .53, 1.4), (-.15, .15, .53, 1.4), (-.46, -.02, .2, .85), (.46, -.02, .2, .85), (0, .38, .25, 1.6)]); brows(c, '#6a4728', .036); return c
def karjakin():
    c = Char(skin='#f3c8a8', top='#cfe0f2', legs='#22222a', shoe='#17151a', sleeve='#23242e', jaw=.94, fat=.93, nose=.95, eye='#4b6a7c'); H = '#33241c'; c.hair = H
    suit(c, '#23242e', .93); collar(c, '#cfe0f2'); cap_hair(c.head, H)  # short neat dark hair
    tufts(c.head, H, [(-.26, -.33, .36, .8), (-.13, -.39, .38, .8), (0, -.41, .39, .8), (.13, -.39, .38, .8), (.26, -.33, .36, .8), (0, -.1, .5, 1.5), (-.2, 0, .47, 1.3), (.2, 0, .47, 1.3), (0, .35, .25, 1.5)]); brows(c, H, .03); return c
def peg(x, y, z, i):
    """A simple spectator."""
    R = random.Random(i * 13 + 5); e = empty((x, y, z)); sk = mat(R.choice(['#eeb08a', '#c98a5e', '#8d5a3a', '#f3c6a5', '#dd9e78']), .6); h = mat(R.choice(['#3a2415', '#8a5a2b', '#c9c2b5', '#1f1713', '#b5642e']), .7)
    lathe([(.34, 0), (.36, .3), (.26, .62), (.1, .74)], (0, 0, 0), mat(R.choice(['#7c6a9c', '#a4673f', '#5e7f9b', '#8f8a5a', '#9c5a62', '#4d8a78']), .85), e); ball((.29, .27, .32), (0, 0, 1.0), sk, e); ball((.31, .29, .3), (0, .05, 1.1), h, e)
    for a in (-1, 1): ball(.05, (a * .11, -.235, 1.03), '#17110e', e)
    tube([(-.08, -.25, .87), (0, -.262, .845), (.08, -.25, .87)], .013, '#6a2f28', e)
    return e
