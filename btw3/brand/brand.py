"""The Hidden Track: profile picture and banner. usage: brand.py pic|banner out.png [scale] [samples]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit import *
from parts import *
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'title.ttf')
which, out = sys.argv[1:3]; W, H = (800, 800) if which == 'pic' else (2560, 1440)
s, cam = reset(int(sys.argv[4]) if len(sys.argv) > 4 else 48, W, H); s.render.resolution_percentage = int(sys.argv[3]) if len(sys.argv) > 3 else 100; s.view_settings.exposure = 1.0; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = -.35
use('A'); BG = '#ff8a1f'
box((60, .1, 40), (0, 2.6, 0), mat(BG, 1), bev=0); world('#ffc27a', '#ff9a3c', .75)
area((-3, -5, 4), (0, 0, .3), 420, 2.2, '#fff2dc'); area((4, -3, 1), (0, 0, 0), 130, 2, '#ffd0f0')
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
if which == 'pic': mascot((0, 0, -.1), .98, -.07); look(cam, (0, -7.2, .25), (0, 0, -.02), 62, hand=0)
else:
    mascot((-2.75, 0, -.12), .62, -.08)
    text('THE HIDDEN TRACK', (.72, -.2, .25), '#ffffff', .72, font=FONT, ext=.07); text('The true stories behind the songs', (.72, -.2, -.42), '#3a1470', .345, font=FONT, ext=.03)
    R = random.Random(2); PT = []
    for i in range(120):
        x, z = R.uniform(-7, 7), R.uniform(-3.6, 3.6)
        if (abs(x) < 4.4 and abs(z) < 1.5) or any((x - a) ** 2 + (z - b) ** 2 < 1.5 for a, b in PT): continue
        PT.append((x, z))
        c = R.choice(['#6a3df0', '#ffd92e', '#ff5a7a', '#ffffff', '#17151c'])
        if i % 3: k = R.uniform(.5, .9); q = empty((x, .8, z)); q.scale = (k, k, k); q.rotation_euler = (0, R.uniform(-.4, .4), 0); ball((.2, .1, .15), (0, 0, 0), mat(c, .5), q, (0, -.4, 0)); cyl(.035, .75, (.17, 0, .38), mat(c, .5), q, bev=0); tube([(.17, 0, .75), (.36, 0, .6), (.4, 0, .4)], .045, mat(c, .5), q)
        else: q = empty((x, 1, z)); cyl(.45, .06, (0, 0, 0), mat('#17151c', .3), q, (pi / 2, 0, 0)); cyl(.16, .08, (0, 0, 0), mat(c, .5), q, (pi / 2, 0, 0))
    look(cam, (0, -10, .1), (0, 0, 0), 41, hand=0)
cam.data.dof.use_dof = False; s.render.filepath = out; bpy.ops.render.render(write_still=True)
