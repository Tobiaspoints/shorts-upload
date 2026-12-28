"""Back Then Was Worse: clay-style 3D cartoon kit for Blender (bpy). Everything is built in code."""
import bpy, bmesh, math, random
from mathutils import Vector, Euler, Matrix

pi = math.pi
def lerp(a, b, k): return a + (b - a) * k
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(x, a=0., b=1.):
    k = cl((x - a) / (b - a)); return k * k * (3 - 2 * k)
def back(x, a=0., b=1.):  # overshoot
    k = cl((x - a) / (b - a)) - 1; return 1 + 2.7 * k ** 3 + 1.7 * k * k
def V(*a): return Vector(a)

def reset(samples=20, w=1080, h=1920):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.max_bounces = 4
    s.cycles.denoising_prefilter = 'FAST'; s.cycles.denoising_quality = 'BALANCED'
    s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2; s.cycles.transmission_bounces = 4
    s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .05
    s.cycles.sample_clamp_indirect = 3
    s.render.use_persistent_data = True
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
    s.render.image_settings.file_format = 'PNG'
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Punchy'
    except Exception: pass
    s.view_settings.gamma = 1.0; s.view_settings.exposure = .8
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); s.collection.objects.link(co)
    s.camera = co; cam.lens = 40; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
    return s, co

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]
_m = {}
def mat(hexc, rough=.62, emit=0, metal=0, glass=0, noise=0):
    k = (hexc, rough, emit, metal, glass, noise)
    if k in _m:
        try: _m[k].name; return _m[k]
        except ReferenceError: pass
    m = bpy.data.materials.new(hexc); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(hexc); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = .35
    if emit:
        b.inputs['Emission Color'].default_value = lin(hexc); b.inputs['Emission Strength'].default_value = emit
    if glass:
        b.inputs['Alpha'].default_value = glass; b.inputs['Roughness'].default_value = .05
    if noise:  # soft hand-made mottling
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.5; n.inputs['Detail'].default_value = 3
        r = nt.nodes.new('ShaderNodeValToRGB'); c = lin(hexc)
        r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
        r.color_ramp.elements[0].color = [x * (1 - noise) for x in c[:3]] + [1]
        r.color_ramp.elements[1].color = [min(1, x * (1 + noise)) for x in c[:3]] + [1]
        nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color'])
    _m[k] = m; return m
def M(m): return mat(m) if isinstance(m, str) else m

COL = [None]
def use(c):
    COL[0] = bpy.data.collections.get(c)
    if COL[0] is None:
        COL[0] = bpy.data.collections.new(c); bpy.context.scene.collection.children.link(COL[0])
def show(*names):
    for c in bpy.context.scene.collection.children:
        c.hide_render = c.name not in names; c.hide_viewport = c.hide_render

def add(data, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), par=None, name='o'):
    o = bpy.data.objects.new(name, data); COL[0].objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = sc; o.parent = par; return o
def empty(loc=(0, 0, 0), par=None): return add(None, loc, par=par, name='e')

def mesh(v, f, m, smooth=True):
    me = bpy.data.meshes.new('m'); me.from_pydata([tuple(x) for x in v], [], f); me.materials.append(M(m))
    if smooth: me.shade_smooth()
    me.update(); return me
def bm_mesh(fn, m, smooth=True):
    b = bmesh.new(); fn(b); me = bpy.data.meshes.new('m'); b.to_mesh(me); b.free(); me.materials.append(M(m))
    if smooth: me.shade_smooth()
    return me
def ball(r, loc, m, par=None, rot=(0, 0, 0)):
    if not isinstance(r, (tuple, list)): r = (r, r, r)
    me = bm_mesh(lambda b: bmesh.ops.create_uvsphere(b, u_segments=28, v_segments=18, radius=1), m)
    return add(me, loc, rot, r, par)
def dome(r, m, par=None, loc=(0, 0, 0)):
    def f(b):
        bmesh.ops.create_uvsphere(b, u_segments=28, v_segments=20, radius=r)
        bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < -1e-4], context='VERTS')
    o = add(bm_mesh(f, m), loc, par=par); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; return o
def box(size, loc, m, par=None, rot=(0, 0, 0), bev=.03, seg=3):
    def f(b):
        bmesh.ops.create_cube(b, size=1)
        for v in b.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    o = add(bm_mesh(f, m), loc, rot, par=par)
    if bev:
        d = o.modifiers.new('b', 'BEVEL'); d.width = min(bev, min(size) * .45); d.segments = seg
    return o
def lathe(prof, loc, m, par=None, rot=(0, 0, 0), sc=(1, 1, 1), n=36, sub=6):
    P = [Vector(p) for p in prof]; Q = []
    for i in range(len(P) - 1):  # Catmull-Rom smoothing
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(sub):
            t = j / sub
            Q.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    Q.append(P[-1]); v = []; f = []
    for q in Q:
        for k in range(n): v.append((max(0.0005, q.x) * math.cos(2 * pi * k / n), max(0.0005, q.x) * math.sin(2 * pi * k / n), q.y))
    for i in range(len(Q) - 1):
        for k in range(n): f.append((i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k))
    return add(mesh(v, f, m), loc, rot, sc, par)
def cyl(r, h, loc, m, par=None, rot=(0, 0, 0), bev=.02, r2=None):
    o = add(bm_mesh(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=36, radius1=r, radius2=r if r2 is None else r2, depth=h), m, False), loc, rot, par=par)
    if bev:
        d = o.modifiers.new('b', 'BEVEL'); d.width = bev; d.segments = 3; d.limit_method = 'ANGLE'
    o.data.shade_smooth(); w = o.modifiers.new('n', 'WEIGHTED_NORMAL') if False else None
    return o

def tube(pts, r, m, par=None, taper=None):
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.use_fill_caps = True
    sp = c.splines.new('POLY'); sp.points.add(len(pts) - 1); c.materials.append(M(m))
    o = add(c, par=par); set_tube(o, pts, taper); return o
def set_tube(o, pts, taper=None):
    sp = o.data.splines[0]
    for i, p in enumerate(pts):
        sp.points[i].co = (p[0], p[1], p[2], 1)
        sp.points[i].radius = 1 if taper is None else lerp(taper[0], taper[1], i / (len(pts) - 1))
def bez(a, b, c, n=12):
    a, b, c = Vector(a), Vector(b), Vector(c)
    return [(1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for t in [i / (n - 1) for i in range(n)]]
def text(s, loc, m, size=.3, par=None, rot=(pi / 2, 0, 0), font=None, ext=.01):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = ext
    if font: c.font = bpy.data.fonts.load(font, check_existing=True)
    c.materials.append(M(m)); return add(c, loc, rot, par=par)

def sun(rot, e, col='#fff1d6', ang=.12):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.color = lin(col)[:3]; l.angle = ang; return add(l, rot=rot)
def area(loc, tgt, e, size=2., col='#ffffff'):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = lin(col)[:3]; l.size = size
    o = add(l, loc); o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def world(top, bot, e=1.):
    nt = bpy.context.scene.world.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputWorld'); b = nt.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value = e
    g = nt.nodes.new('ShaderNodeTexCoord'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); r = nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position = .0; r.color_ramp.elements[1].position = .45
    r.color_ramp.elements[0].color = lin(bot); r.color_ramp.elements[1].color = lin(top)
    nt.links.new(g.outputs['Generated'], s.inputs[0]); nt.links.new(s.outputs['Z'], r.inputs[0])
    nt.links.new(r.outputs[0], b.inputs[0]); nt.links.new(b.outputs[0], o.inputs[0])

SHAKE = [0.]
def look(cam, pos, tgt, lens=40, roll=0, t=0., hand=.012, dof=None):
    """Aim the camera; `hand` adds slow handheld drift so no shot is ever frozen."""
    a = hand + SHAKE[0]
    p = Vector(pos) + Vector((math.sin(t * 1.7) + .5 * math.sin(t * 3.1), 0, math.sin(t * 1.3 + 1) + .5 * math.sin(t * 2.7))) * a
    if SHAKE[0]: p += Vector((math.sin(t * 61), 0, math.cos(t * 53))) * SHAKE[0]
    cam.location = p; q = (Vector(tgt) - p).to_track_quat('-Z', 'Y')
    cam.rotation_euler = (q.to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')).to_euler(); cam.data.lens = lens
    d = cam.data.dof; d.use_dof = True; d.focus_distance = (Vector(dof or tgt) - p).length; d.aperture_fstop = 1.4


class Char:
    """Big-headed clay character facing -Y. All posing goes through .pose()."""
    def __init__(s, skin='#e8ab84', top='#5b86b8', legs='#39435c', shoe='#2b2623', fat=1., tall=1., robe=False, nose=1., sleeve=None, jaw=1., eye='#5a3b22'):
        s.skin = skin; s.fat = fat; s.h0 = .62 * tall; s.robe = robe; s.jaw = jaw
        s.root = empty(); s.body = empty(par=s.root); sk = mat(skin, .55); cheek = mat(skin, .55)
        T = mat(top, .8, noise=.08); s.T = T
        if robe:
            s.torso = lathe([(0, 0), (.44 * fat, .01), (.42 * fat, .2), (.33 * fat, .6), (.29 * fat, .95 * tall), (.2, 1.18 * tall), (0, 1.24 * tall)], (0, 0, .02), T, s.body, sc=(1, .82, 1))
        else:
            s.torso = lathe([(0, 0), (.24 * fat, .02), (.32 * fat, .16), (.32 * fat, .34), (.25 * fat, .58), (.15, .7), (0, .73)], (0, 0, s.h0 - .1), T, s.body, sc=(1, .84, 1))
        s.nz = (1.2 * tall) if robe else s.h0 + .58
        s.head = empty((0, 0, s.nz + .42), s.body); H = s.head
        cyl(.1, .3, (0, 0, -.48), sk, H, bev=0)
        s.el = [(.0, (.47, .44, .5)), (-.2, (.42 * jaw, .41, .36))]
        v = []; f = []; K, n = 30, 40
        for i in range(K + 1):
            z = -.56 * jaw_z(i / K) + .5 * (1 - jaw_z(i / K)); A, B = s.rad(z)
            for k in range(n): v.append((A * math.cos(2 * pi * k / n), B * math.sin(2 * pi * k / n), z))
        for i in range(K):
            for k in range(n): f.append((i * n + k, (i + 1) * n + k, (i + 1) * n + (k + 1) % n, i * n + (k + 1) % n))
        add(mesh(v, f, sk), par=H)
        for x in (-1, 1):
            e = ball((.07, .1, .13), (x * .47, .03, -.03), sk, H, (0, 0, x * .35))
            ball((.03, .05, .07), (x * .5, -.03, -.03), mat(shade(skin, .72)), H, (0, 0, x * .35))
        ball((.085 * nose, .13 * nose, .095 * nose), (0, -.49, -.07), mat(blush(skin), .5), H)
        s.eyes = []; W = mat('#fbf7ef', .2); P = mat('#16110f', .12); I = mat(eye, .25)
        for x in (-1, 1):
            c = empty((x * .175, -.335, .1), H); ball(.142, (0, 0, 0), W, c)
            ir = ball((.074, .022, .074), (0, -.125, 0), I, c); pu = ball((.043, .012, .043), (0, -.15, 0), P, c)
            gl = ball(.014, (0, -.17, 0), mat('#ffffff', .1, 1.5), c)
            up = dome(.17, sk, c); lo = dome(.167, sk, c)
            s.eyes.append((c, ir, pu, gl, up, lo))
        s.hair = '#4a2f1d'; s.brows = [tube([(0, 0, 0)] * 6, .028, s.hair, H) for _ in (0, 1)]
        s.mo = s._mouth(H)
        s.arms = []; s.hands = []; SL = mat(sleeve or top, .8, noise=.08)
        for x in (-1, 1):
            s.arms.append((tube([(0, 0, 0)] * 12, .092 * (1.15 if robe else 1), SL, s.body), tube([(0, 0, 0)] * 6, .062, sk, s.body)))
            h = empty(par=s.body); ball((.085, .065, .095), (0, 0, 0), sk, h)
            for k in (-1, 0, 1): ball((.03, .032, .068), (k * .05, 0, -.095), sk, h, (0, -k * .12, 0))
            ball((.03, .032, .062), (-x * .088, -.02, -.02), sk, h, (0, x * .8, 0)); s.hands.append(h)
        s.legs = []
        if not robe:
            for x in (-1, 1):
                f = empty(par=s.root); ball((.115, .19, .085), (0, -.06, .07), mat(shoe, .5), f)
                s.legs.append((tube([(0, 0, 0)] * 10, .105, mat(legs, .8), s.root), f))
        s.seed = random.Random(len(bpy.data.objects)).random() * 9; s.pose()

    def rad(s, z):
        A = B = 0
        for z0, (a, b, c) in s.el:
            k = math.sqrt(max(0, 1 - ((z - z0) / c) ** 2)); A += (a * k) ** 8; B += (b * k) ** 8
        return max(A ** .125, 1e-3), max(B ** .125, 1e-3)
    def surf(s, x, z):
        A, B = s.rad(z); return -B * math.sqrt(max(0, 1 - (x / A) ** 2))
    def _mouth(s, H):
        N, R = 28, 5; out = []
        for m, off in (('#4a1216', .010), ('#fffaf0', .016), ('#d8605f', .014)):
            f = [(0, 1 + k, 1 + (k + 1) % N) for k in range(N)]
            for r in range(R - 1):
                for k in range(N): f.append((1 + r * N + k, 1 + (r + 1) * N + k, 1 + (r + 1) * N + (k + 1) % N, 1 + r * N + (k + 1) % N))
            o = add(mesh([(0, 0, 0)] * (1 + N * R), f, mat(m, .5)), par=H); out.append((o, off))
        out.append((tube([(0, 0, 0)] * 13, .016, shade(s.skin, .42), H), 0)); s.N, s.R = N, R; return out
    def mouth(s, open=0., wide=.13, smile=0., x0=0., teeth=1.):
        zc = -.27; N, R = s.N, s.R; h = open * .15
        def P(u, v, off):  # u,v in unit disc
            x = x0 + u * wide; z = zc + v * h * (1 if v < 0 else .55) + smile * (u * u - .3) * .11 ; return Vector((x, s.surf(x, z) - off, z))
        for i, (o, off) in enumerate(s.mo[:3]):
            o.hide_render = open < .06 or (i == 1 and teeth <= 0)
            if o.hide_render: continue
            v = [None] * (1 + N * R)
            def mp(a, b):
                if i == 0: return a, b
                if i == 1: return a * .93, max(b, .32) * .93 if b > -2 else b
                return a * .62, min(-.42 + b * .1, b) * .93 if b < 0 else -.42 + b * .22
            v[0] = P(*mp(0, 0), off)
            for r in range(R):
                for k in range(N):
                    q = (r + 1) / R; a = 2 * pi * k / N; v[1 + r * N + k] = P(*mp(q * math.cos(a), q * math.sin(a)), off)
            o.data.vertices.foreach_set('co', [c for p in v for c in p]); o.data.update()
        ln = s.mo[3][0]; ln.hide_render = open >= .06
        set_tube(ln, [P(-1 + i / 6, 0, .004) for i in range(13)], None)

    def pose(s, loc=None, rz=None, lean=0., side=0., bob=0., head=(0, 0, 0), look=(0, 0), lid=.12, low=0., brow=(0, 0), brow2=None, mouth=None, L=None, R=None,
             Lr=(0, 0, 0), Rr=(0, 0, 0), feet=None, t=0., squash=1., elbow=1., sit=False):
        """head = yaw, pitch, roll. brow = height, anger. L/R = hand positions in body space (x right of frame = R)."""
        if loc is not None: s.root.location = loc
        if rz is not None: s.root.rotation_euler = (0, 0, rz)
        br = math.sin(t * 2.2 + s.seed)
        s.body.location = (0, 0, bob + .006 * br); s.body.rotation_euler = (lean, side, 0)
        s.body.scale = (1 / math.sqrt(squash), 1 / math.sqrt(squash), squash)
        s.head.rotation_euler = Euler((head[1] + .012 * br, head[2], head[0] + .015 * math.sin(t * 1.1 + s.seed)), 'ZXY' if False else 'XYZ')
        bl = (t + s.seed) % 3.1; b = 1 - ss(abs(bl - .1), 0, .09) if bl < .3 else 0
        for i, (c, ir, pu, gl, up, lo) in enumerate(s.eyes):
            d = Vector((look[0], -1, look[1])).normalized(); q = Vector((0, -1, 0)).rotation_difference(d).to_euler()
            for o, k in ((ir, .124), (pu, .14)): o.location = d * k; o.rotation_euler = q
            gl.location = d * .146 + Vector((.022, 0, .026))
            l = max(lid if not isinstance(lid, tuple) else lid[i], b)
            for o in (ir, pu, gl): o.hide_render = l > .93
            up.rotation_euler = (lerp(-.55, 1.45, l), 0, 0); lo.rotation_euler = (pi + lerp(.75, -.3, low), 0, 0)
            sg = -1 if i == 0 else 1; bw = brow if brow2 is None or i == 0 else brow2
            pts = []
            for k in range(6):
                u = (k / 5 - .5); x = sg * (.18 + u * .24); z = .3 + bw[0] * .1 + u * bw[1] * .16 - abs(u) ** 2 * .1
                pts.append((x, s.surf(x, z) - .012, z))
            set_tube(s.brows[i], pts, (1.15, .7))
        s.mouth(**(mouth or {}))
        for i, (H, Hr) in enumerate(((L, Lr), (R, Rr))):
            sg = -1 if i == 0 else 1; z = s.nz - .14
            S = Vector((sg * (.2 * max(1, s.fat * .95) + .02), 0, z)); H = Vector(H) if H else Vector((sg * (.36 * s.fat + .08), -.05, z - .56))
            mid = (S + H) / 2 + Vector((sg * .2, .12, -.12)) * elbow * cl(1.3 - (H - S).length)
            p = bez(S, mid, H, 18); a, h = s.arms[i]; set_tube(a, p[:12], (1.05, .95)); set_tube(h, p[11:17])
            s.hands[i].location = H; d = (p[-1] - p[-4]).normalized()
            q = Vector((0, 0, -1)).rotation_difference(d); s.hands[i].rotation_euler = (q.to_matrix() @ Euler(Hr).to_matrix()).to_euler()
        for i, (lg, ft) in enumerate(s.legs):
            sg = -1 if i == 0 else 1; F = Vector(feet[i]) if feet else Vector((sg * .15 * s.fat, 0, 0)); hip = Vector((sg * .12 * s.fat, 0, s.h0 + bob))
            if sit: k = Vector((sg * .17 * s.fat, -.46, s.h0 + bob)); set_tube(lg, bez(hip, k + Vector((0, -.12, .06)), F + V(0, 0, .12), 10))
            else: set_tube(lg, bez(hip, (hip + F) / 2 + V(0, -.05, 0), F + V(0, 0, .12), 10))
            ft.location = F
    def hold(s, side, ob, loc=(0, 0, 0), rot=(0, 0, 0)):
        ob.parent = s.hands[0 if side == 'L' else 1]; ob.location = loc; ob.rotation_euler = rot

def jaw_z(t): return .5 - .5 * math.cos(pi * t)
def shade(h, k):
    h = h.lstrip('#'); return '#' + ''.join('%02x' % int(cl(int(h[i:i + 2], 16) * k, 0, 255)) for i in (0, 2, 4))
def blush(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]; return '#%02x%02x%02x' % (min(255, int(r * 1.0)), int(g * .84), int(b * .84))

def tufts(H, col, spec, r=.13):
    """Chunky clay hair: list of (x,y,z,scale)."""
    m = mat(col, .7)
    for x, y, z, k in spec: ball((r * k, r * k, r * k * .85), (x, y, z), m, H)
def cap_hair(H, col, z=.06, front=.18):
    def f(b):
        bmesh.ops.create_uvsphere(b, u_segments=32, v_segments=24, radius=1)
        bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < (.42 if v.co.y < -.25 else -.25)], context='VERTS')
    o = add(bm_mesh(f, mat(col, .7)), (0, .02, z * .5), sc=(.5, .475, .54), par=H); o.modifiers.new('s', 'SOLIDIFY').thickness = .08; return o
def freeze():
    """Snapshot every object; the returned function puts them all back, so a frame never depends on which frame was drawn before it (frames are split across machines)."""
    S = [(o, o.parent, o.location.copy(), o.rotation_euler.copy(), o.scale.copy(), o.hide_render, o.hide_viewport, o.data.energy if o.type == 'LIGHT' else None) for o in bpy.data.objects]
    def back_():
        for o, p, l, r, s, h, v, e in S:
            if o.parent != p: o.parent = p
            o.location = l; o.rotation_euler = r; o.scale = s; o.hide_render = h; o.hide_viewport = v
            if e is not None: o.data.energy = e
    return back_
