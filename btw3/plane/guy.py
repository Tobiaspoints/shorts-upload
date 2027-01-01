"""The deadpan people: normal-sized bodies, small round heads, dot eyes, plain matte clay. Same pose() words as kit.Char. exec() after kit."""
class Guy:
    def __init__(s, skin='#f3dcc0', top='#3f7d4b', legs='#3c4257', hair='#5a3320', style='short', fat=1., tall=1., shoe='#1c1e26', blush_=True):
        s.skin, s.fat, s.h0 = skin, fat, .45; s.root = empty(); s.body = empty(par=s.root); SK = mat(skin, .75); T = mat(top, .9, noise=.05); s.T = T; f = fat
        s.torso = lathe([(0, .36), (.27 * f, .37), (.3 * f, .5), (.285 * f, .72), (.31 * f, .95), (.3, 1.1 * tall), (.19, 1.21 * tall), (.09, 1.25 * tall), (0, 1.26 * tall)], (0, 0, 0), T, s.body, sc=(1, .66, 1)); s.sz = 1.1 * tall; s.nz = 1.25 * tall
        s.head = empty((0, 0, s.nz + .2), s.body); H = s.head; cyl(.075, .2, (0, 0, -.2), SK, H, bev=0); s.A = (.2, .19, .228)
        ball(s.A, (0, 0, 0), SK, H); [ball((.028, .045, .055), (x * .2, .01, -.01), SK, H) for x in (-1, 1)]; ball((.036, .045, .034), (0, -.2, -.02), mat(shade(skin, .9), .7), H)
        s.eyes = []; W_ = mat('#ffffff', .35); P = mat('#0d0b0b', .25)
        for x in (-1, 1):
            e = empty((x * .078, s.surf(.078, .05) + .018, .05), H); ball((.05, .03, .056), (0, 0, 0), W_, e); s.eyes.append((e, ball((.019, .008, .021), (0, -.028, 0), P, e)))
        s.brows = [tube([(0, 0, 0)] * 5, .015, mat(shade(hair, .62), .9), H) for _ in (0, 1)]; s.mo = ball((1, 1, 1), (0, 0, 0), mat('#5a1519', .7), H); s.tg = ball((1, 1, 1), (0, 0, 0), mat('#d4625c', .7), H); s.ln = tube([(0, 0, 0)] * 9, .0085, mat('#6b2a26', .8), H)
        HM = mat(hair, .9, noise=.08)
        if style != 'bald':
            def fn(b):
                bmesh.ops.create_uvsphere(b, u_segments=32, v_segments=24, radius=1); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < (.42 if v.co.y < -.2 else (-.05 if v.co.y < .15 else -.45))], context='VERTS')
            o = add(bm_mesh(fn, HM), (0, .008, .005), sc=(.208, .2, .238), par=H); o.modifiers.new('s', 'SOLIDIFY').thickness = .09; o.modifiers['s'].offset = 1
        if style == 'bob': [tube([(x * .2, .03, .08), (x * .235, .02, -.06), (x * .2, .02, -.22)], .05, HM, H) for x in (-1, 1)]; ball((.2, .1, .22), (0, .13, -.06), HM, H)
        if style == 'bun': ball(.085, (0, .06, .29), HM, H)
        if style == 'sides': pass
        s.arms = [tube([(0, 0, 0)] * 16, .082, T, s.body) for _ in (0, 1)]; s.hands = []
        for x in (-1, 1):
            h = empty(par=s.body); ball((.05, .034, .062), (0, 0, -.03), SK, h); [ball((.015, .018, .042), (k * .025, 0, -.088), SK, h) for k in (-1, 0, 1)]; ball((.016, .018, .036), (-x * .05, -.015, -.03), SK, h, (0, x * .7, 0)); s.hands.append(h)
        s.legs = [(tube([(0, 0, 0)] * 12, .1, mat(legs, .9), s.root), ball((.075, .15, .06), (0, 0, 0), mat(shoe, .6), s.root)) for _ in (0, 1)]; s.seed = (len(bpy.data.objects) * .37) % 9; s.pose()
    def surf(s, x, z): a, b, c = s.A; return -b * math.sqrt(max(.02, 1 - (x / a) ** 2 - (z / c) ** 2))
    def pose(s, loc=None, rz=None, lean=0., side=0., bob=0., head=(0, 0, 0), look=(0, 0), lid=.0, brow=(0, 0), mouth=None, L=None, R=None, t=0., sit=True, pop=1., tremble=0., Lr=(0, 0, 0), Rr=(0, 0, 0), feet=None, **k):
        if loc is not None: s.root.location = loc
        if rz is not None: s.root.rotation_euler = (0, 0, rz)
        br = math.sin(t * 2.2 + s.seed); s.body.location = (0, 0, bob + .004 * br); s.body.rotation_euler = (lean, side, 0); s.head.rotation_euler = (head[1], head[2], head[0]); s.head.location.x = tremble * math.sin(t * 70)
        bl = (t + s.seed) % 3.4; b = 1 - ss(abs(bl - .1), 0, .08) if bl < .3 else 0
        for i, (e, p) in enumerate(s.eyes):
            o = 1 - max(cl(lid), b) * .93; e.scale = (pop, pop, pop * o); p.location = (cl(look[0] * .03, -.026, .026), -.026, cl(look[1] * .032, -.03, .03))
            sg = -1 if i == 0 else 1; P = []
            for j in range(5): u = j / 4 - .5; x = sg * (.078 + u * .085); z = .117 + brow[0] * .02 + u * brow[1] * .05 - u * u * .03; P.append((x, s.surf(x, z) - .012, z))
            set_tube(s.brows[i], P)
        m = {**dict(open=0., smile=0., wide=.05), **(mouth or {})}; op = min(1.05, m['open']); w = min(.1, max(m['wide'] * .42, .066 * op)); z0 = -.105
        s.mo.hide_render = s.tg.hide_render = op < .06; s.ln.hide_render = op >= .06; h = .012 + .06 * op; s.mo.location = (0, s.surf(0, z0 - h * .3) + .004, z0 - h * .3); s.mo.scale = (w * (.75 + .25 * (1 - op)), .018, h); s.mo.rotation_euler = (-.35, 0, 0); s.tg.location = (0, s.surf(0, z0 - h * .7) - .002, z0 - h * .72); s.tg.scale = (w * .5, .014, h * .3); s.tg.rotation_euler = (-.35, 0, 0)
        set_tube(s.ln, [(w * u, s.surf(w * u, z0 + m['smile'] * .035 * (u * u - .4)) - .004, z0 + m['smile'] * .035 * (u * u - .4)) for u in [-1 + i / 4 for i in range(9)]])
        for i, (T_, rr) in enumerate(((L, Lr), (R, Rr))):
            sg = -1 if i == 0 else 1; S = Vector((sg * .27 * max(1, .5 + .5 * s.fat), 0, s.sz - .03)); T_ = Vector(T_) if T_ else Vector((sg * .17, -.3, .5)); D = T_ - S; l = min(D.length, .78); T_ = S + D.normalized() * l
            bend = math.sqrt(max(0, .41 ** 2 - (l / 2) ** 2)); out_ = Vector((sg * .95, .35, -.35)); out_ -= D.normalized() * out_.dot(D.normalized()); E_ = (S + T_) / 2 + out_.normalized() * bend
            P = [S.lerp(E_, q / 7) for q in range(8)] + [E_.lerp(T_, (q + 1) / 8) for q in range(8)]
            for _ in range(3): P = [P[0]] + [(P[j - 1] + P[j] * 2 + P[j + 1]) / 4 for j in range(1, 15)] + [P[-1]]
            set_tube(s.arms[i], P, (1.12, .72)); s.hands[i].location = T_; d = (P[-1] - P[-3]).normalized(); s.hands[i].rotation_euler = (Vector((0, 0, -1)).rotation_difference(d).to_matrix() @ Euler(rr).to_matrix()).to_euler()
        for i, (lg, ft) in enumerate(s.legs):
            sg = -1 if i == 0 else 1; hp = Vector((sg * .13 * s.fat, 0, .45)); kn = Vector((sg * .16 * s.fat, -.46, .47)) if sit else Vector((sg * .14, -.02, 0)); an = Vector((sg * .16 * s.fat, -.44, .06)) if sit else Vector((sg * .15, 0, -.42))
            P = [hp.lerp(kn, q / 5) for q in range(6)] + [kn.lerp(an, (q + 1) / 6) for q in range(6)]; P = [P[0]] + [(P[j - 1] + P[j] * 2 + P[j + 1]) / 4 for j in range(1, 11)] + [P[-1]]; set_tube(lg, P, (1.15, .8)); ft.location = an + Vector((0, -.07, -.02))
def pcap(c, big=1., col='#1d2440'):   # pilot's cap; the new one's is far too big
    e = empty((0, .0, .135), c.head); e.scale = (big,) * 3; cyl(.212, .07, (0, 0, .0), mat(col, .8), e, r2=.222, bev=.008); ball((.27, .255, .052), (0, .0, .07), mat(col, .85), e); torus(.217, .012, (0, 0, -.022), mat('#111318', .4), e, n=40)
    ball((.16, .1, .014), (0, -.2, -.035), mat('#111318', .25), e, (.35, 0, 0)); ball((.032, .016, .032), (0, -.222, .02), mat(BRASS, .35, metal=.7), e); [tube([(0, -.225, .02), (x * .05, -.222, .03), (x * .085, -.212, .022)], .008, mat(BRASS, .35, metal=.7), e) for x in (-1, 1)]; return e
def ptie(c, stripes):
    tube([(0, -.1, c.nz - .03), (0, -.205, c.nz - .2), (0, -.21, .8), (0, -.205, .62)], .032, mat('#161b30', .8), c.body, (.8, 1.35)); ball((.034, .02, .028), (0, -.12, c.nz - .05), mat('#161b30', .8), c.body)
    for x in (-1, 1): [tube([(x * .12, -.11, c.nz - .0), (x * .03, -.14, c.nz - .07)], .022, mat('#ffffff', .9), c.body)]; q = empty((x * .225, -.0, c.nz - .075), c.body); q.rotation_euler = (0, x * .55, 0); box((.13, .11, .03), (0, 0, .012), mat('#161b30', .8), q, bev=.01); [box((.018, .115, .01), (-.04 + .027 * i, 0, .029), mat('#e8b84a', .5, .3), q, bev=0) for i in range(stripes)]
def gtache(c, col, k=1.): [tube([(x * .005, -.2, -.062), (x * .045 * k, -.198, -.07), (x * .085 * k, -.178, -.088)], .02 * k, mat(col, .95), c.head, (1.2, .5)) for x in (-1, 1)]
def gspecs(c):
    for x in (-1, 1): o = torus(.062, .0065, (x * .078, -.222, .05), mat('#111111', .4), c.head); o.rotation_euler = (pi / 2, 0, 0)
    tube([(-.018, -.226, .055), (.018, -.226, .055)], .006, mat('#111111', .4), c.head)
