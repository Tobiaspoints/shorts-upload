"""First Day Gone Wrong: the plane with no fuel. usage: film.py <timeline.json> <outdir> <mode: cuts|all|k:n|1,2,3> [scale%] [samples]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); BK_ = os.path.join(HERE, '..', 'baker'); __file__ = os.path.join(BK_, 'base.py')
exec(open(__file__).read().split('# ---------------------------------------------------------------- night outside')[0])   # hands, people parts, word timings
import numpy as np
_e = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'env.npy'); ENV = np.load(_e) if os.path.exists(_e) else None
NZ = lambda t, sd, f=1.: mn.noise(Vector((t * f + sd * 3.7, sd * 7.31, sd * 1.93 + .5))) * 1.4
_f = open(os.path.join(BK_, 'film.py')).read(); exec(_f[_f.index('DART ='):_f.index('# ------------------------------------------------------------ props')])   # talk(), act()
FONT = os.path.join(HERE, '..', 'fonts', 'title.ttf')
def man(coll, skin, top, hair, tch=0, hat=False, hc=True, hb=0, **k):
    use(coll); c = Char(skin=skin, top=top, **{'legs': '#1d2433', **k}); hairc(c, hair); back_hair(c, hair)
    peaked(c) if hat else cap_hair(c.head, hair) if hc else None
    if tch: tache(c, hair, tch)
    if hb: ball((.49, .4, .42), (0, .1, .1), mat(hair, .75), c.head)
    return c
def pilot(c, n):
    z = c.h0; tube([(0, -.15, c.nz - .1), (0, -.265 * c.fat, c.nz - .24), (0, -.3 * c.fat, z + .2), (0, -.29 * c.fat, z + .06)], .045, mat('#1a2036', .7), c.body, (.7, 1.25))
    for x in (-1, 1):
        box((.17, .17, .035), (x * .21, -.02, c.nz - .035), mat('#1a2036', .7), c.body, (0, x * .45, 0), bev=.012); [box((.15, .022, .012), (x * .21, -.065 + .04 * i, c.nz - .012), mat(BRASS, .35, .4, metal=.3), c.body, (0, x * .45, 0), bev=.003) for i in range(n)]
# ---------------------------------------------------------------- cockpit, seen from the nose looking in
use('COCKPIT'); GREY, DARK, TAN = mat('#8fa3b5', .6), mat('#2a3140', .5), mat('#c9b48e', .8, noise=.06)
box((5, .1, 4), (0, 1.5, 1.2), mat('#a9bac8', .7), bev=0); box((.95, .08, 2.3), (0, 1.43, .95), mat('#d8e0e6', .6), bev=.04); ball(.045, (.33, 1.36, .95), mat(BRASS, .3, metal=.8))
box((5, 3.4, .1), (0, 0, 2.62), mat('#8b9dae', .7), bev=.03); box((1.5, .9, .16), (0, .1, 2.52), DARK, bev=.04)
for i in range(7):
    for j in range(3): cyl(.032, .05, (-.54 + .18 * i, -.2 + .22 * j, 2.42), mat(('#ffd24a', '#e9eef2', '#6fd0ff')[(i * 2 + j) % 3], .4, 1.2), bev=.006)
for sg in (-1, 1):
    box((.1, 3.2, 1.2), (sg * 1.75, 0, .5), GREY, bev=.03); box((.1, .16, 1.6), (sg * 1.75, .75, 1.8), GREY, bev=.03); box((.12, 3.2, .3), (sg * 1.75, 0, 2.45), GREY, bev=.03)
    box((.78, .2, 1.15), (sg * .66, .42, 1.05), TAN, bev=.09); box((.46, .17, .3), (sg * .66, .42, 1.86), TAN, bev=.08); box((.8, .8, .2), (sg * .66, .05, .42), TAN, bev=.08)
    YK = empty((sg * .66, -.66, .86)); cyl(.035, .5, (0, .05, -.28), DARK, YK, bev=0); tube([(-.24, 0, .2), (-.24, 0, .0), (-.1, 0, -.05), (.1, 0, -.05), (.24, 0, 0), (.24, 0, .2)], .033, DARK, YK)
box((4, .7, .12), (0, -1.02, .84), mat('#20262f', .9), bev=.05); box((4, .1, 3), (0, -1.3, -.72), DARK, bev=.02)   # top of the dashboard
box((.5, .7, .5), (0, -.35, .5), DARK, bev=.05); [(cyl(.022, .26, (x, -.4, .86), '#c9ced6', rot=(.25, 0, 0), bev=0), ball((.05, .05, .045), (x, -.43, .99), mat('#f2f4f6', .3))) for x in (-.09, .09)]
CAP = man('COCKPIT', '#eeb08a', '#f4f6f8', '#d9dce0', tch=1.25, hat=True, fat=1.22, nose=1.4, eye='#3b6fa0'); pilot(CAP, 4)
YOU = man('COCKPIT', '#f6c3a2', '#f4f6f8', '#c4632a', hc=False, hb=.5, fat=.9, nose=.95, eye='#4b7a4a'); pilot(YOU, 1)
[setattr(b.data, 'bevel_depth', .036) for b in YOU.brows]; [b.data.materials.__setitem__(0, mat('#8a3c18', .8)) for b in YOU.brows]; q = cap_hair(YOU.head, '#c4632a'); q.location = (0, .07, .11); q.rotation_euler = (-.16, 0, 0); tufts(YOU.head, '#c4632a', [(-.24, -.2, .54, 1.0), (-.07, -.25, .6, 1.15), (.12, -.22, .6, 1.05), (.28, -.15, .53, .9), (.02, -.02, .67, 1.)]); [ball((.017, .008, .017), (sg * (.15 + .05 * j), YOU.surf(.15 + .05 * j, -.1 - .03 * (j % 2)) - .004, -.1 - .03 * (j % 2)), '#c9824f', YOU.head) for sg in (-1, 1) for j in range(3)]
BDG = empty((.15, -.275, YOU.h0 + .35), YOU.body); BDG.scale = (.86,) * 3; BDG.rotation_euler = (-.12, 0, .3); box((.27, .025, .15), (0, 0, 0), mat('#ffd92e', .4), BDG, bev=.02); text('DAY 1', (0, -.017, 0), '#1a2036', .085, BDG, font=FONT, ext=.003)
HS = [torus(.53, .03, (0, .16, .03), DARK, c.head, (1, 1, 1)) for c in (YOU,)]; HS[0].rotation_euler = (pi / 2, 0, 0); [ball((.07, .14, .15), (sg * .52, 0, -.02), DARK, YOU.head) for sg in (-1, 1)]; tube([(-.52, -.06, -.1), (-.46, -.3, -.24), (-.2, -.5, -.29)], .013, DARK, YOU.head); ball((.045, .035, .035), (-.18, -.51, -.29), DARK, YOU.head)
use('COCK_L'); KEYL = area((-1.2, -3.4, 3.0), (0, 0, 1.4), 190, 2.2, '#fff0d8'); FILL = area((1.8, -2.6, 1.2), (.3, 0, 1.4), 60, 2, '#bfe0ff'); area((0, .9, 2.5), (0, .2, 1.6), 30, 1.2, '#ffe2b0'); ALARM = area((0, -1.3, 1.1), (0, .3, 1.6), 1, .8, '#ff2a1a')
# ---------------------------------------------------------------- the fuel gauge, close up
use('GAUGE'); box((3.4, .1, 5), (0, .06, 0), mat('#39465a', .55), bev=0)
def dial(x, z, r, face='#10141c'):
    e = empty((x, 0, z)); cyl(r * 1.14, .1, (0, -.03, 0), mat('#c3ccd6', .3, metal=.6), e, (pi / 2, 0, 0)); cyl(r, .1, (0, -.045, 0), mat(face, .4), e, (pi / 2, 0, 0), bev=.005); return e
def ticks(e, r, n, a0, a1, col='#ffffff', w=.02):
    for i in range(n): a = lerp(a0, a1, i / (n - 1)); box((w, .012, r * .15), (r * .84 * math.sin(a), -.1, r * .84 * math.cos(a)), mat(col if i else '#ff4a3a', .5, .5), e, (0, a, 0), bev=0)
for x, z, r, k in ((-.78, .98, .3, .5), (.78, .98, .3, -.9), (-.78, -1.0, .3, 1.9), (.78, -1.0, .3, -.2), (0, 1.42, .26, .9), (0, -1.45, .26, 2.3)): e = dial(x, z, r); ticks(e, r, 9, -2.2, 2.2, w=.012); q = empty((0, -.11, 0), e); q.rotation_euler = (0, k, 0); box((.022, .01, r * .75), (0, 0, r * .3), mat('#ffffff', .5, .6), q, bev=0)
DG = dial(0, 0, .66); ticks(DG, .66, 9, -1.25, 1.25, w=.03); tube([(.66 * .84 * math.sin(a), -.1, .66 * .84 * math.cos(a)) for a in [lerp(-1.25, -.75, i / 9) for i in range(10)]], .018, mat('#ff4a3a', .5, .8), DG)
text('E', (-.36, -.1, .0), mat('#ff5a4a', .5, 1), .2, DG, font=FONT); text('F', (.37, -.1, .0), mat('#ffffff', .5, .6), .2, DG, font=FONT); text('FUEL', (0, -.1, -.33), mat('#ffffff', .5, .6), .17, DG, font=FONT)
ND = empty((0, -.125, 0), DG); box((.045, .014, .5), (0, 0, .2), mat('#ffb020', .4, 1.2), ND, bev=.006); cyl(.075, .05, (0, -.125, 0), DARK, DG, (pi / 2, 0, 0))
LMPM = bpy.data.materials.new('lamp'); LMPM.use_nodes = True; LB = LMPM.node_tree.nodes['Principled BSDF']; LB.inputs['Base Color'].default_value = lin('#a01810'); LB.inputs['Emission Color'].default_value = lin('#ff2414'); LB.inputs['Roughness'].default_value = .2
for x in (-.34, .34): cyl(.12, .06, (x, -.02, .87), mat('#c3ccd6', .3, metal=.6), rot=(pi / 2, 0, 0)); ball((.095, .07, .095), (x, -.06, .87), LMPM)
area((-1.3, -2.6, 2.2), (0, 0, 0), 90, 1.6, '#fff2dc'); area((1.6, -2.2, -.6), (0, 0, 0), 28, 1.4, '#9fd0ff'); ALG = area((0, -.7, 1.0), (0, 0, .2), 1, .5, '#ff2a1a')
use('NOTE'); NT = empty((.02, -.2, .0)); box((.98, .008, .66), (0, 0, 0), mat('#ffe45e', .85), NT, bev=.002, seg=1); text('OUT OF', (0, -.008, .14), '#c22a1e', .24, NT, font=FONT, ext=.002); text('ORDER', (0, -.008, -.12), '#c22a1e', .27, NT, font=FONT, ext=.002); box((.34, .01, .12), (0, -.01, .33), mat('#eef2ee', .3, glass=.75), NT, (0, .05, 0), bev=.002, seg=1)
# ---------------------------------------------------------------- your sum on a clipboard
use('CLIP'); CP = empty(); box((1.34, .05, 1.86), (0, .03, 0), mat('#9a6334', .6, noise=.15), CP, bev=.03); box((1.18, .012, 1.62), (0, -.004, -.06), mat('#fbf8ee', .9), CP, bev=.004); box((.46, .06, .15), (0, -.03, .86), mat('#c3ccd6', .3, metal=.7), CP, bev=.03)
[box((1.06, .004, .006), (0, -.012, .5 - .155 * i), mat('#a9c6e6', .9), CP, bev=0) for i in range(8)]
INK = '#1f3fa8'; SUMS = [text(x, (0, -.014, z), INK, sz, CP, font=FONT, ext=.001) for x, z, sz in (('HOW MUCH FUEL?', .58, .125), ('22,300', .37, .19))]; TXP = text('POUNDS', (0, -.014, .1), INK, .25, CP, font=FONT, ext=.001); UND = tube([(-.44, -.016, -.05), (0, -.016, -.035), (.44, -.016, -.055)], .012, INK, CP)
SM = [tube([(.19 * math.cos(a), -.016, -.42 + .19 * math.sin(a)) for a in [i * pi / 12 for i in range(25)]], .011, INK, CP), tube([(.11 * math.cos(a), -.016, -.41 + .11 * math.sin(a)) for a in [pi + i * pi / 10 for i in range(11)]], .011, INK, CP)] + [ball((.018, .004, .03), (x, -.016, -.36), INK, CP) for x in (-.065, .065)]
PEN = empty(); cyl(.022, .5, (0, 0, .3), mat('#e5392b', .3), PEN, bev=.004); cyl(.004, .06, (0, 0, .025), '#222222', PEN, r2=.02, bev=0)
box((4, .05, 4), (0, .5, 0), mat('#4f86a8', .8), bev=0); area((-1.2, -2.2, 1.9), (0, 0, 0), 75, 1.5, '#fff4e0'); area((1.5, -1.8, 0), (0, 0, 0), 18, 1.5, '#cfe6ff')
# ---------------------------------------------------------------- the cabin full of people, looking down the aisle
use('CABIN'); WALL = mat('#f1efe8', .6)
n = 14; v = []; [v.extend([(1.95 * math.cos(a) , y, 1.05 + 1.5 * math.sin(a)) for a in [lerp(-.75, pi + .75, i / (n - 1)) for i in range(n)]]) for y in (-2.5, 12)]; add(mesh(v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], WALL))
box((4, 16, .1), (0, 5, -.05), mat('#3f5f8a', .95, noise=.1), bev=0); box((4, .1, 4), (0, 10.5, 1.2), mat('#c9d4dd', .7), bev=0); box((.9, .1, 2), (0, 10.42, .95), mat('#3f6fb0', .8), bev=.03)
SKYM = mat('#8fd4ff', .5, 3.2); [ball((.05, .15, .2), (sg * 1.87, y, 1.32), SKYM) for sg in (-1, 1) for y in [-.9 + 1.05 * i for i in range(10)]]; [tube([(sg * 1.82, y + .17 * math.cos(a), 1.32 + .22 * math.sin(a)) for a in [i * pi / 10 for i in range(21)]], .028, mat('#ffffff', .5)) for sg in (-1, 1) for y in [-.9 + 1.05 * i for i in range(10)]]
for sg in (-1, 1): box((.75, 11.5, .34), (sg * 1.35, 4.6, 2.12), mat('#e2e6ea', .5), bev=.12); [box((.012, .03, .2), (sg * .97, y, 2.1), DARK, bev=0) for y in [-.6 + 1.05 * i for i in range(10)]]
box((.24, 11, .03), (0, 4.6, 2.46), mat('#fff3d6', .5, 5), bev=.01)
PAX = []; PR = random.Random(8); SKINS, TOPS, HAIRS = ('#f2b896', '#8d5a3c', '#f6c9a8', '#c98a62', '#6e4630', '#e6a27c'), ('#e2574c', '#f2b134', '#3fa796', '#7a5cc2', '#3d7fd1', '#e8799c', '#6fae45', '#f08a3c'), ('#3b2418', '#1a1512', '#d8a648', '#8a5a30', '#d8d5cf', '#b0522e')
for r_ in range(6):
    for c_, x in enumerate((-1.33, -.68, .68, 1.33)):
        y = .2 + 1.15 * r_; box((.58, .16, .98), (x, y + .36, .78), mat('#3d68a8', .85, noise=.06), bev=.07); box((.38, .14, .2), (x, y + .34, 1.3), mat('#e9eef4', .9), bev=.05); box((.58, .55, .16), (x, y + .06, .36), mat('#3d68a8', .85), bev=.06)
        if r_ < 4: c = man('CABIN', SKINS[(r_ * 4 + c_ * 5) % 6], TOPS[(r_ * 4 + c_ * 3) % 8], HAIRS[(r_ * 5 + c_) % 6], tch=1.1 if (r_ + c_) % 5 == 2 else 0, fat=PR.uniform(.8, 1.02), nose=PR.uniform(.8, 1.3), legs='#39435c'); c.root.scale = (.62,) * 3; PAX.append((c, x, y))
        else: ball((.2, .19, .22), (x, y, 1.22), mat(SKINS[(r_ + c_) % 6], .6)); ball((.21, .2, .18), (x, y + .03, 1.31), mat(HAIRS[(r_ + c_ * 2) % 6], .8)); ball((.25, .18, .32), (x, y + .02, .85), mat(TOPS[(r_ * 3 + c_) % 8], .8))
area((0, -1.6, 2.2), (0, 2, .9), 75, 1.6, '#fff0d8'); area((0, 3, 2.35), (0, 3, 0), 60, 1.6, '#fff4e2')
CUPH = [empty(par=PAX[i][0].hands[1]) for i in (1, 2)]; [cyl(.07, .17, (0, -.06, -.06), mat('#ff8a3c', .3), e, (.3, 0, 0), r2=.09) for e in CUPH]
# ---------------------------------------------------------------- shots
def scene(*n): show(*n)
def pov(p, tgt, lens, roll, t, f=4., dof=None, hand=.012): look(cam, p, tgt, lens, roll, t, hand, dof); cam.data.dof.aperture_fstop = f
def day(e=1.): world('#3fa2ee', '#d7f1ff', e)
def blink_(t, on=True): k = (.5 + .5 * math.sin(t * 13)) if on else 0.; LB.inputs['Emission Strength'].default_value = .1 + 9 * k; ALG.data.energy = 14 * k; ALARM.data.energy = 30 * k; return k
def s0(t, l, d, u):   # everybody happy
    day(); scene('CABIN'); pov((.05, lerp(-2.35, -1.7, u), lerp(1.95, 1.85, u)), (0, 1.6, .72), 26, .02, t, f=7, dof=(0, .8, 1.1))
    for i, (c, x, y) in enumerate(PAX):
        up = .5 + .5 * math.sin(t * 5 + i * 1.7); w = i in (4, 7); act(c, t, None, 20 + i, loc=(x, y, .12), rz=(-.25 if x > 0 else .25) * (1 if abs(x) < 1 else .5), sit=True, smile=1.1, mouth=dict(open=(.35 + .4 * up) if i % 3 != 1 else 0, smile=1.1, wide=.16), brow=(.1, 0), lid=.02, e=1.5, R=(.45, -.45, 1.3 + .06 * up) if i in (1, 2) else None, L=(-.55, -.1, 1.75 + .1 * up) if w else None)
def s1(t, l, d, u):   # the needle drops
    day(.5); scene('GAUGE', 'HANDS'); k = W(1, 'run') - .1; ND.rotation_euler = (0, lerp(-.55, -1.27, ss(t, A(1), k + .25)) + (.03 * math.sin(t * 50) if t > k + .2 else .01 * math.sin(t * 30)), 0); blink_(t, t > k); SHAKE[0] = .006 if t > k else 0
    pov((.05, lerp(-2.55, -2.05, ss(u)), .08), (0, 0, lerp(.16, .1, u)), 32, -.03, t, f=6, dof=(0, -.1, 0)); tp = abs(math.sin((t - A(1)) * 9)); HL.off(); HR.pose((.34, -.43 - .03 * tp, -1.35 - .1 * tp), (1.15, -.1, .5), (.03, .9, 1., 1.), elbow=(.75, -1.3, -.5), k=2.3, thumb=.6)
def s2(t, l, d, u):   # captain baffled, you know exactly why
    day(); scene('COCKPIT', 'COCK_L'); blink_(t); w = W(2, "you're") - .1; q = ss(t, w - .1, w + .45); pov((lerp(.0, .42, q), lerp(-3.15, -2.05, q), lerp(1.62, 1.72, q)), (lerp(.0, .62, q), 0, lerp(1.45, 1.6, q)), 23, lerp(.0, .05, q), t, f=5, dof=(lerp(0, .6, q), -.2, 1.5))
    act(CAP, t, None, 3, loc=(-.66, .05, .1), rz=.1, sit=True, head=(-.1, .28, .1), look=(.1, -.4), brow=(.7, .7), smile=-.5, lid=.05, e=1.4, L=(-.3, -.75, .86), R=(.34, -.72 - .05 * math.sin(t * 16), .98))
    act(YOU, t, None, 7, loc=(.66, .05, .1), rz=lerp(0, -.12, q), sit=True, head=(lerp(.25, -.05, q), .02, lerp(-.05, .12, q)), look=(lerp(.5, -.75, ss(t, w + .7, w + .8)) if t > w + .7 else lerp(-.5, 0, q), 0), lid=.0, brow=(.5, -1.4), mouth=dict(open=.34, smile=-.25, wide=.19), L=(-.33, -.66, .96), R=(.37, -.66, .96), squash=1 - .03 * q)
def s3(t, l, d, u):   # this morning: first day, over the moon
    day(1.25); scene('COCKPIT', 'COCK_L'); blink_(t, False); ALARM.data.energy = 0; KEYL.data.energy = 300; b = back(l, .0, .35); pov((.45, lerp(-2.3, -2.0, u), 1.5), (.62, 0, 1.47), 24, -.05, t, f=5, dof=(.6, -.3, 1.4))
    act(CAP, t, None, 3, loc=(-.66, .05, .1), sit=True, head=(.5, 0, 0), look=(.5, 0), lid=.45, brow=(-.2, .3), smile=-.1); w = math.sin(t * 11) * .07
    act(YOU, t, None, 7, loc=(.66, .0, .06 + .05 * b), rz=-.1, sit=True, head=(-.02, -.04, .1 + .04 * math.sin(t * 6)), look=(-.05, .05), lid=.05, brow=(.7, 0), mouth=dict(open=.62, smile=1.25, wide=.2), L=(-.58 + w, -.35, 1.72), R=(.5, -.5, 1.12), e=1.3)
def s4(t, l, d, u):   # the note
    day(.5); scene('GAUGE', 'NOTE', 'HANDS'); blink_(t, False); k = W(4, 'gauge') - .15; p = ss(t, k, k + .16); ND.rotation_euler = (0, 2.2 + .12 * math.sin(t * 9), 0); HL.off(); HR.off()
    NT.location = (.02, lerp(-1.8, -.2, p), lerp(-.5, 0, p)); NT.scale = (lerp(1.5, 1, back(t, k, k + .3)),) * 3; NT.rotation_euler = (0, .07 + .03 * math.sin(t * 5) * (1 - u), 0); SHAKE[0] = .025 * (1 - ss(t, k + .16, k + .4)) if t > k + .14 else 0
    if t < k: NT.location = (0, 5, 0)
    pov((-.05, lerp(-2.5, -2.15, u), .1), (0, 0, .1), 31, .03, t, f=6, dof=(0, -.1, 0))
def s5(t, l, d, u):   # the sum
    day(.6); scene('CLIP', 'HANDS'); k = W(5, 'yourself') - .1; n = int(lerp(0, 6.99, cl((t - k) / .9))); TXP.data.body = 'POUNDS'[:n] or ' '; TXP.data.align_x = 'LEFT'; TXP.location = (-.43, -.014, .1); UND.hide_render = t < k + .95; [setattr(o, 'hide_render', t < k + 1.1) for o in SM]
    CP.rotation_euler = (-.12, .04 + .02 * math.sin(t * 2), 0); pov((.08, lerp(-2.5, -2.1, u), .12), (.03, 0, .02), 32, -.03, t, f=6, dof=(0, 0, .1))
    wr = t > k and t < k + 1.3; x = lerp(-.4, .46, cl((t - k) / .9)) if t < k + .95 else .5; tip = V(x + .02 * math.sin(t * 40) * wr, -.05, .1 + .05 * math.sin(t * 31) * wr - .12 * ss(t, k + 1, k + 1.2)); PEN.location = tip; PEN.rotation_euler = (.75, .55, 0)
    bpy.context.view_layer.update(); g = cam.matrix_basis.inverted() @ (tip + V(.17, -.2, .1)); HR.pose(tuple(g + V(.05, -.06, .05)), (1.0, .25, .7), (.75, .8, .9, 1.), elbow=(.6, -1.0, -.35), k=2.1, thumb=.9); HL.off()
def s6(t, l, d, u):   # proud... then it lands
    day(); scene('COCKPIT', 'COCK_L'); k = W(6, 'until') - .05; q = ss(t, k, k + .3); blink_(t, t > k); z = ss(t, k, E(6)); pov((lerp(.6, .66, z), lerp(-1.95, -1.3, z), 1.62), (.66, 0, lerp(1.52, 1.62, z)), 25, lerp(-.05, .04, z), t, f=5, dof=(.66, -.35, 1.5))
    act(CAP, t, None, 3, loc=(-.66, .05, .1), rz=.5 * ss(t, k + .5, k + 1.2), sit=True, head=(.2, 0, 0), look=(.4, 0), brow=(.2, 1), smile=-.5)
    act(YOU, t, None, 7, loc=(.66, .05, .1 - .03 * q), sit=True, e=1 - .6 * q, head=(lerp(-.06, 0, q), lerp(-.16, .04, q), lerp(.1, 0, q)), look=(lerp(-.1, 0, q), 0), lid=lerp(.42, .0, q), brow=(lerp(.2, .75, q), lerp(.1, -1.7, q)), mouth=dict(open=0, smile=lerp(1.4, -1.0, q), wide=lerp(.19, .1, q)), L=(-.33, -.66, .96), R=(.37, -.66, .96))
CUT = [(A(i), globals()[f's{i}']) for i in range(len(TL))]; END = E(len(TL) - 1); SUB = [W(2, "you're"), W(6, 'until')]; RESET = freeze()
def frame(f):
    RESET(); s.view_settings.exposure = 1.3; SHAKE[0] = 0.; t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .7) * FPS) for a, b in zip(pts, pts[1:])]
    for f in fs: frame(f)
    print('N', N, list(fs)[:20])
