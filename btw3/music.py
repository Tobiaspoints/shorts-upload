"""Shared set pieces for the music stories (lifted from the MF DOOM film)."""
import os
from kit import *
from parts import *
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'title.ttf')
def hood(c, col):
    lathe([(.42, -.6), (.38, -.5), (.27, -.42), (.2, -.36)], (0, .05, c.nz + .5), mat(col, .95, noise=.08), c.body, sc=(1, .95, 1))
    for x in (-.07, .07): tube([(x, -.27, c.nz - .1), (x * 1.1, -.31, c.nz - .24)], .012, '#d8d2c2', c.body)
def gone(*cs):
    for c in cs: c.root.location = (0, 60, -20)
def mic(h=1.62):
    e = empty(); cyl(.24, .04, (0, 0, .02), mat('#222226', .4), e); cyl(.018, h, (0, 0, h / 2), mat('#8b9097', .3, metal=.9), e, bev=0)
    q = empty((0, 0, h), e); q.rotation_euler = (.9, 0, 0); cyl(.035, .24, (0, 0, .06), mat('#26262b', .4), q, r2=.05); ball(.075, (0, 0, .22), mat('#9aa0a8', .35, metal=.8), q); return e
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

def mascot(loc, k=1., rz=0):
    """A shy record peeking over the top of its sleeve."""
    e = empty(loc); e.scale = (k, k, k); e.rotation_euler = (0, rz, 0); d = empty((0, 0, .52), e); R = 1.12
    cyl(R, .12, (0, 0, 0), mat('#17151c', .28), d, (pi / 2, 0, 0), .03)
    for r in (1.03, .95, .87, .79): tube([(r * math.cos(a), -.065, r * math.sin(a)) for a in [2 * pi * i / 72 for i in range(73)]], .008, mat('#4b4858', .3), d)
    for x in (-1, 1):
        ball(.27, (x * .3, -.1, .46), mat('#fffaf0', .2), d); ball((.13, .05, .13), (x * .3 + .05, -.345, .47), mat('#16110f', .12), d); ball(.035, (x * .3 + .1, -.40, .53), mat('#ffffff', .1, 2), d)
        tube([(x * .3 + u, -.2, .83 + .05 * math.cos(u * 6) + x * u * .12) for u in [-.2 + i * .05 for i in range(9)]], .04, mat('#fffaf0', .5), d)
    box((2.45, .3, 1.55), (0, -.1, -.5), mat('#6a3df0', .5, noise=.03), e, bev=.07)
    box((2.1, .02, .16), (0, -.262, -.02), mat('#ffd92e', .6), e, bev=.005); st = [(.36 * (1 if i % 2 == 0 else .46) * math.sin(i * pi / 5), .36 * (1 if i % 2 == 0 else .46) * math.cos(i * pi / 5)) for i in range(10)]
    q = add(mesh([(x, -.27, z - .62) for x, z in st] + [(0, -.27, -.62)], [(i, (i + 1) % 10, 10) for i in range(10)], mat('#ffd92e', .5), False), par=e); m = q.modifiers.new('s', 'SOLIDIFY'); m.thickness = .07
    for x in (-1, 1):  # fingers holding the edge
        for i in range(3): ball((.085, .13, .11), (x * .92 + (i - 1) * .15, -.2, .28), mat('#17151c', .35), e)
    return e
def note(m, k=.3, par=None):
    """Chunky music note."""
    e = empty(par=par); e.scale = (k, k, k); m = mat(m, .4, .5)
    ball((.3, .16, .22), (0, 0, 0), m, e, (0, -.4, 0)); cyl(.055, 1.1, (.25, 0, .56), m, e, bev=0); tube([(.25, 0, 1.1), (.55, 0, .88), (.6, 0, .58)], .075, m, e); return e
def guitar(col='#d98a3a'):
    e = empty(); a = mat(col, .3); ball((.3, .07, .27), (0, 0, 0), a, e); ball((.23, .065, .21), (.32, 0, 0), a, e); cyl(.1, .03, (.17, -.062, 0), mat('#2a160c', .7), e, (pi / 2, 0, 0), 0)
    box((.85, .05, .085), (.85, -.03, 0), mat('#5a3318', .5), e); box((.24, .05, .13), (1.35, -.03, 0), mat('#3b2010', .5), e); box((.05, .03, .2), (-.12, -.075, 0), '#3b2010', e, bev=.01)
    for i in range(4): tube([(-.12, -.095, -.03 + i * .02), (1.3, -.065, -.03 + i * .02)], .004, mat('#f4f1e4', .3), e)
    return e
def synth(col='#ff8a3a'):
    """Small keyboard. Returns (root, white keys)."""
    e = empty(); box((1.05, .52, .11), (0, 0, .05), mat(col, .35), e, bev=.045); W_ = []
    for i in range(10): W_.append(box((.088, .27, .05), (-.42 + i * .0935, -.1, .115), mat('#fffaf0', .3), e, bev=.012))
    for i in (0, 1, 3, 4, 5, 7, 8): box((.05, .16, .05), (-.373 + i * .0935, -.045, .15), mat('#1b1920', .3), e, bev=.01)
    for i, c in enumerate(('#ffd92e', '#6a3df0', '#ff5a7a', '#3fd0c0')): cyl(.04, .05, (-.4 + i * .13, .16, .125), mat(c, .4), e)
    box((.3, .1, .02), (.32, .16, .11), mat('#8ff0c8', .3, 1.6), e, bev=.005); return e, W_
def palm(x, y, h=5, seed=0):
    R = random.Random(seed); e = empty((x, y, 0)); tube(bez((0, 0, 0), (.1, 0, h * .5), (.45, 0, h), 12), .13, mat('#8a6240', .9, noise=.15), e, (1.3, .7))
    for i in range(9):
        a = 2 * pi * i / 9 + R.random() * .4; L = R.uniform(1.3, 1.8); p = bez((.45, 0, h), (.45 + .7 * L * math.cos(a), .7 * L * math.sin(a), h + .75), (.45 + L * math.cos(a), L * math.sin(a), h - .55), 9); o = tube(p, .17, mat('#3f9a52' if i % 2 else '#2f8547', .7), e, (1.0, .15)); o.scale = (1, 1, 1)
    return e
def bike(col='#7ae04a'):
    e = empty(); w = []
    for x in (-.62, .62):
        q = empty((x, 0, .36), e); tube([(.33 * math.cos(a), 0, .33 * math.sin(a)) for a in [2 * pi * i / 40 for i in range(41)]], .045, mat('#1d1d22', .6), q); [tube([(-.31 * math.cos(a), 0, -.31 * math.sin(a)), (.31 * math.cos(a), 0, .31 * math.sin(a))], .008, mat('#c9ced6', .3), q) for a in (0, .8, 1.57, 2.36)]; w.append(q)
    c = mat(col, .3)
    for a, b in (((-.62, 0, .36), (0, 0, .32)), ((0, 0, .32), (.42, 0, .8)), ((-.2, 0, .82), (0, 0, .32)), ((-.62, 0, .36), (-.18, 0, .74)), ((-.18, 0, .74), (.42, 0, .78)), ((.62, 0, .36), (.4, 0, 1.08))): tube([a, b], .042, c, e)
    ball((.17, .1, .05), (-.22, 0, .87), '#1d1d22', e); tube([(.4, -.3, 1.12), (.4, 0, 1.08), (.4, .3, 1.12)], .025, '#1d1d22', e); box((.22, .3, .2), (.72, 0, .98), mat('#1d1d22', .6), e); return e, w
