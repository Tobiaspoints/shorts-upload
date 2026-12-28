"""Music story: the rapper who sent fakes. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit import *
from parts import *
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'title.ttf')
TJ = json.load(open(sys.argv[1])); TL = TJ['lines']; FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 9); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s.view_settings.exposure = 1.55
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
SKIN, DK = '#8f5d3f', '#1d1a22'
STEEL = mat('#c9d0d8', .36, metal=.82)

# ---------------------------------------------------------------- people
def nose_of(c): return min((o for o in c.head.children if o.type == 'MESH' and abs(o.location.x) < .01 and abs(o.location.z + .07) < .01), key=lambda o: o.location.y)
def mask(par, c):
    """Metal face plate wrapped round the character's head, with eye holes and a mouth slot."""
    n, m = 84, 76; v = []; f = []
    for i in range(m + 1):
        z = lerp(-.5, .40, i / m)
        for k in range(n + 1):
            a = lerp(-1.25, 1.25, k / n); Ax, By = c.rad(z); x = (Ax + .045) * math.sin(a); y = -(By + .06) * math.cos(a)
            y -= .13 * math.exp(-(x / .055) ** 2) * ss(z, -.17, -.12) * (1 - ss(z, -.06, .22)) + .035 * math.exp(-((z - .27) / .05) ** 2) + .03 * math.exp(-((abs(x) - .27) / .09) ** 2 - ((z + .1) / .08) ** 2)
            v.append((x, y, z))
    for i in range(m):
        for k in range(n):
            q = i * (n + 1) + k; X = sum(v[j][0] for j in (q, q + 1, q + n + 1, q + n + 2)) / 4; Z = lerp(-.5, .40, (i + .5) / m)
            e = ((abs(X) - .175) / .125) ** 2 + ((Z - .1 + .25 * (.175 - abs(X)) * 0) / .088) ** 2 < 1
            mo = abs(X) < .15 and abs(Z + .29) < .022
            if not (e or mo): f.append((q, q + 1, q + n + 2, q + n + 1))
    o = add(mesh(v, f, STEEL), par=par); d = o.modifiers.new('s', 'SOLIDIFY'); d.thickness = .035; d.offset = 1; u = o.modifiers.new('u', 'SUBSURF'); u.levels = u.render_levels = 1
    for x in (-1, 1): ball(.028, (x * .4, -.29, .26), STEEL, o); ball(.028, (x * .34, -.27, -.36), STEEL, o)
    return o
def beanie(c, col):
    o = cap_hair(c.head, col); o.scale = (.53, .505, .585); lathe([(.5, .0), (.545, .03), (.545, .11), (.5, .15)], (0, .01, .27), mat(col, .95, noise=.1), c.head, sc=(1, .94, 1)); return o
def hood(c, col):
    lathe([(.42, -.6), (.38, -.5), (.27, -.42), (.2, -.36)], (0, .05, c.nz + .5), mat(col, .95, noise=.08), c.body, sc=(1, .95, 1))
    for x in (-.07, .07): tube([(x, -.27, c.nz - .1), (x * 1.1, -.31, c.nz - .24)], .012, '#d8d2c2', c.body)
def doom(fat=1.12, tall=1.05, top='#4b5a35', hat='#3b3f46', sk=SKIN, on=True):
    c = Char(skin=sk, top=top, legs='#4a4438', shoe='#2a2725', fat=fat, tall=tall, eye='#3a2416'); hood(c, top); beanie(c, hat); c.nose = nose_of(c); c.mask = mask(c.head, c); c.on = on; return c
def young(top, hat=None, **k):
    c = Char(skin=SKIN, top=top, legs='#3f506e', shoe='#e8e2d4', eye='#3a2416', **k); hood(c, top); c.hair = '#15100d'
    if hat: beanie(c, hat)
    else: cap_hair(c.head, '#15100d'); tufts(c.head, '#15100d', [(x * .13, -.2 + abs(x) * .05, .5, .7) for x in (-2, -1, 0, 1, 2)] + [(x * .14, .05, .56, .8) for x in (-2, -1, 0, 1, 2)])
    for b in c.brows: b.data.materials[0] = mat('#15100d', .7)
    return c
def P(c, **k):
    c.pose(**k)
    if hasattr(c, 'mask'):
        on = c.on; c.mask.hide_render = not on
        for o in c.mask.children: o.hide_render = not on
        c.nose.hide_render = on
        for b in c.brows: b.hide_render = on
        if on:
            for o, _ in c.mo: o.hide_render = True
def gone(*cs):
    for c in cs: c.root.location = (0, 60, -20)

# ---------------------------------------------------------------- props
def mic(h=1.62):
    e = empty(); cyl(.24, .04, (0, 0, .02), mat('#222226', .4), e); cyl(.018, h, (0, 0, h / 2), mat('#8b9097', .3, metal=.9), e, bev=0)
    q = empty((0, 0, h), e); q.rotation_euler = (.9, 0, 0); cyl(.035, .24, (0, 0, .06), mat('#26262b', .4), q, r2=.05); ball(.075, (0, 0, .22), mat('#9aa0a8', .35, metal=.8), q); return e
def pumpkin(loc, k=.3, lit=True, face=True, rz=0):
    e = empty(loc); e.rotation_euler = (0, 0, rz)
    for i in range(9): a = 2 * pi * i / 9; ball((.52 * k, .52 * k, .72 * k), (.5 * k * math.cos(a), .5 * k * math.sin(a), .7 * k), mat('#e07a1c', .5), e)
    tube([(0, 0, 1.3 * k), (.05 * k, 0, 1.55 * k), (.2 * k, 0, 1.7 * k)], .1 * k, '#5b6b2c', e)
    if face:
        g = mat('#ffd25a', .5, 5 if lit else .6)
        for x in (-1, 1): add(mesh([(x * .38 * k - .2 * k, -1.0 * k, .78 * k), (x * .38 * k + .2 * k, -1.0 * k, .78 * k), (x * .38 * k, -.99 * k, 1.12 * k)], [(0, 1, 2)], g, False), par=e).modifiers.new('s', 'SOLIDIFY').thickness = .06 * k
        add(mesh([(-.5 * k, -1.0 * k, .55 * k), (-.2 * k, -1.03 * k, .32 * k), (.2 * k, -1.03 * k, .32 * k), (.5 * k, -1.0 * k, .55 * k), (.15 * k, -1.04 * k, .5 * k), (-.15 * k, -1.04 * k, .5 * k)], [(0, 1, 2, 3, 4, 5)], g, False), par=e).modifiers.new('s', 'SOLIDIFY').thickness = .06 * k
    return e
def record(par=None, lab='#c94b2f'):
    e = empty(par=par); cyl(.33, .014, (0, 0, 0), mat('#131217', .22), e, bev=.004); cyl(.11, .018, (0, 0, 0), mat(lab, .6), e, bev=0); box((.05, .02, .004), (.05, .03, .01), '#f2e6c8', e, bev=0); return e
def vis(o, on):
    for x in [o] + list(o.children_recursive): x.hide_render = not on
def beam(p, q, r, col, e):
    """Fake light cone: soft emissive see-through."""
    p, q = Vector(p), Vector(q); d = q - p; o = cyl(.08, d.length, (p + q) / 2, 'x' and mat(col, 1), bev=0, r2=r); o.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler()
    m = bpy.data.materials.new('beam'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); O = nt.nodes.new('ShaderNodeOutputMaterial'); T = nt.nodes.new('ShaderNodeBsdfTransparent'); Em = nt.nodes.new('ShaderNodeEmission'); Mx = nt.nodes.new('ShaderNodeMixShader')
    Em.inputs[0].default_value = lin(col); Em.inputs[1].default_value = e; L = nt.nodes.new('ShaderNodeLayerWeight'); L.inputs[0].default_value = .5; Mth = nt.nodes.new('ShaderNodeMath'); Mth.operation = 'MULTIPLY_ADD'; Mth.inputs[1].default_value = -.1; Mth.inputs[2].default_value = .08; Mth.use_clamp = True
    nt.links.new(L.outputs[1], Mth.inputs[0]); nt.links.new(Mth.outputs[0], Mx.inputs[0]); nt.links.new(T.outputs[0], Mx.inputs[1]); nt.links.new(Em.outputs[0], Mx.inputs[2]); nt.links.new(Mx.outputs[0], O.inputs[0])
    o.data.materials.clear(); o.data.materials.append(m); o.visible_shadow = False; return o
def spot(loc, tgt, e, col='#ffffff', ang=.5):
    l = bpy.data.lights.new('sp', 'SPOT'); l.energy = e; l.color = lin(col)[:3]; l.spot_size = ang; l.spot_blend = .35; l.shadow_soft_size = .12
    o = add(l, loc); o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def skyline(y, n=11, seed=1, z0=0, col='#2a3050'):
    R = random.Random(seed)
    for i in range(n):
        w = R.uniform(1.3, 2.2); h = R.uniform(4, 11); x = (i - n / 2) * 1.9 + R.uniform(-.3, .3); box((w, 1.4, h), (x, y + R.uniform(0, 2), z0 + h / 2), mat(shade(col, R.uniform(.75, 1.2)), .9), bev=.05)
        for a in range(int(w / .42)):
            for b in range(int(h / .62)):
                if R.random() < .36: box((.17, .04, .26), (x - w / 2 + .3 + a * .42, y - .74 + 0, z0 + .5 + b * .62), mat(R.choice(['#ffcf73', '#ffdf9c', '#9fc4ff']), .5, 2.2), bev=0)

# ---------------------------------------------------------------- sets
use('STAGE')
box((16, 8, 1.0), (0, 3.6, .5), mat('#2b2028', .5, noise=.1), bev=.03); box((30, 20, .1), (0, -6, -.05), mat('#17131c', .9), bev=0)
for i in range(26): cyl(.24, 12, (-6 + i * .48, 6.2 + .12 * (i % 2), 6.9), mat('#7d1f2c' if i % 2 else '#6a1825', .9), bev=0)
for x in (-1, 1):
    for z in (1.6, 2.65): box((1.0, .9, 1.0), (x * 2.35, 3.6, z - .1), mat('#1c1c21', .6), bev=.04); cyl(.36, .06, (x * 2.35, 3.12, z - .1), mat('#3a3a42', .5), rot=(pi / 2, 0, 0)); ball((.13, .06, .13), (x * 2.35, 3.09, z - .1), '#55555f')
SM = mic(); SM.location = (.0, .75, 1.0)
SB1 = beam((-2.6, 2.6, 7), (-.1, 1.5, 1.0), 1.0, '#ffe2a0', 1.0); SB2 = beam((2.6, 2.6, 7), (.1, 1.5, 1.0), 1.0, '#8fd0a0', 1.0)
SL = [spot((-2.6, -1.5, 7), (0, 1.4, 1.8), 1500, '#ffe8c0', .42), spot((2.6, 3.6, 7), (0, 1.4, 1.8), 1300, '#86e0a2', .5)]; area((0, -5, 5), (0, 1, 1.5), 200, 4, '#c8d0ff'); CFL = area((-1.5, -8.5, 4.6), (0, -2.6, 1.6), 0, 2.5, '#ffd9b8'); area((0, 5, 4.4), (0, 6.2, 3), 90, 4, '#ff7a6a')
pumpkin((1.32, .35, 1.0), .19, rz=-.2)
CR = []
for i in range(13):
    c = villager(i + 40, False); r = i // 5; c.home = (-1.55 + (i % 5) * .78 + (.36 if r % 2 else 0), -1.75 - r * .95, -1.12 - .06 * r); CR.append(c)
FK = doom(fat=1.32, tall=.92, top='#5c4a35', hat='#54404a', sk='#eeb08a'); RD = doom()
TOM = [ball(.09, (0, 0, -9), mat('#c8372b', .35)) for _ in range(5)]; CUP = [cyl(.07, .2, (0, 0, -9), mat('#d43a3a', .5), r2=.09) for _ in range(4)]; HM = mask(None, RD)

use('HOME')
room(4.6, 2.2, 3.3, '#5d6f6a', '#6f4a30', beams=False); area((-1.6, -3, 2.9), (0, 0, 1.2), 90, 1.4, '#ffcf9a'); tvl = area((.2, -1.7, .9), (0, 0, 1.3), 55, .8, '#9fd8ff')
ch = empty(); G = mat('#8c3f36', .9, noise=.1); box((1.35, 1.0, .5), (0, .1, .35), G, ch, bev=.12); box((1.35, .34, 1.3), (0, .55, .95), G, ch, bev=.14); [box((.32, 1.05, .8), (x * .68, .1, .5), G, ch, bev=.14) for x in (-1, 1)]
HD = doom(); MUG = empty(); cyl(.085, .17, (0, 0, 0), '#efe6d0', MUG); tube([(.08, 0, .05), (.15, 0, .03), (.15, 0, -.04), (.08, 0, -.05)], .016, '#efe6d0', MUG)
box((.8, .5, .06), (1.35, 1.5, .85), WOOD); cyl(.05, .8, (1.35, 1.5, .42), WOOD, bev=0); cyl(.04, .4, (1.35, 1.5, 1.05), '#b08a4a', bev=0); cyl(.3, .36, (1.35, 1.5, 1.42), mat('#ffdf9a', .9, 1.8), r2=.17); area((1.35, 1.3, 1.5), (0, 0, 1), 40, .4, '#ffcf8a')
pumpkin((-1.6, 1.4, 0), .24, rz=.4)
for i, (x, z, c) in enumerate(((-1.2, 2.2, '#c98a3a'), (-.35, 2.35, '#7fa06a'), (.45, 2.2, '#6d8fa8'))): box((.62, .05, .62), (x, 2.13, z), mat(c, .8), bev=.01); r = record(); r.location = (x, 2.08, z); r.rotation_euler = (pi / 2, 0, 0); r.scale = [.78] * 3
TV = empty((.1, -2.15, .0)); box((1.25, .7, .95), (0, 0, .48), mat('#3a3038', .5), TV, bev=.06)

use('BED')
room(4.6, 2.2, 3.2, '#7a5f86', '#7c5434', beams=False); BW1 = window(1.35, 2.1, 1.95, 1.0, 1.2, '#26315c', 1.0)
BL = [area((-2, -3, 2.9), (0, 0, 1.2), 150, 1.4, '#ffd3a0'), area((2.2, -1.6, 2.4), (0, 0, 1.2), 50, 1, '#8fa0ff')]; HL = spot((3.4, -3.4, 1.6), (0, 2, 1.4), 0, '#fff4d0', .7)
box((2.5, .75, .1), (0, -.72, .82), mat('#8a5a34', .7, noise=.1), bev=.03); [box((.1, .6, .8), (x, -.72, .4), DARK) for x in (-1.15, 1.15)]
MP = empty((0, -.78, .9)); box((.62, .46, .12), (0, 0, .04), mat('#d9d3c4', .5), MP, bev=.025); PADS = [box((.085, .085, .03), (-.2 + (i % 4) * .11, -.13 + (i // 4) * .1, .11), mat('#4a4a52', .6), MP, bev=.01) for i in range(12)]; box((.14, .3, .02), (.23, .0, .105), mat('#7fe08a', .4, 1.5), MP, bev=0)
TT = empty((-.78, -.74, .9)); box((.7, .52, .09), (0, 0, .02), mat('#2a2a30', .4), TT, bev=.02); RC = record(TT); RC.location = (-.03, 0, .085); RC.scale = [.72] * 3
for x in (-1.75,): 
    for z in (.4, 1.15): box((.62, .5, .72), (x, 1.5, z), mat('#24242a', .7), bev=.03); cyl(.22, .05, (x, 1.24, z - .05), mat('#4b4b55', .5), rot=(pi / 2, 0, 0))
for i in range(12): box((.05, .4, .42), (1.0 + i * .06, 1.75, .26), ['#c94b2f', '#3f7f86', '#d9a441', '#7a5ba0', '#e8e0cc'][i % 5], bev=.004)
for (x, z, c, tx) in ((-.95, 2.3, '#e0a63a', 'NYC'), (.1, 2.42, '#cc5a48', 'BEATS')): box((.72, .03, .86), (x, 2.12, z), mat(c, .9), rot=(0, .04, 0), bev=.005); text(tx, (x, 2.09, z), '#1d1420', .2 if tx == 'NYC' else .17, font=FONT)
pumpkin((1.75, 1.0, 0), .2, rz=-.5)
B1 = young('#3e6b8f', fat=1.04, tall=1.02); B2 = young('#c08a2e', '#7e2f2a', fat=.92, tall=.93)
def stool(x):
    e = empty((x, 0, 0)); cyl(.3, .1, (0, 0, .6), mat('#a03c34', .8), e, bev=.03); cyl(.035, .6, (0, 0, .3), '#6d6d74', e, bev=0); cyl(.24, .04, (0, 0, .02), '#4a4a50', e); box((.62, .1, .55), (0, .34, 1.12), mat('#a03c34', .8), e, bev=.05); [box((.05, .06, .5), (q, .36, .8), '#6d6d74', e, bev=.01) for q in (-.2, .2)]; return e
ST1, ST2 = stool(-.52), stool(.56)
def phones():
    e = empty(); tube([(.5 * math.sin(a), 0, .5 * math.cos(a) * 1.12) for a in [lerp(-1.5, 1.5, i / 12) for i in range(13)]], .03, '#24242a', e); [cyl(.13, .09, (x * .52, 0, 0), mat('#c9473f', .5), e, (0, pi / 2, 0)) for x in (-1, 1)]; return e
HP = phones()

use('LABEL')
room(4.8, 2.4, 3.6, '#b9b3a6', '#4c4f58', beams=False); area((-2, -3, 3.2), (0, 0, 1.2), 190, 1.5, '#eef2ff'); area((2, -2, 2.5), (0, 0, 1), 60, 1, '#ffd9a8')
box((3.4, 1.0, .14), (0, -.35, .92), mat('#5a3420', .35, noise=.1), bev=.04); box((3.1, .8, .85), (0, -.3, .43), mat('#4a2a1a', .5), bev=.02)
for i in range(3): box((.62, .06, .62), (-1.3 + i * 1.3, 2.3, 2.45), mat('#2a221c', .5)); r = record(lab='#caa24c'); r.location = (-1.3 + i * 1.3, 2.24, 2.45); r.rotation_euler = (pi / 2, 0, 0); r.scale = [.82] * 3; r.children[0].data.materials[0] = mat('#d6ae52', .25, metal=1)
BOSS = Char(skin='#f0c4a4', top='#2d3550', legs='#2d3550', shoe='#17130f', fat=1.45, tall=1.1, nose=1.3, jaw=1.15); cap_hair(BOSS.head, '#8d8a86'); box((.09, .03, .42), (0, -.44, BOSS.h0 + .28), mat('#b3392f', .6), BOSS.body); BOSS.hair = '#8d8a86'
SLV = empty(); box((1.0, .05, 1.0), (0, 0, 0), mat('#e9ddc0', .8), SLV, bev=.01); text('THE\nALBUM', (0, -.03, .16), '#2b1d28', .24, SLV, font=FONT); STP = empty(par=SLV); box((.98, .02, .3), (0, -.045, 0), mat('#c22f26', .6), STP, bev=.01); text('REJECTED', (0, -.06, 0), '#fff3dc', .205, STP, font=FONT)
STH = empty(); box((.75, .26, .26), (0, 0, 0), mat('#6d3a20', .5), STH); cyl(.07, .4, (0, .28, 0), '#6d3a20', STH, (pi / 2, 0, 0)); ball(.13, (0, .52, 0), '#8a4b2a', STH)
LD = young('#3e6b8f', fat=1.04, tall=1.02); pumpkin((1.95, 1.9, 0), .2, rz=-.4)

use('BENCH')
box((60, 60, .1), (0, 10, -.05), mat('#8b93a8', .95, noise=.1), bev=0); skyline(13, 12, 4)
bn = empty(); [box((2.3, .13, .06), (0, -.22 + i * .17, .56), mat('#7a4e2c', .8, noise=.12), bn) for i in range(4)]; [box((2.3, .06, .14), (0, .36 + i * .03, .78 + i * .2), mat('#7a4e2c', .8, noise=.12), bn) for i in range(3)]; [box((.1, .7, .56), (x, .05, .28), mat('#2f3338', .5), bn) for x in (-.95, .95)]
cyl(.05, 4.2, (1.55, .9, 2.1), '#23272d', bev=0); ball(.2, (1.55, .9, 4.2), mat('#ffe3a0', .5, 9)); spot((1.55, .7, 4.3), (.2, -.1, .6), 900, '#ffd890', 1.0); area((-3, -4, 4), (0, 0, 1), 380, 3, '#a8bcff')
BD = young('#3e6b8f', '#3b3f46', fat=1.04, tall=1.02); BX = empty((-.78, -.62, 0)); box((.6, .5, .42), (0, 0, .21), mat('#a9793b', .9), BX); [box((.03, .4, .4), (-.2 + i * .07, 0, .32), ['#c94b2f', '#3f7f86', '#d9a441', '#e8e0cc'][i % 4], BX, bev=.004) for i in range(6)]
WK = [villager(i + 70, False) for i in range(3)]; SN = [ball(.022, (0, 0, 0), mat('#ffffff', .9, .8)) for i in range(70)]; pumpkin((1.0, .75, 0), .2, rz=.2)

use('MIC')
box((14, .2, 7), (0, 2.4, 3.5), mat('#7a3f30', .95, noise=.2), bev=0)
for z in range(16):
    for i in range(11): box((.56, .05, .2), (-3.2 + i * .62 + (.31 if z % 2 else 0), 2.29, .15 + z * .25), mat(shade('#9a4f3a', .8 + .35 * ((i * 7 + z * 13) % 9) / 9), .95), bev=.02, seg=1)
box((14, 14, .1), (0, -3, -.05), mat('#3b2a22', .7, noise=.1), bev=0); box((3.4, 2.2, .3), (0, 1.0, .15), mat('#54382a', .6, noise=.1), bev=.03)
text('OPEN MIC', (0, 2.2, 3.15), mat('#ff5a7a', .4, 7), .62, font=FONT, ext=.03); box((3.1, .05, .06), (0, 2.2, 2.72), mat('#58d6ff', .4, 6), bev=0)
MM = mic(); MM.location = (.0, -.0, .3); MS = spot((-1.8, -2.6, 5.2), (0, .55, 1.5), 1100, '#ffe6b8', .5); area((2.6, -3, 3), (0, .5, 1.4), 45, 1.5, '#7fb0ff'); area((0, 1.7, 2.9), (0, .4, 1.2), 40, 1.6, '#ff6a8a'); pumpkin((-1.35, .55, .3), .2, rz=.3)
OM = Char(skin=SKIN, top='#4b5a35', legs='#3f506e', shoe='#e8e2d4', eye='#3a2416', fat=1.06, tall=1.02); hood(OM, '#4b5a35'); [b.data.materials.__setitem__(0, mat('#15100d', .7)) for b in OM.brows]; NY = mat('#6b4a3a', .85, glass=.5); tg = [ball((.535, .52, .575), (0, 0, -.02), NY, OM.head)]
tg[0].active_material.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .8
TLG = [tube([(0, 0, 0)] * 10, .1, mat('#6b4a3a', .85), OM.head, (1.1, .75)) for _ in (0, 1)]; KNT = ball((.14, .13, .09), (0, .02, .56), mat('#5a3d30', .85), OM.head)
AFL = area((1, -6.5, 3.2), (0, -2.2, 1.3), 0, 2, '#ffd9b8'); AU = [villager(i + 90, False) for i in range(5)]; AH = [(-1.15, -2.1, -.95), (-.38, -2.35, -1.0), (.42, -2.2, -.95), (1.2, -2.05, -.97), (.05, -3.0, -1.1)]

use('VOID')
box((60, 60, .1), (0, 10, -.05), mat('#1b1e1c', .25), bev=0); box((60, .1, 30), (0, 9, 10), mat('#1f2a22', 1), bev=0)
area((-2.4, -2.5, 3.4), (0, 0, 1.7), 170, 1.0, '#fff0d8'); RIM = [area((-1.9, 2.2, 2.8), (0, 0, 1.6), 190, 1, '#54e07a'), area((1.9, 2.2, 2.8), (0, 0, 1.6), 190, 1, '#54e07a')]; area((2.6, -2.6, 1.0), (0, 0, 1.6), 35, 1, '#8fb0ff'); area((0, 4.5, .5), (0, 9, 3.5), 260, 3, '#3fae5c')
BKL = area((1.5, 5, 4), (0, -1.5, 1.4), 0, 2, '#ffe6c8'); VD = doom(); CP = None; VF = []
for i, (sk, hc) in enumerate((('#eeb08a', '#b5642e'), ('#c98a5e', '#1f1713'), ('#f3c6a5', '#d9c06a'), ('#6b4630', '#15100d'), ('#dd9e78', '#c9c2b5'))):
    c = doom(sk=sk, fat=[1.3, .9, 1.1, 1, 1.5][i], tall=[.9, 1.1, .98, 1.05, 1.0][i], top=['#5c4a35', '#4b5a35', '#54404a', '#3d4a55', '#5a5a35'][i], hat=['#54404a', '#3b3f46', '#6a4a2a', '#2d3a30', '#4a4a4a'][i]); c.hair = hc
    for b in c.brows: b.data.materials[0] = mat(hc, .7)
    VF.append(c)
DC = empty(); W2 = mat('#c9a878', .7)
for x in (-1, 1):
    for a in (-1, 1): box((.07, .07, 1.2), (x * .5, 0, .45), W2, DC, (a * .62, 0, 0))
    box((.09, .7, .06), (x * .5, 0, 1.02), W2, DC); box((.07, .07, .85), (x * .5, .3, 1.35), W2, DC)
box((1.0, .62, .06), (0, 0, .76), mat('#22252b', .9), DC); box((1.02, .05, .36), (0, .33, 1.55), mat('#22252b', .9), DC); text('DIRECTOR', (0, .37, 1.55), '#ffffff', .185, DC, (pi / 2, 0, pi), FONT)
MG = empty(); lathe([(.05, 0), (.07, .1), (.1, .25), (.2, .46)], (0, 0, 0), mat('#e8e2d2', .5), MG); lathe([(.2, .44), (.215, .46), (.2, .48)], (0, 0, 0), mat('#c9473f', .5), MG)
pumpkin((1.15, 1.1, 0), .2, rz=-.25)

use('NYE')
box((60, 60, .1), (0, 10, -.05), mat('#232a44', .9), bev=0); skyline(15, 13, 9, -2, '#232a4a'); area((-2.4, -3, 3), (0, 0, 1.4), 150, 1.5, '#ffb27a'); area((3, 3, 4), (0, 0, 1.5), 120, 2, '#7f9cff'); box((8, .12, .1), (0, 1.0, 1.0), '#3a3f52'); [box((.05, .05, 1), (x * .5, 1.0, .5), '#3a3f52', bev=0) for x in range(-8, 9)]
FAN = young('#8a4a7a', fat=.98, tall=1.0); FP = phone(); FPL = area((0, -.9, 1.2), (0, 0, 1.7), 9, .3, '#bfe0ff'); pumpkin((-1.0, .75, 0), .2, rz=.3)
FW = []
for k, (x, z, c) in enumerate(((-2.6, 9.6, '#ffd25a'), (2.4, 11, '#ff5a7a'), (0, 13, '#6ae0ff'), (3.4, 7.8, '#9dff7a'), (-3.3, 12.6, '#ff9d4a'))): FW.append(((x, z), [ball(.085, (0, 0, -50), mat(c, .5, 14)) for _ in range(26)]))

use('CAL')
box((60, .1, 30), (0, 1.2, 10), mat('#caa07c', .95, noise=.06), bev=0); area((-2.5, -3, 3.4), (0, 0, 1.6), 150, 1.3, '#ffe2b8'); area((2, -2, 1), (0, 0, 1.6), 30, 1, '#9fb8ff')
def page(m, d, col='#c9382c'):
    e = empty((0, .1, 2.45)); box((1.7, .025, 1.75), (0, 0, -.875), mat('#fbf5e6', .9), e, bev=.01); box((1.7, .03, .5), (0, -.003, -.25), mat(col, .7), e, bev=.01); text(m, (0, -.03, -.27), '#ffffff', .4, e, font=FONT); text(d, (0, -.03, -1.08), '#241a1e', 1.05, e, font=FONT); return e
PG = [page('OCT', '31', '#e07a1c'), page('NOV', '30'), page('NOV', '10'), page('DEC', '1'), page('DEC', '31')]
for x in (-.5, .5): cyl(.03, .16, (x, .0, 2.46), '#33333a')
box((1.8, .1, .1), (0, .13, 2.47), '#5a3318'); pumpkin((1.05, .4, .55), .001)

use('HWEEN')
box((60, 60, .1), (0, 10, -.05), mat('#3d3450', .95, noise=.1), bev=0); area((0, -4, 3.6), (0, 0, 1), 260, 3, '#ffc890'); area((-3, 3, 5), (0, 0, 1), 160, 2, '#8f7aff')
for i in range(5): house(-6 + i * 3, 4.6, 2.5, 2.4, wall='#4f4a72', roof='#2f2a4a'); window(-6 + i * 3 + .65, 4.5, 1.2, .6, .7, '#ffb347', 6)
ball(1.5, (1.6, 22, 9.5), mat('#fff0c0', .9, 2.5))
for i, (x, y) in enumerate(((-1.35, .7), (1.5, .9), (-.45, 1.6), (2.6, .4), (-2.7, .5))): pumpkin((x, y, 0), .22 + .05 * (i % 3), rz=.3 * math.sin(i * 3))
KD = [doom(fat=.95, tall=.72, top='#4b5a35'), villager(3, False), villager(8, False), villager(11, False)]
GH = lathe([(.62, 0), (.58, .3), (.5, .9), (.5, 1.35), (.42, 1.75), (.2, 1.95), (0, 2.0)], (0, 0, 0), mat('#f4f1ea', .95)); [ball((.09, .03, .13), (x * .17, -.5, 1.5), '#17131c', GH) for x in (-1, 1)]; ball((.08, .03, .1), (0, -.51, 1.22), '#17131c', GH)
def facemask(c, col, kind):
    H = c.head
    if kind == 'cat': [add(mesh([(x * .2, 0, .42), (x * .46, 0, .36), (x * .4, .0, .74)], [(0, 1, 2)], mat(col, .8), False), par=H).modifiers.new('s', 'SOLIDIFY') for x in (-1, 1)]
    o = shell([(.50, -.04), (.53, .06), (.53, .2), (.49, .3)], pi * 1.12, pi * 1.88, mat(col, .7), H, (0, -.045, .0), sc=(.96, .95, 1), grow=.005)
    return o
facemask(KD[1], '#17131c', 'cat')
wh = lathe([(.62, .0), (.6, .03), (.34, .06), (.26, .3), (.1, .75), (0, .95)], (0, .02, .36), mat('#2a1f3d', .8), KD[2].head); ball((.09, .2, .09), (0, -.56, -.07), '#7fae4a', KD[2].head)
KD3P = [ball((.3, .52, .5), (.27 * math.cos(2 * pi * i / 8), .27 * math.sin(2 * pi * i / 8), 0), mat('#e07a1c', .5), KD[3].head) for i in range(8)]
gk = mat('#ffd25a', .5, 5); [add(mesh([(x * .22 - .11, -.83, .06), (x * .22 + .11, -.83, .06), (x * .22, -.8, .26)], [(0, 1, 2)], gk, False), par=KD[3].head) for x in (-1, 1)]; add(mesh([(-.3, -.8, -.1), (-.12, -.83, -.26), (.12, -.83, -.26), (.3, -.8, -.1), (.1, -.84, -.14), (-.1, -.84, -.14)], [(0, 1, 2, 3, 4, 5)], gk, False), par=KD[3].head)

# ---------------------------------------------------------------- shots
DARKW = ('#0d0b14', '#17131f', .35)
def crowd(t, mode='boo', n=13):
    for i, c in enumerate(CR):
        j = .5 + .5 * math.sin(t * (7 if mode == 'boo' else 9.2) + i * 1.9); x, y, z = c.home; up = 1 if mode == 'boo' and i % 3 != 2 else (1 if mode == 'love' and i % 2 else 0)
        P(c, loc=(x, y, z + .06 * j * (mode != 'still')), rz=pi + .1 * math.sin(i * 2), t=t + i, head=(.1 * math.sin(t + i), -.12, .08 * math.sin(t * 2 + i)), L=(-.5, -.3, 1.75 + .16 * j) if up else None, R=(.5, -.3, 1.8 - .16 * j) if up and i % 2 == 0 else None)
def stage(t, who, mode='boo'):
    show('STAGE'); world(*DARKW); CFL.data.energy = 0; SM.location = (0, .75, 1.0); crowd(t, mode); gone(*[c for c in (FK, RD) if c is not who]); HM.location = (0, 0, -9); HM.rotation_euler = (0, 0, 0)
    for o in TOM + CUP: o.location = (0, 0, -9)
def s0(t, l, d, u):
    stage(t, FK); SM.location = (-.62, .75, 1.0); x = W(0, 'Except'); duck = max(0, math.sin(t * 5.2)); k = ss(t, x - .25, x + .3)
    if t < x - .06:
        P(FK, loc=(.12 * math.sin(t * 3), 1.35, 1.0 - .1 * duck), rz=.12 * math.sin(t * 4), t=t, lean=-.05, side=.12 * math.sin(t * 5), head=(.4 * math.sin(t * 4), .05, .12 * math.sin(t * 5)), look=(.5 * math.sin(t * 6), .1), lid=-.1, L=(-.55, -.55, 1.35 + .1 * math.sin(t * 11)), R=(.55, -.55, 1.5 + .1 * math.cos(t * 10)))
        for i, o in enumerate(TOM + CUP):
            f = ((t + .33) * .85 + i * .37) % 1; a = -1.6 + i * .42; o.location = (lerp(a, .5 * math.sin(i * 5), f), lerp(-2.6, 1.2, f), lerp(1.4, 1.9 + .5 * math.sin(i * 3), f) + 1.5 * f * (1 - f)); o.rotation_euler = (t * 9 + i, t * 7, 0)
        look(cam, (.35 - .3 * u, -2.7 - .55 * ss(l, .2, 1.3), 2.35), (0, 1.3, 2.12), 34, t=t, hand=.03, dof=(0, 1.2, 2))
    else:
        q = t - x; P(FK, loc=(0, 1.35, 1.0), t=t, head=(-.05, .06, .08), look=(.75 * (1 if (q * 1.6) % 1 < .5 else -1), 0), lid=.02, L=(-.3, -.6, .95), R=(.3, -.6, .95)); vis(SM, False)
        look(cam, (.25, -1.15 + .35 * u, 2.75), (0, 1.3, 2.62), 40, t=t, dof=(0, .85, 2.7))
    if t < x - .06: vis(SM, True)
def s1(t, l, d, u):
    show('HOME'); world('#2c2a33', '#3a3036', .5); w = W(1, 'To'); k = ss(t, w - .1, w + .4); f = .7 + .3 * math.sin(t * 13) * math.sin(t * 7.7); tvl.data.energy = 55 * f
    P(HD, loc=(0, -.02, .1), sit=True, feet=[(-.2, -.95, -.05), (.2, -.95, -.05)], t=t, head=(.08 * math.sin(t * 1.4), .06 - .1 * k, .05), look=(.1, -.25), lid=.4, L=(-.62, -.42, .92), R=(.42 - .2 * k, -.6 - .05 * k, .98 + .42 * k)); MUG.parent = HD.body; MUG.location = (.42 - .2 * k, -.72 - .02 * k, 1.02 + .42 * k); MUG.rotation_euler = (-.5 * k, 0, 0)
    look(cam, (-.55 + .2 * u, -4.3 + .8 * u, 1.75), (0, 0, 1.32), 36, t=t, dof=(0, -.3, 1.5))
def bed(t, dark=0.):
    show('BED'); world('#4a3c55', '#5b4660', lerp(.8, .35, dark)); BL[0].data.energy = lerp(330, 75, dark); BL[1].data.energy = lerp(110, 120, dark); HL.data.energy = 0; RC.rotation_euler = (0, 0, -t * 3.4); HP.parent = B2.head; HP.location = (0, .0, .02); HP.rotation_euler = (0, 0, 0); HP.scale = [1] * 3
    ST2.location = (.56, 0, 0); gone(B1, B2)
def b1(t, **k):
    b = abs(math.sin(t * 2.3 * pi / 2)); a = dict(loc=(-.52, .05, .08), sit=True, feet=[(-.15, -.5, .0), (.15, -.5, .0)], rz=.12, t=t, head=(.25, .12 + .1 * b, .05), look=(.2, -.35), lid=.25, brow=(.5, .1), mouth=dict(smile=.8, wide=.13), L=(-.3, -.72, .92), R=(.32, -.72, .92 + .05 * b)); a.update(k); P(B1, **a)
def b2(t, **k):
    b = abs(math.sin(t * 2.3 * pi / 2)); a = dict(loc=(.56, .05, .08), sit=True, feet=[(-.15, -.5, .0), (.15, -.5, .0)], rz=-.15, t=t, head=(-.25, .06 + .14 * b, -.06), look=(-.2, -.2), lid=.3, brow=(.7, .1), mouth=dict(open=.35, smile=1, wide=.15), L=(-.38, -.7, .95 + .05 * b), R=(.42, -.1, 1.52)); a.update(k); P(B2, **a)
def s2(t, l, d, u):
    bed(t); b1(t); b2(t); k = ss(l, 0, d); look(cam, V(-1.5, -5.6, 2.5).lerp(V(-.5, -4.4, 2.0), k), (0, 0, 1.35), 34, t=t)
def s3(t, l, d, u):
    bed(t); b1(t, head=(.45, .05 + .08 * abs(math.sin(t * 3.6)), .06), look=(.4, 0)); b2(t, head=(-.45, .03 + .1 * abs(math.sin(t * 3.6)), -.08), look=(-.4, 0)); look(cam, (.1 + .25 * u, -3.35 + .1 * u, 1.75), (0, 0, 1.45), 36, t=t)
def s4(t, l, d, u):
    h = W(4, 'hit') - .1; k = W(4, 'killed') - .05
    if t < h:
        bed(t, .45); b2(t, mouth=dict(smile=.9, wide=.13), look=(-.1, -.1), head=(0, .04 + .1 * abs(math.sin(t * 3.6)), 0)); look(cam, (.75, -2.6 + .2 * u, 1.65), (.56, 0, 1.5), 40, t=t)
    else:
        bed(t, 1); q = t - h; HL.data.energy = 5200 * ss(q, 0, .15) * (1 - ss(q, .55, .85)); HL.location = (lerp(3.6, -3.4, ss(q, 0, .85)), -3.6, 1.5); HP.parent = ST2; HP.location = (.0, .3, 1.02); HP.rotation_euler = (0, .1, 0); HP.scale = [.74] * 3
        look(cam, V(.9, -3.6, 1.95).lerp(V(.7, -2.5, 1.75), ss(q, 0, 2.4)), (.56, .2, 1.05), 40, t=t)
def s5(t, l, d, u):
    a = W(5, 'And') - .05; b = W(5, 'drops') - .05
    if t < a:
        bed(t, .8); HP.parent = B1.head; HP.location = (0, 0, .02); HP.rotation_euler = (0, 0, 0); b1(t, head=(.1 + .35 * ss(l, .7, 1.1), .24, .04), look=(.0, -.5), lid=.45, brow=(.9, .7), mouth=dict(smile=-.5, wide=.1)); look(cam, (.55 - .2 * l, -4.2 + .25 * l, 2.0), (.0, 0, 1.25), 36, t=t)
    elif t < W(5, 'refuses') - .1:
        show('LABEL'); world('#8a8f9c', '#6e6a66', .6); vis(SLV, False); vis(STH, False); m = .5 + .5 * math.sin(t * 17); gone(LD); q = t - a
        P(BOSS, loc=(0, .75, .12), t=t, head=(.1 * math.sin(t * 6), -.06, .06 * math.sin(t * 5)), look=(0, -.1), lid=.35, brow=(.2, -.9), mouth=dict(open=.35 + .4 * m, wide=.15, smile=-.3), L=(-.55, -.8, 1.0), R=(.42 + .1 * math.sin(t * 7), -.95, 1.35), Rr=(1.3, 0, 0)); look(cam, (.3, -3.0 + .25 * q, 1.45), (0, .4, 1.75), 38, t=t)
    else:
        show('LABEL'); world('#8a8f9c', '#6e6a66', .6); vis(SLV, True); vis(STH, True); gone(LD, BOSS); q = t - W(5, 'refuses') + .1; h = .34; SLV.location = (0, -.75, 1.55); SLV.rotation_euler = (-.1, 0, .0); k = q - h
        STH.location = (0, lerp(-3.0, -.93, ss(q, .1, h)) if k < 0 else lerp(-.93, -2.6, ss(k, .1, .45)), 1.42); STH.rotation_euler = (pi, 0, .0); STH.rotation_euler = (0, 0, pi); vis(STP, k > -.02); STP.location = (0, -.0, -.12); STP.rotation_euler = (0, -.14, 0); SHAKE[0] = .05 * math.exp(-k * 9) if k > 0 else 0
        look(cam, (.15, -3.1 + .15 * q, 1.75), (0, -.6, 1.52), 38, t=t); SHAKE[0] = 0
def s6(t, l, d, u):
    show('BENCH'); world('#0e1430', '#36406a', .7); a = W(6, 'everyone') - .1; e = ss(t, a - .3, E(6)); br = math.sin(t * 1.6)
    P(BD, loc=(0, .0, .06), sit=True, feet=[(-.18, -.52, 0), (.18, -.52, 0)], t=t, side=.12, head=(.15, .3 + .03 * br, .32), look=(0, -.4), lid=.62 if l < 1.4 else 1.0, brow=(.7, .8), mouth=dict(smile=-.7, wide=.1), L=(.12, -.42, .92), R=(-.12, -.46, 1.02))
    for i, c in enumerate(WK):
        x = (-3.4 + 1.9 * (t - a + .4) - i * 1.1) if i != 1 else (3.2 - 1.8 * (t - a + .5)); f = t * 7 + i; P(c, loc=(x, -1.25 - .3 * i, .04 * abs(math.sin(f))), rz=pi / 2 if i != 1 else -pi / 2, t=t, head=(0, .1, 0), feet=[(-.13, .3 * math.sin(f), .08 * max(0, math.cos(f))), (.13, -.3 * math.sin(f), .08 * max(0, -math.cos(f)))], lid=.3)
    for i, o in enumerate(SN): R = random.Random(i); z = (R.uniform(0, 5) - t * (.7 + .4 * R.random())) % 5; o.location = (R.uniform(-3, 3) + .15 * math.sin(t + i), R.uniform(-2.6, 4), z)
    look(cam, V(-.3, -2.9, 1.5).lerp(V(-1.0, -6.2, 3.1), e), V(0, 0, 1.25).lerp(V(0, .6, 1.5), e), lerp(38, 32, e), t=t, dof=(0, -.1, 1.3))
def tights(t, k=1.):
    for o in tg + TLG + [KNT]: o.hide_render = k < .02
    for q, o in zip((-1, 1), TLG):
        w = .12 * math.sin(t * 3 + q); set_tube(o, [(q * (.05 + .62 * ss(i / 9, 0, .7)) + w * i / 9, .03 - .02 * i, .58 + .34 * math.sin(pi * min(1, i / 6)) - max(0, i - 3) * .125) for i in range(10)], (1.1, .8))
def micset(t, lit=1.):
    show('MIC'); world(*DARKW); MM.location = (0, 0, .3); AFL.data.energy = 0; MS.data.energy = 1100 * lit
    for c, h in zip(AU, AH): P(c, loc=h, rz=pi, t=t, head=(.12 * math.sin(t * .9 + h[0] * 3), 0, .05))
def s7(t, l, d, u):
    st = W(7, 'stranger') - .15; ti = W(7, 'tights') - .2; micset(t, .16 + .84 * (t > st)); tights(t); m = .5 + .5 * math.sin(t * 15)
    if t < ti: r = ss(t, st - .3, st + .5); P(OM, loc=(0, .62, .3), t=t, head=(0, .1 - .1 * r, 0), look=(0, 0), lid=.3, mouth=dict(smile=0, wide=.11), L=(-.4, -.3, .8), R=(.16, -.42, 1.22)); look(cam, V(.5, -6.2, 2.1).lerp(V(.2, -4.6, 1.8), ss(l, 0, ti - A(7))), (0, .6, 1.75), 34, t=t, dof=(0, .5, 1.7))
    else: q = t - ti; MM.location = (.5, .1, .1); P(OM, loc=(0, .62, .3), t=t, head=(.45 * math.sin(q * 2.4), 0, .1 * math.sin(q * 3)), look=(.3, 0), lid=.15, brow=(.8, .2), mouth=dict(open=.55 * m, smile=.2, wide=.13), L=(-.5, -.5, 1.2 + .1 * math.sin(q * 8)), R=(.5, -.38, 1.2)); look(cam, (-.4 + .1 * q, -2.0 + .1 * q, 2.0), (0, .55, 2.05), 38, t=t, dof=(0, .1, 2))
def s8(t, l, d, u):
    micset(t); tights(t); a = W(8, 'And') - .08
    if t < a:
        gone(OM); AFL.data.energy = 260
        for i, c in enumerate(AU[:3]): q = l - i * .12; P(c, loc=(-.85 + i * .85, -2.2 + .25 * (i % 2), -.05), rz=0, t=t, head=((.5 if i == 0 else -.5 if i == 2 else .45 * math.sin(l * 6)), 0, .12 * math.sin(l * 5 + i)), look=(.6 if i == 0 else -.6 if i == 2 else 0, .1), lid=-.02, brow=(1.0, .2), mouth=dict(open=.3, smile=-.4, wide=.09), L=(-.62, -.45, 1.0 + .22 * back(q, .1, .35)), R=(.62, -.45, 1.0 + .22 * back(q, .1, .35)), Lr=(2.6, 0, 0), Rr=(2.6, 0, 0))
        gone(*AU[3:]); look(cam, (0, -5.4 + .2 * l, 1.8), (0, -2.1, 1.45), 36, t=t)
    else: q = t - a; MM.location = (.62, .1, .0); P(OM, loc=(0, .62, .3), t=t, head=(-.1, -.04, .12), look=(0, 0), lid=(.35, .35), brow=(.6, -.5), mouth=dict(smile=1.0, wide=.15), L=(-.4, -.3, .8), R=(.16, -.42, 1.22)); look(cam, (.25, -1.6 + .3 * q, 2.1), (0, .55, 2.08), 40, t=t, dof=(0, .1, 2))
def void(t):
    show('VOID'); BKL.data.energy = 0; [setattr(x.data, 'energy', 190) for x in RIM]; world('#0a0f0c', '#101a13', .4); gone(VD, *VF); DC.location = (0, 60, 0); MG.parent = None; MG.location = (0, 60, 0); VD.mask.parent = VD.head; VD.mask.location = (0, 0, 0); VD.mask.rotation_euler = (0, 0, 0); VD.on = True
def s9(t, l, d, u):
    void(t); a = W(9, 'And') - .05; mm = W(9, 'metal')
    if t < a:
        h = mm + .55; k = ss(t, A(9) + .1, h); VD.on = False; P(VD, loc=(0, 0, 0), t=t, head=(0, -.02, 0), look=(0, .5 * (1 - k)), lid=.1 + .8 * ss(t, h - .15, h), brow=(.6, -.3), mouth=dict(smile=-.2, wide=.12)); VD.mask.hide_render = False; [setattr(o, 'hide_render', False) for o in VD.mask.children]
        VD.mask.location = (.0, -1.0 * (1 - k), .55 * (1 - k)); VD.mask.rotation_euler = (.5 * (1 - k), 0, 5.2 * (1 - k)); VD.nose.hide_render = k > .85
        look(cam, (.35 - .3 * u, -3.0 + .3 * u, 1.75), (0, -.2 * (1 - k), 1.78), 40, t=t)
    else:
        q = t - a; dd = W(9, 'Doom'); z = back(t, W(9, 'villain') - .1, W(9, 'villain') + .3); P(VD, loc=(0, 0, 0), t=t, head=(.0, -.1 + .1 * z, 0), look=(0, 0), lid=.25, L=(-.75 * z - .3 * (1 - z), -.35, .8 + .3 * z), R=(.75 * z + .3 * (1 - z), -.35, .8 + .3 * z)); look(cam, (.0, -3.9 + .35 * q, .55), (0, 0, 1.3), 32, t=t)
def s10(t, l, d, u):
    k = W(10, 'not') - .1; stage(t, RD, 'love'); b = abs(math.sin(t * 4.6))
    if t < k: P(RD, loc=(0, 1.35, 1.0 + .03 * b), t=t, head=(.15 * math.sin(t * 2.3), .05 + .12 * b, 0), look=(0, -.1), lid=.3, L=(-.6, -.55, 1.3 + .3 * b), R=(.16, -.42, 1.25)); look(cam, (-.7 + .3 * u, -4.9 + .4 * l, 2.05), (0, 1.3, 1.95), 34, t=t, dof=(0, 1.2, 2))
    else:
        for i, c in enumerate(CR): x, y, z = c.home; j = abs(math.sin(t * 4.6 + .2 * i)); P(c, loc=(x, y + .3, .05 + .1 * j), rz=0, t=t, head=(.1 * math.sin(t + i), .05 + .15 * j, .1 * math.sin(i)), lid=1.0, brow=(.8, .1), mouth=dict(open=.4 if i % 2 else 0, smile=1, wide=.14), L=(-.45, -.4, 1.6 + .2 * j) if i % 2 else None)
        P(RD, loc=(0, 1.0, 1.0), rz=0, t=t, head=(0, .1 * b, 0), R=(.7, -.3, 1.6 + .2 * b), L=(-.3, -.4, 1.2)); q = t - k; CFL.data.energy = 420; look(cam, (.3 - .2 * q, -7.4 + .4 * q, 2.6), (0, -2, 1.7), 36, t=t, dof=(0, -3.2, 1.6))
def s11(t, l, d, u):
    void(t); g = W(11, 'does') - .1
    if t < g: P(VD, loc=(0, 0, 0), t=t, head=(.1 * math.sin(l * 1.5), 0, .1), look=(0, 0), lid=.2); look(cam, (.2 - .3 * u, -2.7 + .9 * ss(t, A(11), g), 1.8), (0, -.2, 1.76), 40, t=t)
    else:
        q = t - g; n = len(VF); i = min(n - 1, int(q / max(.3, (E(11) - g) / n))); per = max(.3, (E(11) - g) / n); v = (q - i * per) / per; c = VF[i]; c.on = False; k = ss(v, 0, .22) * (1 - ss(v, .84, 1)); zc = c.nz - 1.24
        P(c, loc=(0, 0, -zc), t=t, head=(.06 * math.sin(i * 4), 0, .1 * math.sin(i * 7)), look=(0, 0), lid=[.0, .5, -.05, .3, .1][i], brow=(1, [.2, -.6, .4, -.2, .6][i]), mouth=dict(open=[.5, 0, .8, 0, .2][i], smile=[1, -.8, -.2, 1, .6][i], wide=.14), R=(.42, -.6, lerp(1.5, 2.25, k) + zc), L=(-.4, -.3, .8))
        c.mask.hide_render = False; [setattr(o, 'hide_render', False) for o in c.mask.children]; c.nose.hide_render = k < .3; c.mask.location = (0, -.22 * k, .8 * k); c.mask.rotation_euler = (-.9 * k, 0, 0); look(cam, (0, -2.75, 1.85), (0, 0, 1.85), 38, t=t)
        for b in c.brows: b.hide_render = k < .3
def s12(t, l, d, u):
    a, b, c3 = W(12, 'The') - .08, W(12, 'He', 1) - .08, W(12, 'He', 2) - .08
    if t < a:
        void(t)
        for i, c in enumerate(VF):
            k = back(l - i * .13, 0, .3); c.on = True; c.mask.location = (0, 0, 0); c.mask.rotation_euler = (0, 0, 0); P(c, loc=((i - 2) * .74, .55 * (i % 2), 2.6 * (1 - k)), t=t, head=(.25 * math.sin(t * 3 + i * 2), 0, .08 * math.sin(i)), look=(.4 * math.sin(t * 2 + i), 0), lid=.05, L=(-.4, -.35, .85), R=(.4, -.35, .85))
        look(cam, (.2, -6.6 + .3 * l, 1.5), (0, 0, 1.25), 37, t=t)
    elif t < b:
        stage(t, FK); gone(FK); CFL.data.energy = 420
        for i, c in enumerate(CR): x, y, z = c.home; j = abs(math.sin(t * 6.5 + i * 1.3)); P(c, loc=(x, y + .3, .05 + .08 * j), rz=0, t=t, head=(.15 * math.sin(t * 5 + i), -.2, .12 * math.sin(t * 6 + i)), look=(0, .15), lid=-.2, brow=(-.1, -1.5), mouth=dict(open=.5 + .5 * abs(math.sin(t * 9 + i)), wide=.15, smile=-.7), R=(.5, -.5, 1.5 + .35 * j) if i % 2 else (.5, -.3, .9), L=(-.5, -.5, 1.75 - .3 * j) if i % 3 else (-.5, -.3, .9))
        look(cam, (.3, -7.0 + .5 * (t - a), 2.5), (0, -2.4, 1.65), 36, t=t, hand=.03, dof=(0, -3.2, 1.6))
    else:
        void(t); DC.location = (0, .1, 0); w = .5 + .5 * math.sin(t * 14); m = float(t > c3); MG.parent = VD.body; MG.scale = [1.1] * 3
        P(VD, loc=(0, .02, .2), sit=True, feet=[(-.2, -.62, .1), (.2, -.62, .1)], t=t, head=(-.15 + .15 * math.sin((t - b) * 1.5), -.02, .06), look=(0, 0), lid=.3, R=(.78, -.5, 1.62) if m else (.42, -.55, .98), L=(-.55 - .1 * m, -.3 - .3 * m, .92 + .55 * m + .1 * m * math.sin(t * 9)))
        MG.location = (.78, -.6, 1.66) if m else (.4, -.68, 1.0); MG.rotation_euler = (1.62 if m else 2.3, 0, 0 if m else .5)
        if not m: q = t - b; look(cam, (-.6 + .2 * q, -3.6 + .25 * q, 1.7), (0, 0, 1.45), 36, t=t)
        else:
            q = t - c3
            for i, c in enumerate(VF): c.on = True; c.mask.location = (0, 0, 0); c.mask.rotation_euler = (0, 0, 0); j = abs(math.sin(t * 7 + i)); P(c, loc=((i - 2) * 1.02, -3.0 - .2 * (i % 2), .3 + .1 * j), rz=pi, t=t, head=(0, -.05, .1 * math.sin(t * 5 + i)), look=(0, .1), lid=.0, L=(-.62, -.3, 1.2 + .5 * j), R=(.62, -.3, 1.7 - .5 * j))
            BKL.data.energy = 420; [setattr(x.data, 'energy', 30) for x in RIM]; look(cam, (.75 - .3 * q, 4.3 - .2 * q, 3.0), (0, -1.0, 1.35), 36, t=t, dof=(0, .3, 1.5)); return
def fireworks(t, k=1.):
    for i, ((x, z), bs) in enumerate(FW):
        f = ((t * .62 + i * .29) % 1); r = 2.3 * (1 - (1 - f) ** 3) * (.8 + .1 * i)
        for j, b in enumerate(bs): a = j * 2.399; e = math.acos(1 - 2 * (j + .5) / len(bs)); b.location = (x + r * math.sin(e) * math.cos(a), 13.6 + r * .3 * math.sin(e) * math.sin(a), z + r * math.cos(e) - 1.2 * f * f); q = max(.01, (1 - f) ** .7) * 1.3; b.scale = (.085 * q, .085 * q, .085 * q)
def s13(t, l, d, u):
    show('NYE'); world('#0a0f2a', '#2a2a55', .5); fireworks(t); dd = W(13, 'Doom') - .15; fa = W(13, 'family') - .5
    if t < fa: P(FAN, loc=(-.0, .3, 0), rz=pi, t=t, head=(.1 * math.sin(l), -.35, 0), L=(-.65, -.3, 1.9 + .1 * math.sin(t * 6)), R=(.65, -.3, 1.9 + .1 * math.cos(t * 6))); vis(FP, False); FPL.data.energy = 0; look(cam, (.2, -4.4 + .3 * l, 1.2), (0, 3, lerp(2.4, 2.8, u)), 32, t=t, dof=(0, 8, 5))
    else:
        k = ss(t, dd - .2, dd + .4); vis(FP, True); FPL.data.energy = 14; P(FAN, loc=(0, 0, 0), rz=-.1, t=t, head=(.05, .2, .05), look=(0, -.55), lid=lerp(.1, .25, k), brow=(lerp(.5, 1.0, k), lerp(.1, 1.0, k)), mouth=dict(open=0, smile=lerp(.8, -.9, k), wide=.12), R=(.14, -.62, 1.12), L=(-.14, -.62, 1.08)); FP.parent = FAN.body; FP.location = (0, -.72, 1.12); FP.rotation_euler = (.7, 0, pi); look(cam, (.35 - .1 * u, -3.2 + .7 * ss(t, fa, E(13)), 1.75), (0, 0, 1.55), 38, t=t, dof=(0, -.4, 1.6))
def s14(t, l, d, u):
    h = W(14, 'The', 1) - .3
    if t < h:
        show('CAL'); world('#c9b79c', '#b08d68', .5); q = W(14, 'He') - .3; n = 4
        for i, p in enumerate(PG): p.rotation_euler = (0, 0, 0); p.location = (0, .1 - .028 * i, 2.45)
        for i in range(4, 0, -1): k = ss(t, q + (4 - i) * .17, q + (4 - i) * .17 + .3); PG[i].rotation_euler = (-2.9 * k, 0, 0); vis(PG[i], k < .97)
        z = ss(t, q + .6, h); look(cam, V(.35, -3.7, 1.7).lerp(V(0, -2.5, 1.5), z), (0, 0, 1.55), 38, t=t)
    else:
        show('HWEEN'); world('#120f2c', '#4a3a6a', .6); q = t - h; X = (-.05, -1.15, 1.05, 2.05); Y = (-.1, .2, .25, .5)
        for i, c in enumerate(KD): f = t * 5 + i * 2; P(c, loc=(X[i], Y[i], .05 * abs(math.sin(f))), rz=.1 * math.sin(i * 2), t=t, head=(.12 * math.sin(t * 2 + i), 0, .1 * math.sin(t * 2.5 + i)), look=(0, 0), lid=.08, brow=(.8, 0), mouth=dict(open=.4, smile=1, wide=.14), L=(-.55, -.4, 1.1 + .2 * abs(math.sin(f))), R=(.5, -.45, .75))
        GH.location = (-1.95, .65, .06 * abs(math.sin(t * 4))); GH.rotation_euler = (0, .05 * math.sin(t * 4), .2); k = ss(t, h + .8, E(14)); look(cam, V(.7, -5.3, 1.9).lerp(V(-.0, -3.2, 1.6), k), V(.15, 0, 1.3).lerp(V(-.05, 0, 1.38), k), 36, t=t)
def s15(t, l, d, u):
    stage(t, None, 'still'); gone(FK, RD); vis(SM, True); look(cam, V(.1, -6.8, 2.6).lerp(V(0, -4.9, 2.3), ss(u)), (0, 1.0, 1.9), 34, t=t, dof=(0, .8, 2.3))
def s16(t, l, d, u):
    b = W(16, 'But') - .1; stage(t, None, 'love' if t > b else 'still'); vis(SM, True); HM.location = (0, .52, 2.5); HM.rotation_euler = (-.08, .05 * math.sin(t * 1.2), .1 * math.sin(t * .9)); HM.scale = [.95] * 3
    if t < b: look(cam, (.5 - .2 * u, -1.7 + .2 * l, 2.6), (0, .2, 2.4), 40, t=t, dof=(0, .05, 2.45))
    else: q = t - b; look(cam, V(0, -2.6, 2.4).lerp(V(0, -4.9, 2.3), ss(q, 0, 2)), (0, 1.0, 2.05), 34, t=t, dof=(0, .3, 2.3))

CUT = [(A(i) if i else 0, f) for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))]
END = E(16)
# every place the picture changes inside a line, for stills
SUB = [W(0, 'Except'), W(4, 'hit'), W(5, 'And'), W(5, 'refuses'), W(7, 'tights') - .2, W(8, 'And'), W(9, 'And'), W(10, 'not'), W(11, 'does'), W(12, 'The'), W(12, 'He', 1), W(12, 'He', 2), W(13, 'family') - .5, W(14, 'He'), W(14, 'The', 1) - .3, W(16, 'But')]
RESET = freeze()
def frame(f):
    RESET()
    t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] != 'c' else [int(lerp(a, b, k) * FPS) for a, b in zip(pts, pts[1:]) for k in ((.25, .85) if m == 'cc' else (.6,))]
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
