"""Carlsen v Karjakin, New York 2016, 50.Qh6+. usage: film.py <timeline.json> <outdir> <mode> [scale%] [samples]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from set3d import *
TL = json.load(open(sys.argv[1]))['lines']; FPS = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
s, cam = reset(int(sys.argv[5]) if len(sys.argv) > 5 else 9); s.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s.view_settings.exposure = 1.2
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def W(i, w, k=0):
    m = [x[1] for x in TL[i]['words'] if norm(x[0]).startswith(norm(w))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
def A(i): return TL[i]['at']
def E(i): return TL[i]['at'] + TL[i]['d']
POS = dict(wK='h1', wQ='f4', wRc='c1', wRf='f5', wPe='e4', wPf='f3', wPh='h2', wPi='h5', bK='g8', bQ='f2', bR='a2', bB='e7', bPb='b6', bPd='d6', bPf='f7', bPg='g7')
LATE = {**POS, 'wRc': 'c8', 'bK': 'h7'}; world('#1a2550', '#0c1024', .5)

# ---------------------------------------------------------------- stage
use('STAGE')
box((11, 9, .1), (0, 1, -.05), mat('#3d2a63', .55, noise=.06), bev=0); box((11, .2, 7), (0, 4.4, 3.5), mat('#1d2f6e', .85, noise=.05), bev=0)
for x in (-1, 1): box((.9, .3, 7), (x * 2.35, 4.2, 3.5), mat('#c8324a', .9, noise=.08), bev=.1); box((.06, .32, 7), (x * 1.86, 4.1, 3.5), mat('#ffcf4a', .4, .5), bev=0)
box((3.3, .16, 2.15), (0, 4.0, 3.75), mat('#0d1330', .4), bev=.08); box((3.44, .1, 2.29), (0, 4.06, 3.75), mat('#ffcf4a', .35, .35), bev=.1)
tx = lambda s_, x, z, k, c, e=1.3: text(s_, (x, 3.9, z), mat(c, .4, e), k, font=FONT, ext=.02)
tx('WORLD CHAMPIONSHIP', 0, 4.55, .27, '#ffd92e'); tx('NEW YORK 2016', 0, 4.25, .19, '#ffffff'); tx('CARLSEN', -.85, 3.85, .25, '#8fd0ff'); tx('KARJAKIN', .85, 3.85, .25, '#ff9d86'); tx('-', 0, 3.3, .5, '#ffffff')
S66 = [tx('6', -.85, 3.28, .8, '#ffffff'), tx('6', .85, 3.28, .8, '#ffffff')]; S21 = [tx('2', -.85, 3.28, .8, '#ffd92e'), tx('1', .85, 3.28, .8, '#ffffff')]; S31 = [tx('3', -.85, 3.28, .8, '#ffd92e'), tx('1', .85, 3.28, .8, '#ffffff')]; TB = tx('TIEBREAK', 0, 2.83, .17, '#ffd92e')
PEG = [peg(-2.1 + i * .7, 3.0 + .35 * (i % 2), .75 + .1 * (i % 2), i) for i in range(7)]; box((5.4, .12, .8), (0, 2.55, .42), mat('#16204d', .7), bev=.04)
box((1.5, 1.3, .08), (0, 0, .74), mat('#7a4a2a', .45, noise=.1), bev=.03); box((1.36, 1.16, .5), (0, 0, .46), mat('#223a86', .85, noise=.05), bev=.05); cyl(.32, .5, (0, 0, .22), '#4d2f1c')
TOP = .83; B1 = Board((0, 0, TOP), .128, POS, -pi / 2)
for x in (-1, 1): box((.62, .7, .1), (x * 1.3, 0, .46), mat('#2b2b38', .6), bev=.05); box((.1, .66, 1.0), (x * 1.66, 0, .95), mat('#2b2b38', .6), bev=.05); cyl(.06, .42, (x * 1.3, 0, .22), mat('#9aa2b4', .3, metal=.8))
CL = empty((0, .68, TOP - .05)); box((.42, .13, .2), (0, 0, .1), mat('#1c1c24', .4), CL, bev=.03); CT = [text('25:00', (-.1, -.07, .1), mat('#7dffb0', .4, 1.4), .075, CL, font=FONT), text('25:00', (.1, -.07, .1), mat('#ff7f6a', .4, 1.4), .075, CL, font=FONT)]
MC, SK = magnus(), karjakin()
area((-1.6, -3.4, 3.9), (0, 0, 1.2), 230, 1.6, '#ffe8cc'); area((2.8, -2.2, 3.2), (0, 0, 1.2), 130, 1.2, '#cfdcff'); area((0, 2.4, 4.6), (0, 0, 1.3), 170, 1.2, '#ffd9a0'); area((0, 1.2, 5.2), (0, 4, 2), 120, 2, '#9fb4ff')
HAT = lathe([(.3, 0), (.2, .26), (.09, .52), (0, .66)], (.02, -.02, .5), mat('#ff4f8b', .6), MC.head); [lathe([(r + .012, z), (r + .02, z + .035), (r - .005, z + .07)], (0, 0, 0), mat(c, .5), HAT) for r, z, c in ((.262, .08, '#ffd92e'), (.17, .3, '#3fd0c0'))]; ball(.09, (0, 0, .67), mat('#ffd92e', .7), HAT)
CAKE = empty((0, 0, 0)); lathe([(0, 0), (.3, 0), (.31, .05), (.3, .22), (.27, .25), (0, .25)], (0, 0, 0), mat('#fff1e2', .7), CAKE); lathe([(.29, .18), (.325, .2), (.29, .26), (0, .27)], (0, 0, 0), mat('#ff7fa8', .5), CAKE)
for x, n in ((-.085, '2'), (.085, '6')): text(n, (x, 0, .42), mat('#ffd92e', .5, .5), .34, CAKE, font=FONT, ext=.025); FL = ball((.022, .022, .045), (x, 0, .6), mat('#ffb03a', .5, 5), CAKE)
CONF = [(box((.06, .01, .035), (0, 0, -9), mat(c, .6), bev=0), random.Random(i).random(), random.Random(i + 99).random(), random.Random(i + 7).random()) for i in range(90) for c in [['#ffd92e', '#ff4f8b', '#3fd0c0', '#7fa8ff', '#ff8a3a'][i % 5]]]
DROP = [ball((.03, .02, .045), (0, 0, 0), mat('#8fd8ff', .08), SK.head) for _ in range(2)]

# ---------------------------------------------------------------- big board
use('BIG')
box((30, 30, .1), (0, 0, -.36), mat('#35509c', .85, noise=.05), bev=0); B2 = Board((0, 0, 0), .5, LATE, 0, True)
for a, b in (('f2', 'g2'), ('h7', 'h6'), ('g7', 'h6')): B2.arrow(a, b)
area((-3.5, -3, 6), (0, 0, 0), 520, 2.2, '#fff0d8'); area((4, 3, 5), (0, 0, 0), 230, 2, '#cfdcff'); area((0, -7, 4.5), (0, 0, 0), 120, 2, '#ffffff')

# ---------------------------------------------------------------- city
use('CITY')
R = random.Random(4); box((60, 60, .1), (0, 10, -.05), mat('#16305e', .25), bev=0); WN = [mat('#ffd98a', .5, 1.6), mat('#ffeebf', .5, 1.2), mat('#2a3763', .6)]
for i in range(34):
    y = 3 + (i % 3) * 2.2; x = -7 + (i // 3) * 1.27 + R.uniform(-.2, .2); h = R.uniform(1.6, 4.4) + (i % 3) * .9; w = R.uniform(.8, 1.1); box((w, .9, h), (x, y, h / 2), mat(R.choice(['#34457f', '#3d3a78', '#2c5480', '#51407f']), .7), bev=.03)
    if abs(x) < 3.4:
        for a in range(3):
            for b in range(int(h / .42)): box((.15, .02, .2), (x + (a - 1) * w * .29, y - .46, .3 + b * .42), WN[R.choice([0, 0, 1, 2])], bev=0)
E_B = empty((.1, 5.6, 0))  # a stepped art-deco tower with a spire
for w, h, z in ((1.7, 3.6, 0), (1.3, 1.6, 3.6), (.9, .8, 5.2), (.5, .5, 6.0)):
    box((w, w, h), (0, 0, z + h / 2), mat('#6a5aa0', .7), E_B, bev=.03)
    for a in range(5):
        for b in range(int(h / .36)): box((w * .1, .02, .2), ((a - 2) * w * .19, -w / 2 - .01, z + .25 + b * .36), WN[R.choice([0, 0, 1])], E_B, bev=0)
lathe([(.16, 0), (.1, .3), (.03, .9), (0, 1.5)], (0, 0, 6.5), mat('#ffcf4a', .4, .8), E_B); ball(1.0, (-2.2, 12, 9.4), mat('#fff4cf', .6, 1.6))
area((-4, -5, 7), (0, 4, 2), 900, 4, '#9fb4ff'); area((3, 0, 1), (0, 5, 3), 260, 2, '#ff9dc0')
def tree(o): return [o] + [y for x in o.children for y in tree(x)]
for o in tree(SK.root): bpy.data.collections['BIG'].objects.link(o)  # Karjakin also peers over the big board
RESET = freeze()

# ---------------------------------------------------------------- acting
MR, KR = pi / 2, -pi / 2
def hand_to(c, w):
    """World point -> the character's body space, so a hand lands exactly there."""
    a = c.root.rotation_euler[2]; p = Vector(w) - c.root.location; p = Vector((p.x * math.cos(a) + p.y * math.sin(a), -p.x * math.sin(a) + p.y * math.cos(a), p.z)) - c.body.location; return c.body.rotation_euler.to_matrix().inverted() @ p
def sit(c, sg, t, rz=None, lean=.12, reach=None, side='L', **k):
    k.setdefault('head', (0, .12, 0)); x = 1.3 * sg; c.root.location = (x, 0, 0); c.root.rotation_euler = (0, 0, rz if rz is not None else -sg * pi / 2); c.body.rotation_euler = (lean, 0, 0); c.body.location = (0, 0, 0)
    rest = lambda y: hand_to(c, (sg * .74, y * (1 if sg < 0 else 1), .84)); near, far = rest(-.42), rest(.42)
    H = dict(L=near, R=far) if sg < 0 else dict(L=far, R=near)
    if reach is not None: H['L' if sg < 0 else 'R'] = hand_to(c, reach)
    H.update({q: k.pop(q) for q in ('L', 'R') if q in k}); c.pose(loc=(x, 0, 0), rz=c.root.rotation_euler[2], lean=lean, t=t, sit=True, feet=[(-.16, -.45, 0), (.16, -.45, 0)], L=H['L'], R=H['R'], **k)
SMILE = dict(open=0, wide=.15, smile=1.1); GRIN = dict(open=.55, wide=.17, smile=1.1); FLAT = dict(open=0, wide=.1, smile=-.2); GASP = dict(open=1., wide=.1, smile=-.3); SAD = dict(open=0, wide=.13, smile=-1.2)
def peek(t, mood='calm', look_=(0, -.5)):
    m = dict(calm=dict(mouth=FLAT, brow=(.2, .5), lid=.15), smug=dict(mouth=SMILE, brow=(.4, .8), lid=.28), worry=dict(mouth=SAD, brow=(.8, -1.1), lid=.05), gasp=dict(mouth=GASP, brow=(1.4, -.9), lid=0.))[mood]
    for d in DROP: d.scale = (0, 0, 0)
    SK.root.scale = (1.75,) * 3; SK.pose(loc=(0, 3.0, -2.45), rz=0, lean=-.1, t=t, head=(.05 * math.sin(t * 1.3), -.5, 0), look=look_, L=(-.72, -.42, 1.5), R=(.72, -.42, 1.5), Lr=(-.9, 0, 0), Rr=(-.9, 0, 0), **m)
def stage(t, score=None, hat=False, cake=False, sweat=False, hype=0.):
    show('STAGE'); S66[0].hide_render = S66[1].hide_render = score != 66; S21[0].hide_render = S21[1].hide_render = score != 21; S31[0].hide_render = S31[1].hide_render = score != 31; TB.hide_render = score not in (21, 31)
    SK.root.scale = (1, 1, 1); CT[0].hide_render = CT[1].hide_render = True
    HAT.scale = (1, 1, 1) if hat else (0.001,) * 3; CAKE.scale = (1, 1, 1) if cake else (.001,) * 3; CAKE.location = (0, -.25, TOP + .02) if cake else (0, 0, -5)
    for i, p in enumerate(PEG): p.location.z = .75 + .1 * (i % 2) + abs(math.sin(t * (5.5 if hype else 1) + i * 1.3)) * (.16 * hype + .015)
    for i, d in enumerate(DROP): u = (t * .7 + i * .5) % 1; d.scale = (.03, .02, .045) if sweat else (0, 0, 0); x = (-.3, .3)[i]; z = lerp(.28, -.1, u); d.location = (x, SK.surf(x, z) - .02, z)
def confetti(u):
    for b, x, y, z in CONF: h = 4.2 - (u * (1.1 + .7 * z) + 4 * y) % 4.4; b.location = (lerp(-1.9, 1.9, x) + .1 * math.sin(u * 3 + z * 9), lerp(-1.4, 1.6, z), h); b.rotation_euler = (u * 4 + x * 9, u * 3 + y * 9, z * 6)
def after(t): return dict(t=t, moves=[(-1, 'wRc', 'c8', None), (-1, 'bK', 'h7', None)])
def slam(t, T, land=True):
    """Magnus drops the queen on h6, right beside Karjakin's king."""
    k = ss(t, T - .5, T); w0 = V(.02, -.66, 1.27); w1 = B1.world('h6'); p = w0.lerp(w1, k) + V(0, 0, .2 * math.sin(pi * k)) if t < T else w1; B1.play(99, [(0, 'wRc', 'c8', None), (0, 'bK', 'h7', None)])
    q = B1.p['wQ']; a = p - B1.root.location; q.location = Vector((-a.y, a.x, a.z)) / B1.sq + V(0, 0, .03); g = q.location.copy(); q.location = (-(p.y) / B1.sq, p.x / B1.sq, (p.z - TOP) / B1.sq + .03); off = ss(t, T + .35, T + .9); return p + V(-.02 - .5 * off, -.02 - .1 * off, .24 + .25 * math.sin(pi * off) - .15 * off)

def hook(t, u, D, k, T=.62, other=False):
    stage(t, 21); h = slam(t, T); hit = ss(t, T, T + .12); SHAKE[0] = .02 * max(0, 1 - abs(t - T - .06) / .22) if t > T else 0
    sit(MC, -1, t, 1.2, lean=.3, reach=h, head=(-.25, .05, 0), look=(.1, -.45) if hit < .5 else (.05, .05), lid=.12, brow=(.5, .8), mouth=GRIN if hit < .5 else SMILE)
    sit(SK, 1, t, -1.2, lean=.05 - .1 * hit, head=(.25, .1 - .1 * hit, 0), look=(-.15, -.55), lid=.0 if hit else .15, brow=(1.4 * hit, -.8 * hit), mouth=GASP if hit > .5 else FLAT)
    if other: look(cam, (lerp(-.95, -.8, k), lerp(-2.55, -2.25, k), 1.95), (.6, 0, 1.22), 31, t=t, dof=(.7, -.2, 1.2))
    else: look(cam, (lerp(.95, .8, k), lerp(-2.6, -2.3, k), 1.95), (-.6, 0, 1.22), 31, t=t, dof=(-.6, -.2, 1.2))
    SHAKE[0] = 0
def shock(t, u, D, k):
    stage(t, 21); slam(9, 0); sit(MC, -1, t); z = ss(u, 0, .25)
    sit(SK, 1, t, -.35, lean=-.02, head=(0, .0, .06 * math.sin(t * 9) * (1 - k)), look=(-.2, -.55), lid=0, brow=(1.5, -.9), mouth=GASP, L=(-.34, -.42, 1.4), R=(.34, -.42, 1.4), Lr=(2.6, 0, 0), Rr=(2.6, 0, 0))
    look(cam, (lerp(.95, 1.05, k), lerp(-2.3, -1.85, k), 1.72), (1.27, 0, 1.48), 38, t=t, dof=(1.27, -.45, 1.55))
def bday(t, u, D, k, T=None):
    sc = 21 if T is None else 31; T = W(0, 'On') if T is None else T; stage(t, sc, True, True, hype=1); slam(9, 0); b = max(.01, back(t, T, T + .3)); HAT.scale = (b, b, b); confetti(u + 1); sit(SK, 1, t, mouth=FLAT)
    CAKE.location = (-1.15, -.74, .74 + .03 * math.sin(t * 7)); g = max(.01, back(t, T + .05, T + .35)) * .85; CAKE.scale = (g, g, g); c0 = CAKE.location; sit(MC, -1, t, .15, lean=.05); sit(MC, -1, t, .15, lean=.05, bob=.03 * abs(math.sin(t * 7)), head=(.06 * math.sin(t * 5), -.04, .1 * math.sin(t * 5)), look=(.1, 0), lid=.05, brow=(.9, -.2), mouth=GRIN, L=hand_to(MC, c0 + V(-.24, .06, .02)), R=hand_to(MC, c0 + V(.24, .06, .02)))
    look(cam, (-1.15, lerp(-3.6, -3.25, k), 1.85), (-1.2, 0, 1.52), 38, t=t, dof=(-1.2, -.45, 1.6))
def city(t, u, D, k): show('CITY'); look(cam, (lerp(-.7, .3, k), lerp(-6.5, -4.8, k), lerp(1.4, 2.6, k)), (0, 5, lerp(4.0, 4.5, k)), 27, t=t, dof=(0, 5, 4))
def portM(t, u, D, k):
    stage(t); B1.play(0); sit(SK, 1, t); sit(MC, -1, t, .3, lean=.02, head=(-.1 + .1 * k, .0, 0), look=(.05, .02), lid=.2, brow=(.4, .3), brow2=(1., -.2), mouth=SMILE, L=(-.12, -.5, .98), R=(.14, -.48, 1.0))
    look(cam, (lerp(-1.3, -1.0, k), lerp(-2.7, -2.4, k), 1.6), (-1.25, 0, 1.45), 38, t=t, dof=(-1.25, -.45, 1.6))
def portK(t, u, D, k):
    stage(t); B1.play(0); sit(MC, -1, t); sit(SK, 1, t, -.3, lean=.02, head=(.1 - .1 * k, .02, 0), look=(-.05, .02), lid=.18, brow=(.2, .7), mouth=FLAT, L=(-.13, -.48, 1.0), R=(.12, -.5, .98))
    look(cam, (lerp(1.3, 1.0, k), lerp(-2.7, -2.4, k), 1.6), (1.25, 0, 1.45), 38, t=t, dof=(1.25, -.45, 1.55))
def wide(t, u, D, k, sc=None):
    stage(t, sc); B1.play(0); sit(MC, -1, t, 1.15, look=(.1, -.5), head=(0, .25, 0), brow=(.1, .5)); sit(SK, 1, t, -1.15, look=(-.1, -.5), head=(0, .25, 0), brow=(.1, .5))
    look(cam, (lerp(-.5, .3, k), lerp(-5.6, -4.9, k), 2.5), (0, .6, 1.9), 33, t=t, dof=(0, 0, 1.3))
def score(t, u, D, k, sc=66, T=0.):
    stage(t, sc, hype=.4); B1.play(0); sit(MC, -1, t, 1.0, look=(.2, .3), head=(-.3, -.15, 0), brow=(.6, 0), mouth=SMILE if sc == 21 else FLAT); sit(SK, 1, t, -1.0, look=(-.2, .3), head=(.3, -.15, 0), brow=(.4, .2), mouth=SAD if sc == 21 else FLAT)
    for i, o in enumerate(S66 if sc == 66 else S21): b = max(.01, back(t, T + .15 * i, T + .15 * i + .25)); o.scale = (b, b, b)
    look(cam, (lerp(-.2, .2, k), lerp(-2.9, -2.5, k), 2.0), (0, 3, lerp(2.75, 2.95, k)), 34, t=t, dof=(0, 4, 3.5))
def clock(t, u, D, k):
    stage(t); B1.play(0); sit(MC, -1, t, 1.2, look=(.1, -.4)); sit(SK, 1, t, -1.2, look=(-.1, -.4))
    CT[0].hide_render = CT[1].hide_render = False; CL.location = (0, -.78, TOP - .05); CL.scale = (1.7,) * 3; CL.rotation_euler = (0, 0, .25 * math.sin(u * 2))
    look(cam, (lerp(-.3, .25, k), lerp(-3.0, -2.7, k), 1.7), (0, 0, 1.2), 34, t=t, dof=(0, -.7, 1))
def must(t, u, D, k):
    stage(t, 21, sweat=True); B1.play(0); sit(MC, -1, t)
    sit(SK, 1, t, -.35, lean=.2, head=(0, .1, 0), look=(-.25, -.45), lid=.25, brow=(-.3, 1.4), mouth=dict(open=0, wide=.1, smile=-.7), L=hand_to(SK, (.85, .3, .9)), R=(.3, -.42, 1.22), Rr=(2.6, 0, 0)); look(cam, (.8, lerp(-2.3, -1.75, k), 1.5), (1.2, 0, 1.45), 38, t=t, dof=(1.2, -.5, 1.5))
def closeK(t, u, D, k):
    stage(t, 21); B1.play(0); sit(MC, -1, t, 1.2, look=(.2, -.5), brow=(.8, -.8), mouth=FLAT); sit(SK, 1, t, -.8, lean=.25, head=(-.0, .1, 0), look=(-.3, .0), lid=.22, brow=(.3, 1.), mouth=SMILE); look(cam, (.1, lerp(-2.7, -2.4, k), 1.6), (.75, 0, 1.4), 36, t=t, dof=(1, -.4, 1.5))
def think(t, u, D, k):
    stage(t, 21); B1.play(0); sit(SK, 1, t); sit(MC, -1, t, .45, lean=.16, head=(.05, .16, .05), look=(.35 + .1 * math.sin(t * 2), -.55), lid=.1, brow=(.2, .8), brow2=(.9, 0), mouth=dict(open=0, wide=.08, smile=.2), L=(-.1, -.5, 1.13), Lr=(2.2, 0, 0)); look(cam, (-.85, lerp(-2.4, -2.05, k), 1.55), (-1.15, 0, 1.42), 38, t=t, dof=(-1.1, -.5, 1.5))
def idea(t, u, D, k):
    stage(t, 21); B1.play(0); g = ss(u, D * .45, D * .62); sit(SK, 1, t); sit(MC, -1, t, .3, lean=lerp(.16, .0, g), head=(0, .12 * (1 - g), .1 * g), look=(.3 * (1 - g), -.5 * (1 - g)), lid=.1 + .15 * g, brow=(.2 + .3 * g, .6), brow2=(.4 + 1.2 * g, -.2), mouth=SMILE if g > .5 else FLAT, L=(-.12, -.5, 1.1 - .1 * g)); look(cam, (-1.0, lerp(-2.35, -1.9, k), 1.6), (-1.2, 0, 1.47), 38, t=t, dof=(-1.2, -.45, 1.55))

BASE = [(0, 'wRc', 'c1', None)]
def cam2(t, k, zoom=1., at=(0, 0)): show('BIG'); look(cam, (at[0] * .7 + lerp(-.12, .12, k), -3.7 * zoom + at[1], 8.7 * zoom), (at[0], -.3 + at[1], 0), 38, t=t, hand=.006, dof=(at[0], at[1], .2))
Y, RD, G = '#ffd92e', '#ff4a3a', '#7fd84a'
T1, T2 = W(6, 'Rook') + .55, W(6, 'The') + .85
def early(t, more=(), marks=()):
    B2.start = POS; B2.play(t, more, marks); B2.start = LATE
def threat(t, u, D, k):
    h = W(5, 'right'); early(t, (), [(RD, 'f2', t - W(5, 'queen')), (RD, 'g2', t - h)]); B2.point('f2g2', (t - W(5, 'checkmate')) / .3, .9); peek(t, 'smug', (.0, -.3)); cam2(t, k)
def rook(t, u, D, k): early(t, [(T1, 'wRc', 'c8', None), (T2, 'bK', 'h7', None)], [(G, 'c1', t - T1 + .4), (G, 'c8', t - T1), (Y, 'h7', t - T2)]); peek(t, 'calm' if t < T1 else 'worry'); cam2(t, k)
def find(t, u, D, k): B2.play(t); peek(t, 'worry', (.3 * math.sin(t * 1.6), -.4)); cam2(t, k)
def offer(t, u, D, k): B2.play(t, [(0, 'wQ', 'h6', None)], [(Y, 'h6', 1)]); B2.point('h7h6', (t - W(8, 'two')) / .3, 1.0); B2.point('g7h6', (t - W(8, 'pieces')) / .3, 1.0); peek(t, 'worry', (.35, -.3)); cam2(t, k, lerp(1, .93, ss(k)), (lerp(0, .15, ss(k)), lerp(0, .1, ss(k))))
def kingx(t, u, D, k):
    a, b, c = W(9, 'takes') + .05, W(9, 'h8') + .05, E(9) - .55; B2.play(t, [(-1, 'wQ', 'h6', None), (a, 'bK', 'h6', 'wQ', c), (b, 'wRc', 'h8', None, c)], [(Y, 'h6', 1)] if t < b or t > c else [(G, 'h8', t - b), (RD, 'h6', t - b)]); peek(t, 'gasp' if b < t < c else 'worry', (.35, -.3)); cam2(t, k)
def pawnx(t, u, D, k):
    a, b = W(10, 'takes') + .05, W(10, 'f7') + .05; B2.play(t, [(-1, 'wQ', 'h6', None), (a, 'bPg', 'h6', 'wQ'), (b, 'wRf', 'f7', 'bPf')], [(Y, 'h6', 1)] if t < b else [(G, 'f7', t - b), (RD, 'h7', t - b)]); peek(t, 'gasp' if t > b else 'worry', (.35, -.3)); cam2(t, k)
def noesc(t, u, D, k):
    stage(t, 21); slam(9, 0); sit(MC, -1, t, .9, lean=-.02, head=(0, .02, 0), look=(.2, 0), mouth=SMILE, brow=(.5, 0), L=(-.12, -.42, .95), R=(.14, -.4, .97)); sit(SK, 1, t, -.9, lean=.2, head=(0, .3, 0), look=(-.2, -.6), brow=(.8, -1.2), mouth=SAD); look(cam, (lerp(-.3, .2, k), -4.9, 2.2), (0, 0, 1.45), 33, t=t, dof=(0, -.3, 1.2))
def beaten(t, u, D, k):
    stage(t, 21); slam(9, 0); sit(MC, -1, t); g = ss(u, .1, .5); sit(SK, 1, t, -.25, lean=.12 * g, head=(.05 * math.sin(t * 6), .22 * g, 0), look=(0, -.4), lid=.4 * g + .1, brow=(.9, -1.5), mouth=dict(open=.35, wide=.12, smile=-1.2), L=(-.45, lerp(-.3, -.32, g), lerp(1.1, 1.72, g)), R=(.45, lerp(-.3, -.32, g), lerp(1.1, 1.72, g)), Lr=(2.6, 0, .4), Rr=(2.6, 0, -.4)); look(cam, (1.05, lerp(-2.4, -2.1, k), 1.7), (1.28, 0, 1.46), 38, t=t, dof=(1.27, -.45, 1.5))
def shakeh(t, u, D, k):
    stage(t, 31, hype=1.); slam(9, 0); confetti(u); m = V(0, -.1, 1.22 + .045 * math.sin(t * 11))
    sit(MC, -1, t, 1.0, lean=.24, reach=m + V(-.07, 0, 0), head=(0, 0, 0), look=(.2, 0), brow=(.8, -.2), mouth=GRIN); sit(SK, 1, t, -1.0, lean=.24, reach=m + V(.07, 0, 0), head=(0, .06, 0), look=(-.2, 0), brow=(.6, -.5), mouth=dict(open=0, wide=.13, smile=.6)); look(cam, (lerp(.35, -.2, k), lerp(-5.0, -4.5, k), 2.3), (0, 0, 1.55), 33, t=t, dof=(0, -.2, 1.3))
def bday2(t, u, D, k): bday(t, u, D, k, W(12, 'on'))
def outro(t, u, D, k):
    stage(t, 31, True, True, hype=.6); slam(9, 0); confetti(u + 3); CAKE.location = (0, -.12, TOP + .02)
    for e in B1.p.values(): e.location.z = -60
    p = .5 + .5 * math.sin(t * 6)
    sit(MC, -1, t, .45, lean=.05, head=(-.1, -.02, .08 * math.sin(t * 4)), look=(-.0, .02), lid=.08, brow=(.9, -.2), mouth=dict(open=.25 + .4 * p, wide=.15, smile=1.), L=(-.5, -.32, 1.45 + .08 * p), Lr=(2.7, 0, 0)); sit(SK, 1, t, -.45, lean=.05, head=(.1, -.02, -.06 * math.sin(t * 4)), look=(0, .02), brow=(.7, -.2), mouth=SMILE)
    look(cam, (lerp(.15, -.1, k), lerp(-5.2, -4.8, k), 2.1), (0, 0, 1.6), 33, t=t, dof=(0, -.4, 1.5))
CUT = [(0, hook), (W(0, 'to') - .05, shock), (W(0, 'On') - .08, bday), (A(1), city), (W(1, 'Magnus') - .12, portM), (W(1, 'Sergey') - .12, portK), (W(1, 'for') - .05, wide),
       (A(2), lambda t, u, D, k: score(t, u, D, k, 66, W(2, 'Six') - .1)), (A(3), clock), (W(3, 'And') - .05, lambda t, u, D, k: score(t, u, D, k, 21, W(3, 'one') - .1)), (A(4), must), (A(5), closeK), (W(5, 'His') - .06, threat), (A(6), think), (W(6, 'Rook') - .06, rook),
       (A(7), idea), (W(7, 'Can') - .06, find), (A(8), lambda t, u, D, k: hook(t, u, D, k, W(8, 'h6'), True)), (W(8, 'He') - .06, offer), (A(9), kingx), (A(10), pawnx), (A(11), noesc), (W(11, 'Karjakin') - .06, beaten), (A(12), shakeh), (W(12, 'on') - .08, bday2), (A(13), outro)]
END = E(13)
def frame(f):
    RESET(); t = f / FPS; i = max(k for k, c in enumerate(CUT) if c[0] <= t + 1e-6); a = CUT[i][0]; b = CUT[i + 1][0] if i + 1 < len(CUT) else END
    CUT[i][1](t, t - a, b - a, (t - a) / (b - a)); s.render.filepath = f'{out}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    N = int(END * FPS); m = sys.argv[3]; pts = [c[0] for c in CUT] + [END]
    fs = range(N) if m == 'all' else range(int(m.split(':')[0]), N, int(m.split(':')[1])) if ':' in m else [int(x) for x in m.split(',')] if m[0] in '0123456789' else [int(lerp(a, b, .6) * FPS) for a, b in zip(pts, pts[1:])]
    for f in fs: frame(f)
    print('N', N, 'cuts', [round(c[0], 2) for c in CUT])
