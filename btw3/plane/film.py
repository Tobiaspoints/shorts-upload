"""First Day Gone Wrong: the plane with no fuel. usage: film.py <timeline.json> <outdir> <mode: cuts|all|k:n|1,2,3> [scale%] [samples]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); BK_ = os.path.join(HERE, '..', 'baker'); __file__ = os.path.join(BK_, 'base.py')
exec(open(__file__).read().split('# ---------------------------------------------------------------- night outside')[0].replace("'#f0b48c'", "'#f0c9a2'").replace('#f4efe4', '#f7f7f4'))   # hands, people parts, word timings

import numpy as np
_e = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'env.npy'); ENV = np.load(_e) if os.path.exists(_e) else None
NZ = lambda t, sd, f=1.: mn.noise(Vector((t * f + sd * 3.7, sd * 7.31, sd * 1.93 + .5))) * 1.4
_f = open(os.path.join(BK_, 'film.py')).read(); exec(_f[_f.index('DART ='):_f.index('# ------------------------------------------------------------ props')])   # talk(), act()
FONT = os.path.join(HERE, '..', 'fonts', 'title.ttf')
exec(open(os.path.join(HERE, 'guy.py')).read())
# ---------------------------------------------------------------- cockpit, seen from the nose looking in
use('COCKPIT'); GREY, DARK, TAN = mat('#7fa79c', .7), mat('#2b2f38', .6), mat('#b5743a', .8, noise=.06)
box((5, .1, 4), (0, 1.5, 1.2), mat('#8fb8aa', .8), bev=0); box((.95, .08, 2.3), (0, 1.43, .95), mat('#e9dcb8', .7), bev=.04); ball(.045, (.33, 1.36, .95), mat(BRASS, .3, metal=.8))
box((5, 3.4, .1), (0, 0, 2.62), mat('#d9cfae', .8), bev=.03); box((1.5, .9, .16), (0, .1, 2.52), DARK, bev=.04)
for i in range(7):
    for j in range(3): cyl(.032, .05, (-.54 + .18 * i, -.2 + .22 * j, 2.42), mat(('#ffd24a', '#e9eef2', '#6fd0ff')[(i * 2 + j) % 3], .4, 1.2), bev=.006)
for sg in (-1, 1):
    box((.1, 3.2, 1.2), (sg * 1.75, 0, .5), GREY, bev=.03); box((.1, .16, 1.6), (sg * 1.75, .75, 1.8), GREY, bev=.03); box((.12, 3.2, .3), (sg * 1.75, 0, 2.45), GREY, bev=.03)
    box((.78, .2, 1.15), (sg * .6, .42, 1.05), TAN, bev=.09); box((.46, .17, .3), (sg * .6, .42, 1.86), TAN, bev=.08); box((.8, .8, .2), (sg * .6, .05, .42), TAN, bev=.08)
    YK = empty((sg * .6, -.66, .86)); cyl(.035, .5, (0, .05, -.28), DARK, YK, bev=0); tube([(-.24, 0, .2), (-.24, 0, .0), (-.1, 0, -.05), (.1, 0, -.05), (.24, 0, 0), (.24, 0, .2)], .033, DARK, YK)
box((4, .7, .12), (0, -1.02, .84), mat('#20262f', .9), bev=.05); box((4, .1, 3), (0, -1.3, -.72), DARK, bev=.02)   # top of the dashboard
box((.5, .7, .5), (0, -.35, .5), DARK, bev=.05); [(cyl(.022, .26, (x, -.4, .86), '#c9ced6', rot=(.25, 0, 0), bev=0), ball((.05, .05, .045), (x, -.43, .99), mat('#f2f4f6', .3))) for x in (-.09, .09)]
CAP = Guy(skin='#dfa67c', top='#f7f7f4', hair='#b9bcc0', style='short', fat=1.16); pcap(CAP); gtache(CAP, '#c9ccd0', 1.1); ptie(CAP, 4)
YOU = Guy(skin='#f0c9a2', top='#f7f7f4', hair='#b5582a', fat=.92); YC = pcap(YOU, 1.22); YC.location.z = .165; YC.rotation_euler = (-.1, .1, 0); ptie(YOU, 1)
BDG = empty((.135, -.2, .98), YOU.body); BDG.rotation_euler = (-.05, .06, .25); box((.17, .014, .1), (0, 0, 0), mat('#ffd92e', .6), BDG, bev=.008); text('DAY 1', (0, -.009, 0), '#161b30', .06, BDG, font=FONT, ext=.001)
SW = ball((.011, .008, .018), (0, 0, 0), mat('#bfe8ff', .05, .25), YOU.head); SW.hide_render = True
use('COCK_L'); KEYL = area((-1.6, -3.2, 3.0), (0, 0, 1.3), 210, 1.5, '#ffe3b8'); FILL = area((1.8, -2.6, 1.2), (.3, 0, 1.4), 60, 2, '#bfe0ff'); area((0, .9, 2.5), (0, .2, 1.6), 30, 1.2, '#ffe2b0'); ALARM = area((0, -1.3, 1.1), (0, .3, 1.6), 1, .8, '#ff2a1a')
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
SKYM = mat('#8fd4ff', .5, 2.); [ball((.05, .15, .2), (sg * 1.87, y, 1.32), SKYM) for sg in (-1, 1) for y in [-.9 + 1.05 * i for i in range(10)]]; [tube([(sg * 1.82, y + .17 * math.cos(a), 1.32 + .22 * math.sin(a)) for a in [i * pi / 10 for i in range(21)]], .028, mat('#ffffff', .5)) for sg in (-1, 1) for y in [-.9 + 1.05 * i for i in range(10)]]
for sg in (-1, 1): box((.75, 11.5, .34), (sg * 1.35, 4.6, 2.12), mat('#e2e6ea', .5), bev=.12); [box((.012, .03, .2), (sg * .97, y, 2.1), DARK, bev=0) for y in [-.6 + 1.05 * i for i in range(10)]]
box((.24, 11, .03), (0, 4.6, 2.46), mat('#fff3d6', .5, 5), bev=.01)
PAX = []; PR = random.Random(8); SKINS, TOPS, HAIRS = ('#efc8a0', '#8d5a3c', '#f2cfae', '#c98a62', '#6e4630', '#e3b288'), ('#b8453c', '#d79a2c', '#3f7d6b', '#6a5a9c', '#3c6ea8', '#c77a8c', '#5f8a45', '#c9743a', '#e8e2d2', '#4a4f5c'), ('#3b2418', '#1a1512', '#d8a648', '#8a5a30', '#c9c6c0', '#b0522e')
for r_ in range(9):
    for c_, x in enumerate((-1.36, -.72, .72, 1.36)):
        y = .2 + 1.0 * r_; box((.56, .14, 1.02), (x, y + .26, .72), mat('#33588c', .9, noise=.06), bev=.06); box((.34, .12, .2), (x, y + .24, 1.16), mat('#e9eef4', .9), bev=.04); box((.56, .55, .14), (x, y - .02, .34), mat('#33588c', .9), bev=.05)
        c = Guy(SKINS[PR.randrange(6)], TOPS[PR.randrange(10)], hair=HAIRS[PR.randrange(6)], style=PR.choice(('short', 'short', 'bob', 'bun', 'short')), fat=PR.uniform(.88, 1.12)); c.root.scale = (.8,) * 3
        if PR.random() < .25: gspecs(c)
        elif PR.random() < .25: gtache(c, '#3b2418')
        PAX.append((c, x, y))
area((0, -1.6, 2.2), (0, 2, .9), 85, 1.6, '#ffe6c0'); area((0, 3, 2.35), (0, 3, 0), 60, 1.6, '#fff4e2')
# ---------------------------------------------------------------- shots
def scene(*n): show(*n)
def pov(p, tgt, lens, roll, t, f=4., dof=None, hand=.012): look(cam, p, tgt, lens, roll, t, hand, dof); cam.data.dof.aperture_fstop = f
def day(e=1.): world('#3fa2ee', '#d7f1ff', e)
def blink_(t, on=True): k = (.5 + .5 * math.sin(t * 13)) if on else 0.; LB.inputs['Emission Strength'].default_value = .1 + 9 * k; ALG.data.energy = 14 * k; ALARM.data.energy = 30 * k; return k
def s0(t, l, d, u):   # a full plane, nobody knows yet
    day(); scene('CABIN'); pov((.0, lerp(-2.3, -1.75, u), lerp(1.95, 1.85, u)), (0, 2.2, .72), 27, 0, t, f=9, dof=(0, .8, 1.1))
    for i, (c, x, y) in enumerate(PAX): act(c, t, None, 20 + i, loc=(x, y, .1), rz=0, e=.5, smile=.5 if i % 3 else -.1, brow=(.2, 0), lid=.0, L=(-.12, -.34, .62), R=(.12, -.34, .62))
def s1(t, l, d, u):   # the needle drops
    day(.5); scene('GAUGE', 'HANDS'); k = W(1, 'run') - .1; ND.rotation_euler = (0, lerp(-.55, -1.27, ss(t, A(1), k + .25)) + (.03 * math.sin(t * 50) if t > k + .2 else .01 * math.sin(t * 30)), 0); blink_(t, t > k); SHAKE[0] = .006 if t > k else 0
    pov((.05, lerp(-2.55, -2.05, ss(u)), .08), (0, 0, lerp(.16, .1, u)), 32, -.03, t, f=6, dof=(0, -.1, 0)); tp = abs(math.sin((t - A(1)) * 9)); HL.off(); HR.pose((.34, -.43 - .03 * tp, -1.35 - .1 * tp), (1.15, -.1, .5), (.03, .9, 1., 1.), elbow=(.75, -1.3, -.5), k=2.3, thumb=.6)
def s2(t, l, d, u):   # captain baffled, you know exactly why
    day(); scene('COCKPIT', 'COCK_L'); blink_(t); w = W(2, "you're") - .1; q = ss(t, w - .05, w + .3)
    if t < w: pov((0, lerp(-3.0, -2.8, u), 1.5), (0, 0, 1.22), 27, 0, t, f=8, dof=(0, -.2, 1.4))
    else: pov((.6, lerp(-1.75, -1.3, (t - w) / (E(2) - w)), 1.52), (.6, 0, 1.43), 27, 0, t, f=6, dof=(.6, -.2, 1.5))
    act(CAP, t, None, 3, loc=(-.6, .05, .1), rz=.1, e=.7, head=(.1, .2, .05), look=(.1, -.7), brow=(-.4, .9), smile=-.5, L=(-.25, -.42, .86), R=(.3, -.62 - .05 * abs(math.sin(t * 9)), .95))
    act(YOU, t, None, 7, loc=(.6, .05, .1), rz=0, e=.25, head=(0, .02, 0), look=(-.95 if t < w else lerp(0, -.95, ss(t, w + .9, w + 1.0)) if t < w + 1.6 else 0, 0), brow=(.9, -.7), smile=-.25, pop=1.15, L=(-.2, -.5, .84), R=(.2, -.5, .84))
def s3(t, l, d, u):   # this morning: first day, over the moon
    day(1.25); scene('COCKPIT', 'COCK_L'); blink_(t, False); ALARM.data.energy = 0; KEYL.data.energy = 210; pov((.35, lerp(-2.3, -2.1, u), 1.5), (.5, 0, 1.33), 27, 0, t, f=6, dof=(.6, -.2, 1.4)); k = W(3, 'first') - .1; p = back(t, k, k + .3)
    act(CAP, t, None, 3, loc=(-.52, .05, .1), e=.5, head=(.55, 0, 0), look=(.8, 0), lid=.3, brow=(-.2, .2), smile=-.3)
    act(YOU, t, None, 7, loc=(.6, .0, .1 + .03 * p), e=.5, head=(0, -.05, .05), look=(0, 0), brow=(1., 0), mouth=dict(open=.55, smile=1, wide=.17), L=(-.2, -.45, .84), R=lerp(V(.25, -.4, .84), V(.5, -.3, 1.42), p), Rr=(0, 0, 0))
def s4(t, l, d, u):   # the note
    day(.5); scene('GAUGE', 'NOTE'); blink_(t, False); k = W(4, 'gauge') - .15; p = ss(t, k, k + .16); ND.rotation_euler = (0, 2.2 + .12 * math.sin(t * 9), 0); HL.off(); HR.off()
    NT.location = (.02, lerp(-1.8, -.2, p), lerp(-.5, 0, p)); NT.scale = (lerp(1.5, 1, back(t, k, k + .3)),) * 3; NT.rotation_euler = (0, .07 + .03 * math.sin(t * 5) * (1 - u), 0); SHAKE[0] = .025 * (1 - ss(t, k + .16, k + .4)) if t > k + .14 else 0
    if t < k: NT.location = (0, 5, 0)
    pov((-.05, lerp(-2.5, -2.15, u), .1), (0, 0, .1), 31, .03, t, f=6, dof=(0, -.1, 0))
def s5(t, l, d, u):   # the sum
    day(.6); scene('CLIP', 'HANDS'); k = W(5, 'yourself') - .1; n = int(lerp(0, 6.99, cl((t - k) / .9))); TXP.data.body = 'POUNDS'[:n] or ' '; TXP.data.align_x = 'LEFT'; TXP.location = (-.43, -.014, .1); UND.hide_render = t < k + .95; [setattr(o, 'hide_render', t < k + 1.1) for o in SM]
    CP.rotation_euler = (-.12, .04 + .02 * math.sin(t * 2), 0); pov((.08, lerp(-2.5, -2.1, u), .12), (.03, 0, .02), 32, -.03, t, f=6, dof=(0, 0, .1))
    wr = t > k and t < k + 1.3; x = lerp(-.4, .46, cl((t - k) / .9)) if t < k + .95 else .5; tip = V(x + .02 * math.sin(t * 40) * wr, -.05, .1 + .05 * math.sin(t * 31) * wr - .12 * ss(t, k + 1, k + 1.2)); PEN.location = tip; PEN.rotation_euler = (.75, .55, 0)
    bpy.context.view_layer.update(); g = cam.matrix_basis.inverted() @ (tip + V(.17, -.2, .1)); HR.pose(tuple(g + V(.05, -.06, .05)), (1.0, .25, .7), (.75, .8, .9, 1.), elbow=(.6, -1.0, -.35), k=2.1, thumb=.9); HL.off()
def s6(t, l, d, u):   # proud... then it lands
    day(); scene('COCKPIT', 'COCK_L'); k = W(6, 'until') - .05; q = ss(t, k, k + .12); blink_(t, t > k); z = ss(t, k, E(6)); n_ = W(6, 'about') - .05; z2 = (t - n_) / (E(6) - n_)
    if t < n_: pov((.6, lerp(-1.9, -1.45, z), 1.52), (.6, 0, 1.42), 27, 0, t, f=6, dof=(.6, -.2, 1.5))
    else: pov((.6, lerp(-1.02, -.84, z2), 1.6), (.6, 0, 1.575), 30, 0, t, f=5, dof=(.6, -.15, 1.6), hand=.004)
    SW.hide_render = t < n_; SW.location = (.135, YOU.surf(.135, .0) + .0, lerp(.09, -.13, ss(z2, .1, .9))); SW.location.y = YOU.surf(.135, SW.location.z) - .004
    act(CAP, t, None, 3, loc=(-.6, .05, .1), e=.5, head=(.2, 0, 0), look=(.4, 0), brow=(.2, 1), smile=-.5)
    act(YOU, t, None, 7, loc=(.6, .05, .1), e=.5 - .45 * q, head=(0, lerp(-.14, .02, q), 0), look=(-.95 * ss(t, n_ + 1., n_ + 1.06) * (1 - ss(t, n_ + 1.7, n_ + 1.76)), 0), lid=lerp(.55, 0, q), pop=1 + .25 * q, brow=(lerp(.3, 1.3, q), lerp(0, -.9, q)), smile=lerp(1.3, -.3, q), tremble=.0025 * q, L=lerp(V(-.02, -.3, .95), V(-.2, -.5, .84), q), R=lerp(V(.02, -.33, 1.0), V(.2, -.5, .84), q))
CUT = [(A(i), globals()[f's{i}']) for i in range(len(TL))]; END = E(len(TL) - 1); SUB = [W(2, "you're"), W(6, 'until')]; RESET = freeze()
def frame(f):
    RESET(); s.view_settings.exposure = .95; SHAKE[0] = 0.; t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = sorted([c[0] for c in CUT] + SUB + [END])
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .7) * FPS) for a, b in zip(pts, pts[1:])]
    for f in fs: frame(f)
    print('N', N, list(fs)[:20])
