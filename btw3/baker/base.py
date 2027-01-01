"""First Day Gone Wrong: the Titanic baker, seen through your eyes. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit import *
from mathutils import noise as mn
TJ = json.load(open(sys.argv[1])); TL = TJ['lines']; FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 9); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s.view_settings.exposure = 1.1; cam.data.clip_end = 6000; cam.data.clip_start = .03
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
def S_(i): return TL[i]['at'] + max(x[2] for x in TL[i]['words'])  # end of speech
NAVY, RED, BRASS, SKIN = '#26375a', '#c8402f', '#d9a441', '#f0b48c'
rnd = random.Random(5)

# ---------------------------------------------------------------- your own hands (posed in camera space: x right, y up, z towards you)
use('HANDS')
class Hand:
    def __init__(h, side):
        h.sg = side; h.e = empty(); sk = mat(SKIN, .5); h.fi = [tube([(0, 0, 0)] * 9, .0135, sk, h.e) for _ in range(5)]; h.ti = [ball((.0119, .0119, .0119), (0, 0, 0), sk, h.e) for _ in range(5)]
        ball((.052, .026, .056), (0, 0, 0), sk, h.e); [ball((.0145, .012, .0145), ((i - 1.5) * .026, .012, -.047), mat(blush(SKIN), .5), h.e) for i in range(4)]
        h.sl = tube([(0, 0, 0)] * 8, .062, mat('#f4efe4', .9, noise=.05)); h.cu = tube([(0, 0, 0)] * 2, .07, mat('#ffffff', .95)); h.wr = tube([(0, 0, 0)] * 2, .034, sk)
    def pose(h, p, rot=(0, 0, 0), curl=.5, elbow=None, k=1.55, thumb=.5, spread=0.):
        M_ = cam.matrix_basis.copy(); h.e.scale = (k, k, k); R = Euler(rot).to_matrix().to_4x4(); m = M_ @ Matrix.Translation(Vector(p)) @ R
        h.e.location = m.to_translation(); h.e.rotation_euler = m.to_euler()
        for i in range(4):
            q = Vector(((i - 1.5) * .026, .004, -.045)); pts = [q.copy()]; a = 0; ln = (.036, .028, .022); mid = 1 + .12 * (1 - abs(i - 1.5) / 1.5); sp = (i - 1.5) * spread
            for j, l in enumerate(ln):
                a += curl[i] * 1.35 if isinstance(curl, (tuple, list)) else curl * 1.35
                for r in (.5, 1): q = q + Vector((math.sin(sp), -math.sin(a) * math.cos(sp), -math.cos(a) * math.cos(sp))) * l * .5 * mid; pts.append(q.copy())
            set_tube(h.fi[i], (pts + [pts[-1]] * 9)[:9], (1, .86)); h.ti[i].location = pts[-1]
        sg = -h.sg; a = Vector((sg * .045, -.008, .012)); b = a + Vector((sg * .028, -.012 - .012 * thumb, -.022)); c = b + Vector((-sg * .03 * thumb, -.022 * thumb, -.034)); set_tube(h.fi[4], bez(a, b, c, 9), (1.15, .95)); h.ti[4].location = c
        el = Vector(elbow or (h.sg * .5, -.75, .15)); w = Vector(p) + R.to_3x3() @ Vector((0, -.004, .06 * k)); d = (el - w).normalized(); w2 = Vector(p) + R.to_3x3() @ Vector((0, 0, .02))
        set_tube(h.wr, [M_ @ w2, M_ @ (w + d * .05)]); set_tube(h.cu, [M_ @ (w + d * .02), M_ @ (w + d * .1)]); set_tube(h.sl, [M_ @ (w + d * .08).lerp(el, i / 7) for i in range(8)], (1, 1.5))
    def off(h): h.pose((h.sg * 3, -5, 3))
HR, HL = Hand(1), Hand(-1)

# ---------------------------------------------------------------- people
def torus(R, r, loc, m, par, sc=(1, 1, 1), n=30):
    o = tube([(R * math.cos(2 * pi * i / n) * sc[0], R * math.sin(2 * pi * i / n) * sc[1], 0) for i in range(n + 1)], r, m, par); o.location = loc; return o
def beanie(c, col, z=.2):
    o = dome(1, mat(col, .95, noise=.12), c.head, (0, .02, z - .02)); o.scale = (.52, .49, .42); torus(.5, .062, (0, .02, z), mat(shade(col, .82), .95), c.head, (1.02, .96, 1)); ball(.075, (0, .02, z + .42), mat(shade(col, 1.15), .95), c.head)
def peaked(c, col='#1d2740', badge=True):
    cyl(.5, .16, (0, .02, .3), mat(col, .8), c.head, r2=.53); ball((.58, .56, .1), (0, .02, .42), mat(col, .8), c.head); q = ball((.36, .24, .03), (0, -.44, .24), mat('#121318', .25), c.head, (.35, 0, 0))
    if badge: ball((.06, .03, .06), (0, -.5, .33), mat(BRASS, .3, metal=.8), c.head)
def tache(c, col, k=1.):
    for x in (-1, 1): ball((.115 * k, .05, .048 * k), (x * .085 * k, -.455, -.185), mat(col, .9), c.head, (0, x * .28, 0))
def beard(c, col):
    R = random.Random(2)
    for i in range(26): a = lerp(-1.75, 1.75, i / 25); z = -.36 - .1 * math.cos(a) + .05 * R.random(); A_, B_ = c.rad(z); ball(.105, (A_ * 1.0 * math.sin(a), -B_ * 1.0 * math.cos(a), z), mat(col, .95), c.head)
def scarf(c, col):
    for i, z in enumerate((-.02, .08)): torus(.235 + .02 * i, .075, (0, -.01, c.nz + z - .02), mat(col, .95, noise=.15), c.body, (1.05, .95, 1))
    tube([(.1, -.24, c.nz - .02), (.14, -.31, c.nz - .2), (.13, -.3, c.nz - .42)], .06, mat(col, .95, noise=.15), c.body)
def buttons(c, col=BRASS, n=3):
    for x in (-.09, .09):
        for i in range(n): z = c.h0 + .16 + i * .13; ball((.024, .012, .024), (x, -.275 * c.fat + .012 * i, z), mat(col, .3, metal=.7), c.body)
def hairc(c, col):
    c.hair = col
    for b in c.brows: b.data.materials[0] = mat(col, .8)
def back_hair(c, col): ball((.485, .36, .36), (0, .14, -.02), mat(col, .85), c.head)
# ---------------------------------------------------------------- night outside: sky, sea, stars, iceberg
def seamat():
    m = bpy.data.materials.new('sea'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin('#0c3550'); b.inputs['Roughness'].default_value = .16; b.inputs['Specular IOR Level'].default_value = .6
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .16; n.inputs['Detail'].default_value = 3; g = nt.nodes.new('ShaderNodeNewGeometry'); u = nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .16; u.inputs['Distance'].default_value = 1.2
    nt.links.new(g.outputs['Position'], n.inputs['Vector']); nt.links.new(n.outputs[0], u.inputs['Height']); nt.links.new(u.outputs[0], b.inputs['Normal']); return m
use('SEA'); add(mesh([(-5000, -5000, -28), (5000, -5000, -28), (5000, 5000, -28), (-5000, 5000, -28)], [(0, 1, 2, 3)], seamat(), False))
STR = empty(); SR = random.Random(11); vs, fs_ = [], []
for i in range(1300):
    z = SR.random() ** 1.3 * .97 + .012; a = SR.random() * 2 * pi; r = math.sqrt(1 - z * z); p = Vector((r * math.cos(a), r * math.sin(a), z)) * 2600; k = 2.6 + 6.5 * SR.random() ** 5; u = p.cross(Vector((0, 0, 1))).normalized() * k; w = p.cross(u).normalized() * k; n = len(vs)
    vs += [p + u, p + w, p - u, p - w]; fs_.append((n, n + 1, n + 2, n + 3))
add(mesh(vs, fs_, mat('#fff4dc', 1, 7), False), par=STR)
use('NIGHT_L'); MOON = sun((math.radians(50), 0, math.radians(35)), .55, '#a8cfff', .3); 
# ---------------------------------------------------------------- the ship (root SH so it can sink in the lifeboat scene)
use('SHIP'); SH = empty(); WIN = bpy.data.materials.new('win'); WIN.use_nodes = True; WB = WIN.node_tree.nodes['Principled BSDF']; WB.inputs['Base Color'].default_value = lin('#ffc65c'); WB.inputs['Emission Color'].default_value = lin('#ffc65c')
def lights(k): WB.inputs['Emission Strength'].default_value = 5 * k; [setattr(l.data, 'energy', e * k) for l, e in SHL]
BLACK, WHITE, DECK, BUFF = mat('#1a1f2b', .5), mat('#eee8da', .6), mat('#c99a62', .75, noise=.1), mat('#d99a4e', .55)
def hw(y):
    if y > 0: return 14 * (1 - (y / 44) ** 2.2) ** .75 if y < 44 else 0
    return 14 if y > -170 else 14 * math.sqrt(max(0, 1 - ((y + 170) / 58) ** 2))
def dz(y): return -13 if y > 12 else -16
YS = [44, 43.6, 42.5, 40, 36, 30, 24, 18, 12.01, 11.99, 0, -12, -40, -80, -120, -170, -190, -205, -216, -224, -227.9]
for lo, hi, m in ((None, -1.0, BLACK), (-1.0, 0.0, WHITE), (0.0, .9, WHITE)):
    v, f = [], []
    Y_ = YS if hi < .5 else [y for y in YS if y >= -190]
    for y in Y_:
        w = max(.05, hw(y)); d = dz(y); z1 = d + hi; z0 = -34 if lo is None else d + lo; fl = .82 if lo is None else 1; v += [(-w * fl, y - (3 if lo is None and y > 40 else 0), z0), (-w, y, z1), (w, y, z1), (w * fl, y - (3 if lo is None and y > 40 else 0), z0)]
    for i in range(len(Y_) - 1): a = i * 4; f += [(a, a + 1, a + 5, a + 4), (a + 3, a + 2, a + 6, a + 7)]
    add(mesh(v, f, m, False), par=SH).modifiers.new('s', 'SOLIDIFY').thickness = .25
v = []; [v.extend([(-max(.05, hw(y)) + .1, y, dz(y)), (max(.05, hw(y)) - .1, y, dz(y))]) for y in YS]
add(mesh(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(YS) - 1)], DECK, False), par=SH)
for x in range(-12, 13): 
    y1 = max([y for y in [i * .5 for i in range(88)] if hw(y) > abs(x) + .6] or [12]); box((.07, y1 - 12.2, .03), (x, (y1 + 12.2) / 2, -12.99), mat('#9c7142', .8), SH, bev=0)
def quads(P, n, w, h):
    """windows: list of centres, face normal axis"""
    v, f = [], []
    for p in P:
        p = Vector(p); u = Vector((0, 1, 0)) if n == 'x' else Vector((1, 0, 0)); a = len(v); z = Vector((0, 0, 1)); v += [p - u * w - z * h, p + u * w - z * h, p + u * w + z * h, p - u * w + z * h]; f.append((a, a + 1, a + 2, a + 3))
    return add(mesh(v, f, WIN, False), par=SH)
P = [(sg * (hw(y) * (1 - .18 * (d + 1) / 21) + .16), y, dz(y) - d) for sg in (-1, 1) for d in (3.0, 5.6, 8.2) for y in [-204 + 2.6 * i for i in range(92)] if -200 < y < 34]; quads(P, 'x', .42, .42)
for i, (y0, y1, w, z0, z1) in enumerate(((-30, -186, 13.6, -16, -12.8), (-30, -178, 13.2, -12.8, -9.6), (-31, -170, 12.6, -9.6, -6.4), (-32, -52, 11.6, -6.4, -3.8), (-62, -160, 8.5, -6.4, -4.2))):
    box((2 * w, y0 - y1, z1 - z0), (0, (y0 + y1) / 2, (z0 + z1) / 2), WHITE, SH, bev=.12); box((2 * w + .5, y0 - y1 + .6, .18), (0, (y0 + y1) / 2, z1), DECK, SH, bev=0)
    zc = (z0 + z1) / 2 + .1; quads([(sg * (w + .06), y, zc) for sg in (-1, 1) for y in [y1 + 2 + 2.2 * j for j in range(int((y0 - y1 - 3) / 2.2))]], 'x', .62, .55); quads([(x, y0 + .06, zc) for x in [-w + 1.4 + 1.75 * j for j in range(int((2 * w - 1.6) / 1.75))]], 'y', .5, .62)
box((30, 2.6, 2.4), (0, -33, -5.1), WHITE, SH, bev=.1); quads([(x, -31.65, -4.9) for x in [-14 + 1.55 * j for j in range(19)]], 'y', .55, .5)
FUN = []
for y in (-62, -92, -122, -152):
    q = empty((0, y, -4), SH); q.rotation_euler = (.12, 0, 0); a = cyl(3.2, 17, (0, 0, 8.5), BUFF, q, bev=0); b = cyl(3.22, 4, (0, 0, 17.6), BLACK, q, bev=0); [setattr(o, 'scale', (1, 1.3, 1)) for o in (a, b)]; FUN.append(q)
tube([(0, -186, -16), (0, -190, 14)], .35, BUFF, SH)
# foredeck furniture
for x in (-3.4, 3.4): cyl(1.0, 1.1, (x, 26, -12.4), mat('#3b4353', .5), SH, bev=.12); cyl(.75, .3, (x, 26, -11.8), mat(BRASS, .35, metal=.7), SH)
box((4.6, 4.2, .8), (0, 18, -12.6), mat('#8d6a42', .8), SH, bev=.1); box((5.2, 5, .8), (0, 2, -15.6), mat('#8d6a42', .8), SH, bev=.1); box((5.2, 5, .8), (0, -8, -15.6), mat('#8d6a42', .8), SH, bev=.1)
for x in (-2.2, 2.2): tube([(x, 27, -12.7), (x * .8, 33, -12.8), (x * .4, 38, -12.7)], .16, mat('#2b2f3a', .5), SH)
for sg in (-1, 1):
    for h in (1.0, .5): tube([(sg * max(.05, hw(y) - .15), y, -13 + .9 + h * .9) for y in (43.6, 42.5, 40, 36, 30, 24, 18, 12.2)], .05, WHITE, SH)
SHL = []
for loc, tgt, e, sz, c in (((0, -26, -7), (0, 10, -13), 5200, 8, '#ffc67a'), ((-10, -25, -6), (-4, 30, -13), 2600, 5, '#ffc67a'), ((10, -25, -6), (4, 30, -13), 2600, 5, '#ffc67a'), ((0, -48, 6), (0, -80, 0), 6000, 6, '#ffb765')): o = area(loc, tgt, e, sz, c); o.parent = SH; SHL.append((o, e))
# ---------------------------------------------------------------- lifeboat
use('BOAT'); BO = empty(); bw = lambda y: 1.5 * math.sqrt(max(0, 1 - (y / 4.6) ** 2)); ys = [4.599 * math.sin(pi / 2 * (i - 12) / 12) for i in range(25)]
for k0, k1, z0, z1, m in ((.55, .85, -.1, .35, WHITE), (.85, 1, .35, .72, WHITE)):
    v = []; [v.extend([(-bw(y) * k0, y, z0), (-bw(y) * k1, y, z1), (bw(y) * k1, y, z1), (bw(y) * k0, y, z0)]) for y in ys]; f = []; [f.extend([(a, a + 1, a + 5, a + 4), (a + 2, a + 3, a + 7, a + 6)]) for a in range(0, 96, 4)]; add(mesh(v, f, mat('#d9c9a4', .7, noise=.08)), par=BO).modifiers.new('s', 'SOLIDIFY').thickness = .06
v = []; [v.extend([(-bw(y) * .84, y, .36), (bw(y) * .84, y, .36)]) for y in ys]; add(mesh(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(24)], mat('#a87845', .8)), par=BO)
for sg in (-1, 1): tube([(sg * bw(y), y, .74) for y in ys], .06, mat('#8a5a2e', .5), BO)
for y in (-1.4, .3, 2.0): box((2.7 if abs(y) < 1.5 else 2.5, .42, .07), (0, y, .42), mat('#b98645', .7), BO)
box((.12, .14, 1.0), (0, 4.6, .36), mat('#8a5a2e', .5), BO)
OAR = empty(par=BO); cyl(.035, 4.6, (0, 0, 0), mat('#d9b27a', .6), OAR, (0, pi / 2, 0), bev=0); box((.8, .02, .2), (2.5, 0, 0), mat('#d9b27a', .6), OAR, bev=.01)
LNT = empty(par=BO); LNT.location = (-.5, .95, .62); cyl(.1, .22, (0, 0, .1), mat('#ffd98a', .3, 6), LNT); [cyl(.12, .03, (0, 0, z), mat(BRASS, .4, metal=.7), LNT) for z in (-.02, .22)]; torus(.09, .01, (0, 0, .33), BRASS, LNT).rotation_euler = (pi / 2, 0, 0)
