"""usage: finish.py <slug dir> <clean.mp4> <mix.wav> <out.mp4>   burns word captions and the date stamp, adds sound"""
import sys, json, os, subprocess, re, math
from PIL import Image, ImageDraw, ImageFont
d, clean, mix, out = sys.argv[1:5]; W, H, FPS = 1080, 1920, 24
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'title.ttf'); TL = json.load(open(f'{d}/tl.json'))['lines']
META = json.load(open(f'{d}/caps.json')); HOT = set(META['hot']); CY = META.get('y', 1330)
chunks = []
for L in TL:
    q = []
    for x in L['words']:  # 'U K' -> 'UK'
        if q and re.fullmatch(r'[A-Z]+', q[-1][0]) and q[-1][3:] == [1] and re.fullmatch(r'[A-Z][.,]?', x[0]): q[-1][0] += x[0]; q[-1][2] = x[2]
        else: q.append(list(x) + ([1] if re.fullmatch(r'[A-Z]', x[0]) and x[0] not in 'AI' or x[0] == 'L' else []))
    L['words'] = [x[:3] for x in q]
    ws = [[{'A.M.': 'AM', 'G.P.': 'GP', 'forty-seven': '47'}.get(x[0], x[0])] + x[1:] for x in L['words']]; i = 0
    while i < len(ws):
        g = [ws[i]]; i += 1
        while i < len(ws) and len(g) < 3 and not re.search(r'[.?!,]$', g[-1][0]) and sum(len(x[0]) + 1 for x in g) + len(ws[i][0]) <= 13: g.append(ws[i]); i += 1
        chunks.append([L['at'] + g[0][1], None, [x[0] for x in g], [L['at'] + x[1] for x in g], L['who']])
    chunks[-1][1] = L['at'] + L['d']
for a, b in zip(chunks, chunks[1:]):
    if a[1] is None: a[1] = b[0]
for k, e in META.get('capend', {}).items():  # clear the caption early, for a silent countdown
    for c in chunks:
        if c[1] == TL[int(k)]['at'] + TL[int(k)]['d']: c[1] = e
ft = {}
def font(s): return ft.setdefault(s, ImageFont.truetype(F, s))
def word(c, t):
    im = Image.new('RGBA', (W, 300), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); ws = [w.upper().rstrip(',.') for w in c[2]]; s = 124
    while font(s).getlength(' '.join(ws)) > 920: s -= 4
    x = (W - font(s).getlength(' '.join(ws))) / 2; act = max([k for k, q in enumerate(c[3]) if q <= t + .02] or [0]); base = '#ffffff' if c[4] == 'G' else '#ffb066'
    for k, w in enumerate(ws):
        hot = re.sub(r'[^a-z0-9]', '', w.lower()) in HOT; col = '#ff5a4a' if hot and k <= act else '#ffd92e' if k == act else base
        dr.text((x, 150), w, font=font(s), fill='black', stroke_width=16, stroke_fill='black', anchor='lm'); x0 = x; x += font(s).getlength(w + ' ')
    x = (W - font(s).getlength(' '.join(ws))) / 2
    for k, w in enumerate(ws):
        hot = re.sub(r'[^a-z0-9]', '', w.lower()) in HOT; col = '#ff5a4a' if hot and k <= act else '#ffd92e' if k == act else base
        dr.text((x, 150), w, font=font(s), fill=col, anchor='lm'); x += font(s).getlength(w + ' ')
    k = min(1, (t - c[0]) / .1); z = 1 + .16 * (1 - k)
    return im if z < 1.01 else im.resize((int(W * z), int(300 * z)), Image.BILINEAR)
r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clean, '-vf', f'scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', mix, '-af', 'loudnorm=I=-14:TP=-1.2', '-ar', '48000', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
f = 0
while True:
    b = r.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    t = f / FPS; im = Image.frombytes('RGB', (W, H), b)
    for c in chunks:
        if c[0] <= t + .02 < c[1]: q = word(c, t); im.paste(q, ((W - q.width) // 2, CY - q.height // 2), q); break
    for st in META.get('stamps', []):
        if st['t'] <= t < st['t'] + st['d']:
            u = t - st['t']; z = 1 + 1.4 * max(0, 1 - u / .14) ** 2; a = min(1, (st['d'] - u) / .15); q = Image.new('RGBA', (W, 460), (0, 0, 0, 0)); dr = ImageDraw.Draw(q)
            dr.text((W / 2, 230), st['s'], font=font(st.get('size', 330)), fill='#ffd92e', stroke_width=26, stroke_fill='#1a0f0a', anchor='mm', align='center', spacing=2); q = q.resize((int(W * z), int(460 * z))).rotate(-4 * 1, Image.BICUBIC)
            if a < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v * a)))
            im.paste(q, ((W - q.width) // 2, st.get('y', 330) - q.height // 2), q)
    w.stdin.write(im.tobytes()); f += 1
w.stdin.close(); w.wait(); print('frames', f)
