"""First Day Gone Wrong 1: Titanic lookout, seen through your eyes. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]
World: the crow's nest floor is z=0, the bow points to +Y, starboard is +X, foredeck z=-13, sea z=-28."""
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
        h.sg = side; h.e = empty(); sk = mat(SKIN, .5); h.fi = [tube([(0, 0, 0)] * 9, .0135, sk, h.e) for _ in range(5)]
        ball((.052, .026, .056), (0, 0, 0), sk, h.e); [ball((.0145, .012, .0145), ((i - 1.5) * .026, .012, -.047), mat(blush(SKIN), .5), h.e) for i in range(4)]
        h.sl = tube([(0, 0, 0)] * 8, .062, mat(NAVY, .9, noise=.12)); h.cu = tube([(0, 0, 0)] * 2, .07, mat('#e7dcc0', .95, noise=.1)); h.wr = tube([(0, 0, 0)] * 2, .034, sk)
    def pose(h, p, rot=(0, 0, 0), curl=.5, elbow=None, k=1.55, thumb=.5, spread=0.):
        M_ = cam.matrix_basis.copy(); h.e.scale = (k, k, k); R = Euler(rot).to_matrix().to_4x4(); m = M_ @ Matrix.Translation(Vector(p)) @ R
        h.e.location = m.to_translation(); h.e.rotation_euler = m.to_euler()
        for i in range(4):
            q = Vector(((i - 1.5) * .026, .004, -.045)); pts = [q.copy()]; a = 0; ln = (.036, .028, .022); mid = 1 + .12 * (1 - abs(i - 1.5) / 1.5); sp = (i - 1.5) * spread
            for j, l in enumerate(ln):
                a += curl[i] * 1.35 if isinstance(curl, (tuple, list)) else curl * 1.35
                for r in (.5, 1): q = q + Vector((math.sin(sp), -math.sin(a) * math.cos(sp), -math.cos(a) * math.cos(sp))) * l * .5 * mid; pts.append(q.copy())
            set_tube(h.fi[i], (pts + [pts[-1]] * 9)[:9], (1, .86))
        sg = -h.sg; a = Vector((sg * .045, -.008, .012)); b = a + Vector((sg * .028, -.012 - .012 * thumb, -.022)); c = b + Vector((-sg * .03 * thumb, -.022 * thumb, -.034)); set_tube(h.fi[4], bez(a, b, c, 9), (1.15, .95))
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
use('LEE'); LE = Char(skin='#e6a27c', top=NAVY, legs='#1d2433', fat=1.08, nose=1.35, eye='#3b6fa0'); hairc(LE, '#5b3a22'); back_hair(LE, '#5b3a22'); beanie(LE, '#8a2f2a'); tache(LE, '#5b3a22', 1.15); scarf(LE, '#e0b23f'); buttons(LE)
use('SYM'); SY = Char(skin='#f3b995', top='#3a4d3a', legs='#1d2433', fat=.95, eye='#4b7a4a'); hairc(SY, '#c4632a'); back_hair(SY, '#c4632a'); beanie(SY, '#3f6f8a'); scarf(SY, '#d8d2c2'); buttons(SY)
use('BOAT_P'); HI = Char(skin='#e0a07c', top='#1d2740', legs='#1d2433', fat=1.05, eye='#5a3b22'); hairc(HI, '#3b2a20'); back_hair(HI, '#3b2a20'); beard(HI, '#3b2a20'); peaked(HI)
LA = Char(skin='#f5c4a4', top='#7a3f5a', robe=True, fat=.95, nose=.8, eye='#3b6fa0'); hairc(LA, '#8a5a30'); tufts(LA.head, '#8a5a30', [(.47 * math.sin(a), .05 - .42 * math.cos(a), .32, 1.1) for a in (-1.6, -1.2, -.8, .8, 1.2, 1.6, 2.2, 2.9, -2.2)]); back_hair(LA, '#8a5a30')
cyl(.7, .05, (0, .02, .42), mat('#5a2a44', .9), LA.head, bev=.02); ball((.42, .4, .24), (0, .02, .48), mat('#5a2a44', .9), LA.head); torus(.42, .05, (0, .02, .47), '#e8c8d0', LA.head); scarf(LA, '#efe6d8')
use('COURT_P'); JU = Char(skin='#efb393', top='#2a2a33', legs='#2a2a33', fat=1.2, nose=1.3, eye='#4a5a6a'); hairc(JU, '#d8d5cf'); back_hair(JU, '#d8d5cf'); tache(JU, '#d8d5cf', 1.35)
tufts(JU.head, '#d8d5cf', [(.49 * math.sin(a), .05 - .44 * math.cos(a), .1 + .1 * k, 1.05) for a in (-1.75, -1.4, 1.4, 1.75, 2.3, -2.3, 2.9) for k in (0, 1)]); lathe([(.2, 0), (.22, .1), (.21, .16)], (0, -.02, JU.nz - .06), '#ffffff', JU.body, sub=2)
box((.17, .06, .09), (0, -.26, JU.nz - .08), RED, JU.body); box((.2, .03, .36), (0, -.262, JU.nz - .3), '#f6f2e8', JU.body, bev=.01)
EXT = []
for i, (sk, tp, hr) in enumerate((('#f0b896', '#4a3a30', '#6b4a2c'), ('#d99a72', '#3a4358', '#2a2320'))):
    c = Char(skin=sk, top=tp, legs=tp, fat=1.05, nose=1 + .3 * i); hairc(c, hr); cap_hair(c.head, hr); lathe([(.2, 0), (.22, .1), (.21, .15)], (0, -.02, c.nz - .06), '#ffffff', c.body, sub=2); EXT.append(c)
tache(EXT[1], '#2a2320')

# ---------------------------------------------------------------- inside the mast
use('MAST'); m_ = mat('#c98f4a', .55, noise=.16)
def tubewall(r, z0, z1, m):
    n = 40; v = [(r * math.cos(2 * pi * k / n), r * math.sin(2 * pi * k / n), z) for z in (z0, z1) for k in range(n)]; add(mesh(v, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], m))
tubewall(.95, -9, 3.6, m_)
for z in [-2 + .9 * i for i in range(7)]:
    torus(.94, .035, (0, 0, z), mat('#a06f36', .5), None)
    for i in range(16): a = 2 * pi * i / 16; ball(.025, (.92 * math.cos(a), .92 * math.sin(a), z + .1), mat('#a06f36', .45))
for x in (-.27, .27): tube([(x, .74, -9), (x, .74, 3.6)], .035, mat('#e8e2d2', .4))
RG = [cyl(.026, .54, (0, .74, -3 + .42 * i), mat('#e8e2d2', .35), rot=(0, pi / 2, 0), bev=0) for i in range(16)]
def ringplate(ro, ri, z, m):
    n = 40; v = [(r * math.cos(2 * pi * k / n), r * math.sin(2 * pi * k / n), z) for r in (ri, ro) for k in range(n)]; add(mesh(v, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], m, False)).modifiers.new('s', 'SOLIDIFY').thickness = .1
ringplate(1.1, .68, 3.6, mat('#8a5a2e', .7)); box((8, 8, .1), (0, 0, 14), mat('#1c4f7a', 1, .55), bev=0)
for i in range(60): ball(.03 + .03 * rnd.random(), (rnd.uniform(-2.6, 2.6), rnd.uniform(-2.6, 2.6), 13.7), mat('#fff6d8', 1, 9))
LAMP = ball(.09, (-.62, .45, 2.5), mat('#ffd98a', .4, 14)); area((-.5, .3, 2.45), (0, .3, 0), 26, .35, '#ffcf86'); area((.4, -.5, .6), (0, .5, 2.4), 16, .5, '#ffdcb0'); area((0, -.6, 3.2), (0, .1, 4.4), 20, .4, '#ffd8a8'); area((.5, -.3, -1.2), (0, .7, 1), 10, .5, '#ffcf96')
FLIP = empty((0, 1.5, 4.2)); FLIP.rotation_euler = (pi / 2, 0, 0)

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
def iceberg():
    m = bpy.data.materials.new('ice'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .35
    def f(bm):
        bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
        for v in bm.verts:
            q = v.co.copy(); a = mn.fractal(q * 1.3 + Vector((3, 1, 7)), 1, 2, 4) ; r = 1 + .42 * mn.noise(q * 1.1 + Vector((9, 2, 4))) + .16 * mn.noise(q * 3.1) + .05 * mn.noise(q * 8)
            pk = max(0, 1 - ((q.x + .25) ** 2 + q.y ** 2) / .5) * .55 + max(0, 1 - ((q.x - .5) ** 2 + (q.y - .1) ** 2) / .16) * .22
            v.co = Vector((q.x * r * 17, q.y * r * 15, max(-.2, q.z) * r * 17 + (pk * 13 if q.z > 0 else 0)))
    o = add(bm_mesh(f, m, False), (0, 400, -28)); return o, b
use('BERG'); BG, BGM = iceberg(); 
def berg(x, y, k, rz=.4):
    """k 0 = black shape, 1 = lit ice"""
    BG.location = (x, y, -28); BG.rotation_euler = (0, 0, rz); c0, c1 = lin('#02060b'), lin('#c4eaf4'); q = k; BGM.inputs['Base Color'].default_value = [lerp(a, b, q) for a, b in zip(c0, c1)]; BGM.inputs['Specular IOR Level'].default_value = .4 * k
    BGM.inputs['Emission Color'].default_value = lin('#5fb8d8'); BGM.inputs['Emission Strength'].default_value = .1 * k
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
    for y in YS:
        w = max(.05, hw(y)); d = dz(y); z1 = d + hi; z0 = -34 if lo is None else d + lo; fl = .82 if lo is None else 1; v += [(-w * fl, y - (3 if lo is None and y > 40 else 0), z0), (-w, y, z1), (w, y, z1), (w * fl, y - (3 if lo is None and y > 40 else 0), z0)]
    for i in range(len(YS) - 1): a = i * 4; f += [(a, a + 1, a + 5, a + 4), (a + 3, a + 2, a + 6, a + 7)]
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
cyl(.55, 16, (0, -2.45, -8), BUFF, SH, bev=0)
SHL = []
for loc, tgt, e, sz, c in (((0, -26, -7), (0, 10, -13), 5200, 8, '#ffc67a'), ((-10, -25, -6), (-4, 30, -13), 2600, 5, '#ffc67a'), ((10, -25, -6), (4, 30, -13), 2600, 5, '#ffc67a'), ((0, -48, 6), (0, -80, 0), 6000, 6, '#ffb765')): o = area(loc, tgt, e, sz, c); o.parent = SH; SHL.append((o, e))
use('CHUNK'); CH = []
for i in range(34):
    def f(b, i=i):
        bmesh.ops.create_icosphere(b, subdivisions=2, radius=1)
        for v in b.verts: v.co *= 1 + .5 * mn.noise(v.co * 1.4 + Vector((i, 0, 0)))
    o = add(bm_mesh(f, mat('#cdeef7', .3, .15), False)); k = .22 + .55 * rnd.random() ** 2; o.scale = (k * 1.3, k, k * .8); CH.append((o, rnd.uniform(1.5, 9.5), rnd.uniform(13.5, 34), rnd.random(), k))

# ---------------------------------------------------------------- the crow's nest
use('NEST'); R0 = 1.62; NM = mat('#e3b878', .6, noise=.1)
def arcwall(r, z0, z1, a0, a1, m, th=.07, n=44):
    v = [(r * math.cos(lerp(a0, a1, k / n)), r * math.sin(lerp(a0, a1, k / n)), z) for z in (z0, z1) for k in range(n + 1)]; o = add(mesh(v, [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)], m)); o.modifiers.new('s', 'SOLIDIFY').thickness = th; return o
A0, A1 = -.95, pi + .95; arcwall(R0, 0, 1.08, A0, A1, NM); cyl(R0, .1, (0, 0, -.05), mat('#a87845', .8, noise=.15), bev=0)
rim = tube([(R0 * math.cos(lerp(A0, A1, i / 40)), R0 * math.sin(lerp(A0, A1, i / 40)), 1.1) for i in range(41)], .075, mat('#8a5a2e', .45)); [arcwall(R0 - .045, z, z + .06, A0, A1, mat('#b98645', .6), .03) for z in (.25, .68)]
cyl(.55, 9, (0, -2.45, 3.2), BUFF, bev=0); torus(.57, .05, (0, -2.45, 1.4), mat('#8a5a2e', .5), None); torus(.57, .05, (0, -2.45, 2.7), mat('#8a5a2e', .5), None)
tube([(-1.9, -2.2, 6.5), (-7, 9, -3)], .03, '#2a2a30'); tube([(1.9, -2.2, 6.5), (7, 9, -3)], .03, '#2a2a30'); 0
BA = empty((-.62, 1.28, 2.5)); tube([(-.62, 1.28, 2.55), (-.62, 1.0, 2.62), (-.62, .2, 2.64), (-.4, -2.2, 2.6)], .035, mat('#8a5a2e', .5)); tube([(-.62, 1.28, 2.46), (-.62, 1.28, 2.6)], .02, BRASS)
bl_ = lathe([(.0, 0), (.07, -.01), (.12, -.06), (.145, -.2), (.17, -.32), (.235, -.4), (.24, -.42)], (0, 0, 0), mat(BRASS, .22, metal=.85), BA); bl_.modifiers.new('s', 'SOLIDIFY').thickness = .015
CLA = empty((0, 0, -.05), BA); tube([(0, 0, 0), (0, 0, -.32)], .012, '#6b4a1c', CLA); ball(.05, (0, 0, -.36), mat('#8a6420', .4, metal=.6), CLA); ROPE = tube([(0, 0, 0)] * 8, .017, mat('#f1e6cc', .9))
def bell(t, hits=(), pull=0.):
    a = sum(.55 * math.exp(-(t - h) * 5) * math.sin((t - h) * 26) for h in hits if t >= h); BA.rotation_euler = (a * .5, 0, 0); CLA.rotation_euler = (-a * 1.2, 0, 0); p = Vector((-.62, 1.28, 2.07)); return p
def rope(end, a=(-.62, 1.28, 2.07)): set_tube(ROPE, bez(a, (Vector(a) + Vector(end)) / 2 + V(0, .0, -.05), end, 8))
# telephone on the starboard wall
PH = empty((1.16, .86, 1.28)); PH.rotation_euler = (0, 0, -.93)   # faces the middle of the nest
box((.36, .2, .5), (0, .02, 0), mat('#7a4522', .4, noise=.12), PH, bev=.03); [cyl(.065, .05, (x, -.1, .14), mat(BRASS, .25, metal=.8), PH, (pi / 2, 0, 0)) for x in (-.085, .085)]; cyl(.05, .13, (0, -.15, -.02), mat('#17171b', .3), PH, (pi / 2, 0, 0), r2=.075); box((.2, .03, .08), (0, -.09, -.16), mat(BRASS, .35, metal=.8), PH, bev=.01); tube([(-.18, 0, .08), (-.25, -.03, .08), (-.25, -.07, .03)], .015, BRASS, PH)
RCV = empty(); cyl(.028, .2, (0, 0, 0), mat('#17171b', .3), RCV, bev=0); cyl(.045, .05, (0, 0, .11), mat('#17171b', .3), RCV, r2=.07); cyl(.075, .025, (0, 0, .145), mat(BRASS, .3, metal=.8), RCV); CORD = tube([(0, 0, 0)] * 14, .01, '#3a2a1c')
def receiver(k, p=None, rot=None):
    if p is None: m = PH.matrix_basis @ Matrix.Translation((-.27, -.09, -.05)); RCV.location = m.to_translation(); RCV.rotation_euler = (0, 0, 0)
    else: RCV.location = p; RCV.rotation_euler = rot
    q = PH.matrix_basis @ Vector((-.1, -.05, -.25)); e = RCV.matrix_basis @ Vector((0, 0, -.1)) if p is None else Vector(p); set_tube(CORD, bez(q, (q + e) / 2 + V(0, 0, -.35), e, 14))
# the empty locker on the port wall
LK = empty((-1.12, .82, 1.32)); LK.rotation_euler = (0, 0, .93); WD = mat('#94602f', .6, noise=.14); INN = mat('#5e3a1a', .8)
box((.66, .03, .5), (0, .24, 0), INN, LK, bev=0); [box((.66, .3, .03), (0, .1, z), WD, LK, bev=.006) for z in (-.25, .25)]; [box((.03, .3, .5), (x, .1, 0), WD, LK, bev=.006) for x in (-.33, .33)]; DOOR = empty((-.33, -.06, 0), LK); box((.66, .03, .5), (.33, 0, 0), WD, DOOR, bev=.01); ball(.025, (.58, -.03, 0), mat(BRASS, .3, metal=.8), DOOR); PLT = box((.42, .012, .1), (0, -.06, .33), mat('#efe3c4', .6), LK, bev=.004); text('BINOCULARS', (0, -.07, .33), '#2a1c10', .062, LK, ext=.002)
[ball(.012, (x, .2, z), '#2a1c10', LK) for x, z in ((-.12, .1), (.12, .1))]; tube([(.2, .22, .22), (.29, .1, .24), (.31, .02, .15)], .003, '#e8e2d2', LK); tube([(.29, .1, .235), (.29, .1, .12)], .002, '#e8e2d2', LK); SP = ball((.022, .022, .026), (.29, .1, .11), '#1a1210', LK)
use('NEST_L'); LL = ball(.075, (.05, -1.8, 2.42), mat('#ffd98a', .4, 10)); tube([(.05, -1.8, 2.5), (.05, -1.95, 2.62)], .02, BRASS); KEY = area((.35, -1.55, 2.6), (-.2, .5, 1.3), 46, .7, '#ffcb8a'); RIMB = area((-2.6, 2.4, 3.2), (0, 0, 1.2), 34, 1.8, '#8fc4ff'); FACE = area((0, 0, 0), (0, 0, 1), 18, .9, '#ffdcb4')
def facelight(p, tgt, e): FACE.location = p; FACE.rotation_euler = (Vector(tgt) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); FACE.data.energy = e
use('BREATH'); BM = bpy.data.materials.new('br'); BM.use_nodes = True; nt = BM.node_tree; nt.nodes.clear(); O_ = nt.nodes.new('ShaderNodeOutputMaterial'); T_ = nt.nodes.new('ShaderNodeBsdfTransparent'); E_ = nt.nodes.new('ShaderNodeEmission'); X_ = nt.nodes.new('ShaderNodeMixShader'); L__ = nt.nodes.new('ShaderNodeLayerWeight'); L__.inputs[0].default_value = .5; C_ = nt.nodes.new('ShaderNodeMath'); C_.operation = 'MULTIPLY_ADD'; C_.inputs[1].default_value = -.16; C_.inputs[2].default_value = .13; C_.use_clamp = True
E_.inputs[0].default_value = lin('#cfe6f5'); E_.inputs[1].default_value = .8; nt.links.new(L__.outputs['Facing'], C_.inputs[0]); nt.links.new(C_.outputs[0], X_.inputs[0]); nt.links.new(T_.outputs[0], X_.inputs[1]); nt.links.new(E_.outputs[0], X_.inputs[2]); nt.links.new(X_.outputs[0], O_.inputs[0])
PF = [ball(1, (0, 0, -90), BM) for _ in range(5)]
def breath(*a, **k): pass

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
BKEY = area((-.1, -.5, 1.9 - 28.15), (0, 1.6, .9 - 28.15), 75, .7, '#ffcf92'); BRIM = area((-3.5, 4.5, 4.5 - 28.15), (0, 1, 1 - 28.15), 260, 2.5, '#8fc4ff')

# ---------------------------------------------------------------- the inquiry room, morning light
use('COURT'); WOOD_ = mat('#9a5f30', .5, noise=.12); box((9, .1, 5), (0, 3.4, 2.5), mat('#efd9ac', .9), bev=0); box((9, .12, 1.7), (0, 3.33, .85), WOOD_, bev=0); box((9, 9, .1), (0, 0, -.05), mat('#a34a3a', .9, noise=.08), bev=0); box((9, .2, .12), (0, 3.28, 1.74), mat('#7a4722', .5))
for x in [-4 + 1.0 * i for i in range(9)]: box((.8, .05, 1.2), (x, 3.25, .85), mat('#b0713a', .5, noise=.1), bev=.03)
for x in (-1.75, 1.75): box((1.25, .06, 2.5), (x, 3.32, 3.1), mat('#fff4d6', .6, 3.4), bev=0); [box((.07, .12, 2.6), (x + a, 3.27, 3.1), '#f6efe0') for a in (-.62, 0, .62)]; [box((1.35, .12, .07), (x, 3.27, 1.85 + b), '#f6efe0') for b in (0, .85, 1.7, 2.5)]
cyl(.36, .06, (0, 3.28, 3.1), mat('#7a4722', .4), rot=(pi / 2, 0, 0)); cyl(.3, .07, (0, 3.26, 3.1), mat('#fffaf0', .5), rot=(pi / 2, 0, 0), bev=.005); CH_ = [box((.022, .01, l), (0, 3.21, 3.1), '#1a1210', bev=0) for l in (.22, .3)]; [setattr(o, 'rotation_euler', (0, a, 0)) for o, a in zip(CH_, (.9, 2.4))]
box((3.6, .8, .1), (0, .75, 1.02), mat('#7a4722', .35)); box((3.4, .7, 1.0), (0, .78, .5), WOOD_, bev=.03); [box((.34, .26, .03 + .02 * i), (x, .62, 1.09), mat('#fff8e6', .8), rot=(0, 0, r), bev=.005) for i, (x, r) in enumerate(((-1.1, .2), (.15, -.1), (1.1, .15)))]; cyl(.05, .1, (.62, .55, 1.12), mat('#1a2238', .2)); tube([(.62, .55, 1.15), (.72, .6, 1.42)], .008, '#ffffff')
area((-2.5, -2.4, 3.4), (0, 1, 1.5), 210, 2.2, '#fff0d8'); area((2.8, 1.5, 3.8), (0, .8, 1.4), 130, 1.4, '#ffe6bc'); CAPO = empty(); q = CAPO; dome(1, mat('#26375a', .95, noise=.12), q).scale = (.17, .17, .12); torus(.165, .03, (0, 0, 0), mat('#1d2a46', .95), q)

# ---------------------------------------------------------------- directing
def scene(*n): show('HANDS', *n)
def view(pos, tgt, lens=23, roll=0, t=0., hand=.008, f=8., dof=None): look(cam, pos, tgt, lens, roll, t, hand, dof); cam.data.dof.aperture_fstop = f; bpy.context.view_layer.update(); HR.off(); HL.off(); cam.matrix_basis
def talk(i, t, amp=1.):
    """mouth opening from the word timings"""
    for w, a, b in TL[i]['words']:
        u = t - TL[i]['at']
        if a - .03 <= u <= b + .04: n = max(1, round(len(norm(w)) / 3)); return amp * (.25 + .6 * abs(math.sin(pi * n * cl((u - a) / max(.05, b - a)))))
    return 0.
def face(a, b): return math.atan2(b[0] - a[0], -(b[1] - a[1]))
def night(e=.62, top='#0d3d6b', bot='#3f86a0'): world(top, bot, e)
OUT = ('SEA', 'BERG', 'NIGHT_L', 'SHIP', 'NEST', 'NEST_L', 'BREATH')
HIT = S_(14) + .55; SEE = A(7) - .1   # the ice touches at HIT
def ice(t):
    """where the iceberg is, and how far the ship has swung"""
    if t < SEE - 4: berg(0, 3500, 0); STR.rotation_euler = (0, 0, 0); return
    k = cl((t - SEE + 1.2) / (HIT - SEE + 1.2)); tr = ss(t, S_(12), HIT); d = lerp(520, 36, k ** .92); x = lerp(3, 23, tr ** 1.5); lit = ss(d, 230, 60)
    if t > HIT: d = 36 - 21 * (t - HIT); x = 23 + 11 * ss(t, HIT, HIT + 1.7)
    berg(x, d, lit, .4 + .1 * tr); STR.rotation_euler = (0, 0, -.35 * ss(t, S_(12) + .5, HIT + 3))
def rail(t, z=0, dx=.4, sh=0.):
    """both hands resting on the rim in front of you"""
    I = cam.matrix_basis.inverted(); j = .004 * math.sin(t * 34) * sh
    for h in (HR, HL): x = h.sg * dx; h.pose(I @ V(x + j, math.sqrt(R0 * R0 - x * x) - .02, 1.215 + .004 * math.sin(t * 2)), (.1, h.sg * .25, -h.sg * .1), .62, (h.sg * .62, -1.0, -.1), k=1.75)
P0 = (.12, .35, 1.68)  # your eyes when you face forward
def fwd(t, tgt=(0, 60, -9), lens=23, pos=P0, roll=0, br=True, f=11): view(pos, tgt, lens, roll, t, f=f, dof=(0, 40, 0)); breath(t, (pos[0], pos[1] + .55, pos[2] - .3), (0, .8, .1), .8 if br else .001)
LP, CP = Vector((-.62, -.3, 0)), Vector((.52, .92, 1.66))  # Lee, and you looking back at him with the ship behind
def lee(t, i=None, amp=1., look_=(0, 0), **k):
    d = dict(head=(0, .04, 0), lid=.2, brow=(.4, 0), mouth=None); d.update(k); sm = d.pop('smile', .2); wd = d.pop('wide', .13); o = talk(i, t, amp) if i is not None else 0; d['mouth'] = d['mouth'] or dict(open=o, smile=sm, wide=wd); a = d.pop('rz', None); p = d.pop('at', LP)
    LE.pose(loc=p, rz=face(p, cam.location) if a is None else a, t=t, look=look_, **d)
def back_(t, zoom=0., tgt=(-.45, -.3, 1.6), lens=23, roll=0): view(CP.lerp(Vector((-.1, .35, 1.66)), zoom), tgt, lens, roll, t, f=3.2, dof=(-.6, 0, 1.6)); facelight((.9, .9, 2.3), (-.6, -.3, 1.6), 24); breath(t + .7, (-.42, .15, 1.38), (.35, .4, .05), .7)

def s0(t, l, d, u):
    scene('MAST', 'LEE'); world('#1a2a40', '#1a2a40', .35); v = 1.05; z = -.75 + 1.5 * u + .05 * abs(math.sin(l * pi * v)); view((0, -.42, z), (0, .34, z + 2.6), 20, .03 * math.sin(l * pi * v), t, f=6, dof=(0, .3, 3.2))
    LE.root.parent = FLIP; LE.pose(loc=(0, 0, -.0), rz=.0, t=t, head=(.12 * math.sin(t * 2), -.05, .08), lid=.1, brow=(.5, .5), mouth=dict(open=talk(0, t, 1.15), smile=.25, wide=.14), L=(-.6, -.5, 1.5), R=(.6, -.5, 1.5))
    for h, ph in ((HR, 0), (HL, .5)):  # hand over hand on the rungs
        c = l * v * .5 * 2 / 2 + ph; n = math.floor(c); q = c - n; g = lambda m: -3 + .42 * (round((z + 1.05 + 3) / .42 - (c - m) * 0) + 0)
        zc = z + .62 + .42 * (.5 - q) + (0 if q < .75 else .42 * ss(q, .75, 1)); w = Vector((h.sg * .15, .74 - .1 * math.sin(pi * cl((q - .75) / .25)), zc)); zr = -3 + .42 * round((zc + 3) / .42); w.z = lerp(zr, zc, 0 if q < .75 else .8)
        p = cam.matrix_basis.inverted() @ (w + V(0, -.05, -.02)); rr = (cam.matrix_basis.to_3x3().inverted() @ Euler((pi / 2 - .25, 0, 0)).to_matrix()).to_euler(); h.pose(p, (rr.x - pi / 2 + .2, rr.y, rr.z), .92, (h.sg * .42, -.9, .1))
def s1(t, l, d, u):
    scene(*OUT, 'LEE', 'SYM'); night(); ice(t); k = ss(l, 0, .5); P = Vector((.18, 1.0, 1.05)).lerp(Vector((.3, .98, 1.66)), k); view(P, (-.12, -.7, lerp(1.95, 1.62, k)), 20, 0, t, f=3.2, dof=(0, -.5, 1.6)); facelight((.6, .8, 2.3), (0, -.6, 1.6), 24); breath(t, (.22, -.1, 1.4), (.2, .4, .05), .7)
    p = (.3, -.5, 0); y = ss(t, W(1, 'keep') - .15, W(1, 'keep') + .15); SY.pose(loc=p, rz=face(p, P), t=t, head=(.05 * math.sin(t * 4), .03 + .06 * y, .06 * math.sin(t * 3)), lid=lerp(.12, .2, y), brow=(.7 - .3 * y, .6 * y), mouth=dict(open=talk(1, t), smile=lerp(.7, 0, y), wide=.13), R=(lerp(.45, .34, y), -.42, lerp(1.02, 1.42, y)), Rr=(0, 0, 0))
    lee(t, at=Vector((-.72, -.62, 0)), look_=(.35, 0), head=(.35, 0, 0), smile=.1)
def s2(t, l, d, u):
    b, p, y = W(2, "That's") - .2, W(2, "That's", 1) - .2, W(2, 'You') - .15; scene(*OUT, 'LEE'); night(); ice(t); receiver(0); q = bell(t, (b + .45,)); rope((-.6, 1.24, 1.45))
    if t < b or t >= y:
        z = 0 if t < b else .35 * ss(t, y, E(2)); back_(t, z); th = ss(t, W(2, 'three') - .2, W(2, 'three')) * (1 - ss(t, W(2, "That's", 2) - .1, W(2, "That's", 2) + .15)); lee(t, 2, smile=.3, head=(.04 * math.sin(t * 5), .03, .05 * math.sin(t * 3.3)), brow=(.6 + .5 * th, .2), R=(lerp(.4, .5, th), -.45, lerp(.75, 1.55, th)))
    elif t < p: k = ss(t, b, p); LE.root.location = (0, 60, -60); view((.05, -.15, 1.62), Vector((-.62, 1.28, 2.2)), lerp(30, 34, k), 0, t, f=4, dof=(-.6, 1.2, 2.2)); breath(t, (0, 9, 9), (0, 0, 0), .001); facelight((.2, .2, 2.0), (-.62, 1.28, 2.2), 14)
    else: k = ss(t, p, y); LE.root.location = (0, 60, -60); view((.1, -.1, 1.6), PH.location, lerp(29, 34, k), 0, t, f=4, dof=PH.location); breath(t, (0, 9, 9), (0, 0, 0), .001); facelight((.0, .1, 2.1), PH.location, 14)
def s3(t, l, d, u):
    scene(*OUT); night(); ice(t); receiver(0); bell(t); rope((-.6, 1.24, 1.45)); o = ss(l, .1, .55); DOOR.rotation_euler = (0, 0, -1.9 * o); view((-.28, .1, 1.62), LK.location + V(0, 0, -.02), 27 + 2 * u, 0, t, f=4, dof=LK.location); facelight((-.1, .1, 2.2), LK.location, 16); breath(t, (0, 9, 9), (0, 0, 0), .001)
    r = ss(l, .55, .85); x = .06 * math.sin(l * 9) * r; HR.pose((lerp(.35, .05, r) + x, lerp(-.5, -.1, r), lerp(-.55, -.92, r)), (.15, .1, -.2), .25, (.4, -.8, .1), spread=.12); SP.location.z = .11 - .05 * abs(math.sin(l * 4))
def s4(t, l, d, u): scene(*OUT, 'LEE'); night(); ice(t); a, n = W(4, 'We') - .1, W(4, 'They') - .1; back_(t, .25 * u); k = ss(t, n, n + .25); lee(t, 4, head=(.12 * math.sin(t * 3.2) if t < a else .05 * math.sin(t * 2), .02, .1 * k), lid=lerp(.2, .42, k), brow=(.3, -.3 * k), smile=lerp(.0, -.35, k), look_=(.0, .0), L=(-.55, -.4, lerp(.8, 1.12, k)), R=(.55, -.4, lerp(.8, 1.12, k)))
def s5(t, l, d, u): scene(*OUT); night(); ice(t); bell(t); rope((-.6, 1.24, 1.45)); receiver(0); fwd(t, (lerp(-4, 3, ss(u)), 60, -10)); rail(t, sh=.6)
def s6(t, l, d, u):
    e = S_(6) + .35; scene(*OUT, 'LEE') if t < e else scene(*OUT); night(); ice(t); bell(t); rope((-.6, 1.24, 1.45)); receiver(0)
    if t < e: back_(t, .1 + .2 * u); k = ss(t, W(6, 'Then') - .2, W(6, 'Then')); lee(t, 6, head=(.05 * math.sin(t * 2.5), .03, .06 * k), lid=lerp(.2, .5, k), smile=lerp(.1, .9, k), brow=(.5, -.3 * k), L=(-.13, -.5, 1.02 + .02 * math.sin(t * 22)), R=(.13, -.5, 1.02 - .02 * math.sin(t * 22)))
    else: q = t - e; fwd(t, (3 - 1.2 * q, 60, -9 + .5 * q)); r = .02 * math.sin(t * 20); HR.pose((.07, -.3 + r, -.6), (.1, .5, -1.0), .35, (.5, -.8, .1)); HL.pose((-.07, -.3 - r, -.61), (.1, -.5, 1.0), .35, (-.5, -.8, .1))
def s7(t, l, d, u): scene(*OUT); night(); ice(t); bell(t); rope((-.6, 1.24, 1.45)); receiver(0); k = ss(u); fwd(t, (2, 400, lerp(-9, -20, k)), lerp(24, 46, k)); (rail(t) if u < .35 else None)
def s8(t, l, d, u): scene(*OUT, 'LEE'); night(); ice(t); back_(t, .3); k = ss(l, .1, .45); lee(t, 8, head=(-.55 * k, 0, 0), look_=(-.4 * k, 0), lid=.1, brow=(.8, .3), smile=-.1)
def s9(t, l, d, u):
    e = S_(9) + .3; scene(*OUT); night(); ice(t); receiver(0)
    if t < e: bell(t); rope((-.6, 1.24, 1.45)); fwd(t, (2, 400, -18), lerp(32, 52, ss(l, 0, e - A(9)))); r = ss(l, .0, .25); HR.pose((lerp(.4, .14, r), lerp(-.5, -.17, r), -.8), (.2, .16, -.1), (.02, .95, 1, 1) if False else (1, 1, .95, .02) if False else (.03, .95, 1, 1), (.4, -.8, .1), thumb=1.)
    else:
        q = t - e; st = (E(9) - e) / 3; H = [e + .22 + i * st * .93 for i in range(3)]; p = bell(t, H); view((-.12, .25, 1.6), (-.6, 1.28, 1.98), 25, .04 * math.sin(t * 9), t, .014, f=5, dof=(-.6, 1.2, 2)); facelight((.2, .2, 1.9), (-.62, 1.28, 2.1), 16); breath(t, (0, 9, 9), (0, 0, 0), .001)
        y = max([math.exp(-abs(t - h) * 9) for h in H]); w = Vector((-.5, 1.12, 1.66 - .16 * y)); rope(w + V(0, 0, -.12)); c = cam.matrix_basis.inverted() @ w; HR.pose(c, (.5, 0, 1.25), .95, (.5, -.8, .05))
def phone(t, i=None, pos=(.3, .3, 1.64), z=0.):
    bell(t); rope((-.6, 1.24, 1.45)); view(pos, (lerp(9, 7, z), 40, -7), 22, 0, t, f=9, dof=(0, 30, 0)); breath(t, (.3, .95, 1.36), (0, .7, .1), .7)
    c = Vector((.17, -.2, -.6)); HR.pose(c, (.9, .15, 1.25), .95, (.55, -.95, .0)); m = cam.matrix_basis @ Matrix.Translation(c + Vector((-.045, .03, -.06))) @ Euler((-pi / 2 + .5, .0, 0)).to_matrix().to_4x4() @ Euler((0, -.3, 0)).to_matrix().to_4x4(); receiver(1, m.to_translation(), m.to_euler())
def s10(t, l, d, u): scene(*OUT); night(); ice(t); phone(t)
def s11(t, l, d, u): scene(*OUT); night(); ice(t); phone(t, z=u); HL.pose((-.2, -.25, -.7), (.1, .1, .1), (1, 1, .95, .03)[::1], (-.45, -.85, .1), thumb=1.)
def s12(t, l, d, u): scene(*OUT); night(); ice(t); phone(t, z=1)
def s13(t, l, d, u): scene(*OUT); night(); ice(t); bell(t); rope((-.6, 1.24, 1.45)); receiver(0); fwd(t, (BG.location.x * .6, 60, -12), 24, roll=.03 * u); rail(t, sh=1)
def s14(t, l, d, u):
    c, m = W(14, 'Come') - .1, W(14, "She's", 1) - .1; h = S_(14) + .1; k = ss(t, S_(12) + .5, HIT) * .05
    if t < c or m <= t < h:
        scene(*OUT, 'LEE'); night(); ice(t); back_(t, .2 + .25 * u, roll=-k); g = t >= m; lee(t, 14, head=((-.35 if not g else .0) + .06 * math.sin(t * 9), 0, 0), look_=(-.3 if not g else 0, 0), lid=.02, brow=(1.2, .2 if not g else -.4), smile=.8 if g else -.3, wide=.15, L=(-.5, -.35, 1.3 if g else .95), R=(.5, -.35, 1.3 if g else .95))
    else:
        scene(*OUT); night(); ice(t); bell(t); rope((-.6, 1.24, 1.45)); receiver(0); a = t >= h; q = ss(t, HIT - .1, HIT + .9); SHAKE[0] = .022 * (ss(t, HIT, HIT + .15) * (1 - ss(t, HIT + 1.2, HIT + 1.9)))
        if a: chunks(t, HIT + .15); show('HANDS', 'CHUNK', *OUT); view((1.3, .1, 1.85), (max(9, BG.location.x), max(3, BG.location.y - 2), -12), 19, k * 1.2, t, .014, f=11, dof=(12, 30, -10)); SHAKE[0] = 0; HR.pose((.2, -.36, -.6), (-.3, -.1, -.12), .6, (.45, -.95, .1)); HL.pose((-.2, -.37, -.6), (-.3, .1, .12), .6, (-.45, -.95, .1))
        else: fwd(t, (BG.location.x * .7, 60, -13), 23, roll=k); SHAKE[0] = 0; rail(t, sh=1.5)
def chunks(t, t0):
    for i, (o, x, y, r, k) in enumerate(CH): q = max(0, t - t0 - .9 * r); z = -2 - 4.9 * q * q * .8; o.location = (x + 3 * (1 - cl(q / 1.3)), y, max(-12.9 + k * .4, z) if q > 0 else 40); f = cl(q / 1.3); o.rotation_euler = (5 * f * r, 4 * f, 3 * r)
def s15(t, l, d, u): scene(*OUT, 'CHUNK'); night(); ice(t); chunks(t, HIT + .15); bell(t); receiver(0); rope((-.6, 1.24, 1.45)); view((.45, .95, 1.72), (3.6, 21, -13), lerp(25, 31, ss(u)), 0, t, .012, f=9, dof=(4, 20, -13)); breath(t, (0, 9, 9), (0, 0, 0), .001); HR.pose((.25, -.36, -.6), (-.35, -.1, -.12), .55, (.5, -.95, .1)); HL.pose((-.25, -.36, -.6), (-.35, .1, .12), .55, (-.5, -.95, .1))
def s16(t, l, d, u): scene(*OUT, 'LEE', 'CHUNK'); night(); ice(t); chunks(99, 0); back_(t, .3 + .1 * u); w = ss(l, .1, .5); lee(t, None, head=(.03 * math.sin(t * 4), -.08, .06 * math.sin(t * 5)), lid=lerp(.3, .75, w), brow=(1.0, -.6), mouth=dict(open=.35 + .3 * abs(math.sin(t * 11)), smile=1., wide=.16), bob=.02 * abs(math.sin(t * 11)), R=(.18 + .12 * math.sin(t * 5), -.62, 1.78))
def s17(t, l, d, u): scene(*OUT, 'CHUNK'); night(); ice(HIT + 60); chunks(99, 0); bell(t); view((-.95, .7, 1.7), (1.8, -40, lerp(-1, -4, u)), lerp(23, 27, ss(u)), 0, t, f=9, dof=(0, -40, 0)); breath(t, (-.7, .1, 1.35), (.15, -.7, .1), .7)
def s18(t, l, d, u): scene(*OUT, 'LEE', 'CHUNK'); night(); ice(HIT + 60); chunks(99, 0); back_(t, .35 + .1 * u); lee(t, 18, head=(.04 * math.sin(t * 3), .02, 0), lid=.25, brow=(.1, .5), smile=-.35)
def s19(t, l, d, u): scene(*OUT, 'LEE', 'CHUNK'); night(.5); ice(HIT + 60); chunks(99, 0); back_(t, .3 + .2 * ss(u), roll=.1 * ss(u, .1, 1)); k = ss(t, S_(19), S_(19) + .4); lee(t, 19, head=(-.45 * (1 - k), .05 + .12 * k, -.12), look_=(-.3 * (1 - k), -.25 * k), lid=lerp(.12, -.05, k), brow=(1.1, -.7), smile=-.6, wide=.1)
def s20(t, l, d, u):
    o = S_(20) + 1.7; fl = 1. if t < o else (0 if t > o + .75 else (.9 if math.sin(t * 47) > .2 else .12)); e = S_(20) + .25; scene('SEA', 'NIGHT_L', 'SHIP', 'BOAT', 'BOAT_P'); night(.5); STR.rotation_euler = (0, 0, 2.2); lights(fl); BO.location = (0, 0, -28.07 + .04 * math.sin(t * 1.5)); BO.rotation_euler = (.015 * math.sin(t * 1.3), .02 * math.sin(t * 1.1), 0); z = -28.15
    SH.location = (-78, 235, -6 - 2.5 * u); SH.rotation_euler = (-.13 - .03 * u, 0, pi / 2 + .22)   # bow to the left, going down by the head
    rw = l * 2 * pi / 2.2; f = math.sin(rw); g = math.cos(rw); k = 1. if t >= e else 0.; q = min(1, max(0, (t - e) / 4))
    if k: HI.pose(loc=(0, -9, z - 9), t=t); HR.pose((.25, -.5, -.72), (-.3, -.1, -.12), .6, (.45, -.95, .1)); HL.pose((-.25, -.5, -.72), (-.3, .1, .12), .6, (-.45, -.95, .1)); view(V(.0, 1.6, z + 1.75), V(12 + 3 * q, 235, -4), 21 + 2.5 * q, .025 * math.sin(t * 1.1), t, f=11, dof=(0, 60, z)); OAR.location = (0, -20, 0); LA.pose(loc=(0, -9, z - 9), t=t); return
    view(V(.1, -.75 - .1 * f, z + 1.5), V(-.05, 8, z + 1.0), 21, .02 * math.sin(t * 1.1), t, f=3.5, dof=(0, 1.2, z + 1.5))
    HI.pose(loc=(-.55, 1.5, z - .5), rz=face((-.55, 1.5), cam.location), sit=True, t=t, head=(.05 * math.sin(t * 5), .05, 0), lid=.05, brow=(.6, .9), mouth=dict(open=talk(20, t, 1.25), smile=-.3, wide=.15), R=(.5, -.5, 1.2 + .1 * f), L=(-.4, -.4, .9), feet=[(-.15, -.45, 0), (.15, -.45, 0)])
    LA.pose(loc=(.72, 2.0, z - .62), rz=face((.72, 2.0), cam.location) + 2.3 * ss(t, e - .3, e + .4), t=t, head=(0, .08, 0), lid=.25, brow=(.9, -.8), mouth=dict(open=0, smile=-.6, wide=.09), L=(-.12, -.4, 1.05), R=(.12, -.4, 1.05))
    OAR.location = (.55, .02 - .16 * f, .98 + .05 * g); OAR.rotation_euler = (0, .16 + .06 * g, .1 * f); [h.pose(cam.matrix_basis.inverted() @ (BO.matrix_basis @ (OAR.matrix_basis @ Vector((x, -.03, .02)))), (-.1, 0, 0), .9, (h.sg * .5, -.9, .1)) for h, x in ((HR, -.28), (HL, -.68))]
def court(t, z): scene('COURT', 'COURT_P'); world('#fff0d8', '#d8c0a0', .75); view(V(.1, -1.55, 1.62).lerp(V(.02, -.95, 1.64), z), (0, .9, 1.62), 25, 0, t, .006, f=3.5, dof=(0, 1.3, 1.6)); s.view_settings.exposure = .55; r = .01 * math.sin(t * 6); CAPO.scale = (.62, .62, .62); CAPO.location = cam.matrix_basis @ Vector((0, -.42 + r, -.66)); CAPO.rotation_euler = (.5, 0, .1); HR.pose((.13, -.41 + r, -.64), (.1, .5, -.5), .75, (.5, -.85, .1)); HL.pose((-.13, -.41 + r, -.64), (.1, -.5, .5), .75, (-.5, -.85, .1))
def s21(t, l, d, u):
    court(t, .5 * ss(u)); k = ss(t, W(21, 'how') - .2, W(21, 'how') + .1); JU.pose(loc=(0, 1.75, .12), rz=0, t=t, lean=.1 * k, head=(.04 * math.sin(t * 3), .02, .06 * math.sin(t * 2)), lid=.25, brow=(.3 + .5 * k, .3), mouth=dict(open=talk(21, t), smile=0, wide=.12), L=(-.35, -.58, .98), R=(lerp(.35, .42, k), -.6, lerp(.98, 1.25, k)))
    for i, c in enumerate(EXT): c.pose(loc=((-1.12, 1.12)[i], 2.2, .05), rz=(.35, -.35)[i], t=t, head=(0, .12, 0), look=(0, -.3), lid=.4, brow=(.2, 0), mouth=dict(smile=0, wide=.1), L=(-.3, -.55, 1.0), R=(.2 + .04 * math.sin(t * 9), -.55, 1.0))
def s22(t, l, d, u):
    court(t, .5 + .5 * ss(u)); k = ss(t, W(22, 'get') , W(22, 'get') + .35); JU.pose(loc=(0, 1.75, .12), rz=0, t=t, lean=.1 * (1 - k), head=(0, .02 + .1 * k, 0), look=(0, -.12 * k), lid=lerp(.1, .3, k), brow=(lerp(.9, .5, k), -.7 * k), mouth=dict(open=.22 * (1 - ss(k, .6, 1)), smile=-.45 * k, wide=.09), L=(-.35, -.58, .98), R=(.35, -.58, .98))
    for i, c in enumerate(EXT): c.pose(loc=((-1.12, 1.12)[i], 2.2, .05), rz=(.35, -.35)[i], t=t, head=(0, .12 * (1 - k), 0), look=(0, -.3 * (1 - k)), lid=lerp(.4, .05, k), brow=(.2 + .9 * k, -.3 * k), mouth=dict(open=.12 * k, smile=-.2 * k, wide=.08), L=(-.3, -.55, 1.0), R=(.2, -.55, 1.0))
L_ = len(TL); END = E(L_ - 1); CUT = [(A(i), globals()[f's{i}']) for i in range(L_)]
SUB = [W(2, "That's") - .2, W(2, "That's", 1) - .2, W(2, 'You') - .15, S_(6) + .35, S_(9) + .3, W(14, 'Come') - .1, W(14, "She's", 1) - .1, S_(14) + .1, HIT + .6, S_(20) + .6, S_(20) + 2.6]
lights(1); receiver(0); RESET = freeze()
def frame(f):
    RESET(); s.view_settings.exposure = 1.1; lights(1); SHAKE[0] = 0.; [setattr(o, 'location', (0, 0, -90)) for o in PF]
    t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .6) * FPS) for a, b in zip(pts, pts[1:])]
    if m == 'list': print(','.join(map(str, fs))); fs = []
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
