"""Look test for the front door story. usage: look.py <block|guy> <out.png> [scale%] [samples]"""
import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_ + '/..')
from kit import *
MODE, OUT = sys.argv[1:3]; s, cam = reset(int(sys.argv[4]) if len(sys.argv) > 4 else 16); s.render.resolution_percentage = int(sys.argv[3]) if len(sys.argv) > 3 else 50
exec(open(H_ + '/../plane/guy.py').read().split('def pcap')[0]); FONT = H_ + '/../fonts/title.ttf'
class Bloc:   # our own toy people: chunky blocks with soft edges
    def __init__(s, skin, top, legs, hair, tall=1., fat=1., stripe=None):
        s.root = empty(); SK, T, L = mat(skin, .55), mat(top, .6), mat(legs, .65); f = fat; HM = mat(hair, .8)
        s.lg = [box((.25 * f, .28, .55), (x * .14 * f, 0, .3), L, s.root, bev=.045) for x in (-1, 1)]; [box((.26 * f, .4, .13), (x * .14 * f, -.06, .07), mat('#f4f4f4', .5), s.root, bev=.04) for x in (-1, 1)]
        box((.58 * f, .33 * (f ** 1.4), .62), (0, 0, .87), T, s.root, bev=.06)
        if stripe: [box((.03, .34, .5), (x * .17 * f, -.008, .87), mat(stripe, .6), s.root, bev=.005) for x in (-1, 1)]
        s.arm = []
        for x in (-1, 1):
            a = empty((x * (.29 * f + .11), 0, 1.13), s.root); box((.2, .24, .42), (0, 0, -.17), T, a, bev=.05); box((.19, .22, .18), (0, 0, -.46), SK, a, bev=.05); s.arm.append(a)
        h = s.head = empty((0, 0, 1.44), s.root); box((.52, .48, .48), (0, 0, 0), SK, h, bev=.11, seg=5); s.hair = HM
        for x in (-1, 1):
            ball((.082, .03, .1), (x * .115, -.236, .05), mat('#ffffff', .3), h); ball((.034, .02, .042), (x * .108, -.262, .05), mat('#15100e', .2), h)
            box((.15, .04, .034), (x * .12, -.245, .2), mat(shade(hair, .6), .8), h, (0, x * -.3, 0), bev=.01)
        s.mo = ball((.085, .03, .085), (0, -.235, -.13), mat('#4a1014', .6), h); ball((.05, .02, .03), (0, -.255, -.175), mat('#d4625c', .6), h)
    def crop(s):
        for p, z in (((0, .03, .25), (.56, .5, .13)), ((-.13, -.17, .28), (.2, .2, .15)), ((.08, -.19, .29), (.24, .18, .17)), ((0, .2, .1), (.55, .16, .36))): box(z, p, s.hair, s.head, bev=.045)
def brick():
    m = bpy.data.materials.new('brick'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .85; t = nt.nodes.new('ShaderNodeTexBrick'); c = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (pi / 2, 0, 0)
    t.inputs['Color1'].default_value = lin('#a9543a'); t.inputs['Color2'].default_value = lin('#8f4230'); t.inputs['Mortar'].default_value = lin('#cdbfa8'); t.inputs['Scale'].default_value = 2.6; t.inputs['Mortar Size'].default_value = .012; nt.links.new(c.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], t.inputs['Vector']); nt.links.new(t.outputs[0], b.inputs['Base Color']); return m
use('SET'); box((9, .3, 7), (0, .35, 3.2), brick(), bev=0); box((9, 9, .1), (0, -4, -.05), mat('#9a9a96', .9, noise=.12), bev=0); WH = mat('#f2efe6', .6)
def door(x, col, n, glow):
    box((1.22, .2, 2.5), (x, .17, 1.2), WH, bev=.03); box((1.0, .12, 2.22), (x, .05, 1.16), mat(col, .35), bev=.02); [box((.34, .05, .62), (x + k * .23, -.01, .58), mat(shade(col, .8), .4), bev=.02) for k in (-1, 1)]
    ball(.045, (x + .38, -.07, 1.08), mat('#d9a441', .3, metal=.8)); box((.3, .03, .07), (x, -.02, .98), mat('#d9a441', .3, metal=.8), bev=.01); box((1.5, .5, .14), (x, -.05, .07), mat('#c9c2b2', .8), bev=.03); box((1.4, .35, .12), (x, .1, 2.56), WH, bev=.03)
    box((.9, .06, .74), (x, -.03, 1.86), mat('#14161c', .4), bev=.03); text(n, (x, -.07, 1.86), mat(glow, .5, 3.2), .72, font=FONT, ext=.01)
    area((x, -.6, 1.8), (x, 0, 1.7), 6, .5, glow)
door(.72, '#2f6f5a', '1', '#ff3a22'); door(-.98, '#3a5f9c', '7', '#ffb02a')
for x in (2.3, -2.5): box((1.1, .2, 1.3), (x, .17, 1.6), WH, bev=.03); box((.95, .1, 1.15), (x, .1, 1.6), mat('#9fc4d8', .15), bev=.01)
for x in (-.9, 1.5): box((1.2, .2, 1.3), (x, .17, 4.1), WH, bev=.03); box((1.05, .1, 1.15), (x, .1, 4.1), mat('#9fc4d8', .15), bev=.01)
# Barry's jet ski
J = empty((-1.05, -1.75, .3)); J.rotation_euler = (0, 0, 1.0); lathe([(0, -.95), (.16, -.9), (.26, -.3), (.27, .4), (.16, .85), (0, 1.0)], (0, 0, .05), mat('#ffe23a', .25), J, (pi / 2, 0, 0), sc=(1, .62, 1)); box((.24, .7, .2), (0, .28, .27), mat('#22252d', .6), J, bev=.07); box((.28, .36, .22), (0, -.28, .28), mat('#e8402f', .3), J, (-.3, 0, 0), bev=.07); tube([(-.24, -.2, .5), (0, -.27, .5), (.24, -.2, .5)], .025, mat('#22252d', .5), J)
for y in (-.5, .5): box((.6, .14, .3), (0, y, -.12), mat('#7a5634', .8), J, bev=.02)
if MODE == 'block':
    Y = Bloc('#f0c29a', '#3b3f8f', '#2b2e38', '#7a4526', stripe='#ffffff'); Y.crop(); Y.root.location = (-.02, -2.3, 0); Y.root.rotation_euler = (0, 0, .12); Y.head.rotation_euler = (-.05, .08, -.05); Y.arm[1].rotation_euler = (.9, -1.5, 0); Y.arm[0].rotation_euler = (.5, .2, 0)
    B = Bloc('#eab08c', '#f2f2ee', '#5a6b7c', '#8f8a84', fat=1.3); B.root.location = (-1.3, -.75, 0); B.root.rotation_euler = (0, 0, .3); B.head.rotation_euler = (0, 0, .25); box((.3, .05, .07), (0, -.25, -.06), mat('#6b5a4c', .9), B.head, bev=.02); B.mo.scale = (.03, .02, .02); B.arm[0].rotation_euler = (1.3, 0, 0); [box((.09, .46, .2), (x * .25, .03, .08), B.hair, B.head, bev=.04) for x in (-1, 1)]
else:
    Y = Guy('#f0c9a2', '#3b3f8f', '#2b2e38', '#7a4526'); Y.pose(loc=(-.02, -2.3, .42), rz=.12, sit=False, pop=1.3, lid=0, brow=(1.3, -.8), mouth=dict(open=.9), L=(-.3, -.3, .75), R=(.62, .35, 1.35), look=(0, 0), t=1)
    B = Guy('#eab08c', '#f2f2ee', '#5a6b7c', '#8f8a84', fat=1.35); B.pose(loc=(-1.3, -.75, .42), rz=.3, sit=False, lid=.3, L=(-.1, -.45, .9), R=(.4, -.1, .5), look=(.6, 0), mouth=dict(smile=-.5), t=1)
[ball((.3, .28, .3), (1.75 + .3 * (i % 3), -.5 - .35 * (i // 3), .2 + .22 * (i % 2)), mat('#4f9a3c', .95, noise=.2)) for i in range(9)]; [box((.34, .36, .09), (2.1 - .9 * i, -3.1, .01), mat('#b9b4a6', .9), bev=.02) for i in range(6)]
world('#4a9fe0', '#dff1ff', .55); sun((.75, .15, .55), 2.6, '#fff0d8', .05); area((-2, -5, 3), (0, -1, 1.2), 160, 2.5, '#ffe9cf'); area((2.5, -4, 2), (0, -1.5, 1.3), 60, 1.5, '#cfe4ff')
look(cam, (.12, -6.3, 2.75), (-.1, -.6, 1.2), 36, .0, 1., .0, (.02, -2, 1.4)); cam.data.dof.aperture_fstop = 9; s.view_settings.exposure = .55; s.render.filepath = OUT; bpy.ops.render.render(write_still=True)
