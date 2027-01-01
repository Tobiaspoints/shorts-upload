"""usage: finish.py <slug dir> <clean.mp4> <mix.wav> <out.mp4>   burns word captions and the date stamp, adds sound"""
import sys, json, os, subprocess, re, math
from PIL import Image, ImageDraw, ImageFont
d, clean, mix, out = sys.argv[1:5]; W, H, FPS = 1080, 1920, 24
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'title.ttf'); TL = json.load(open(f'{d}/tl.json'))['lines']
META = json.load(open(f'{d}/caps.json')); HOT = set(META['hot']); CY = META.get('y', 1330); SZ = META.get('size', 124); MW, MC = META.get('group', [3, 13]); SW = max(6, round(SZ * .13))
UP = [(TL[int(k)]['at'], TL[int(k)]['at'] + TL[int(k)]['d'], v) for k, v in META.get('up', {}).items()]  # other caption heights for some lines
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
        while i < len(ws) and len(g) < MW and not re.search(r'[.?!,]$', g[-1][0]) and sum(len(x[0]) + 1 for x in g) + len(ws[i][0]) <= MC: g.append(ws[i]); i += 1
        chunks.append([L['at'] + g[0][1], None, [x[0] for x in g], [L['at'] + x[1] for x in g], L['who']])
    chunks[-1][1] = min(L['at'] + L['d'], L['at'] + L['words'][-1][2] + META.get('hold', 99))
for a, b in zip(chunks, chunks[1:]):
    if a[1] is None: a[1] = b[0]
ft = {}
def font(s): return ft.setdefault(s, ImageFont.truetype(F, s))
def word(c, t):
    im = Image.new('RGBA', (W, 300), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); ws = [w.upper().rstrip(',.') for w in c[2]]; s = SZ
    while font(s).getlength(' '.join(ws)) > 920: s -= 4
    if any(a <= t < b for a, b in META.get('pill', [])): tw = font(s).getlength(' '.join(ws)); dr.rounded_rectangle([(W - tw) / 2 - 44, 150 - s * .72, (W + tw) / 2 + 44, 150 + s * .72], 34, fill=(12, 14, 26, 225))  # dark plate where the picture behind has writing on it
    x = (W - font(s).getlength(' '.join(ws))) / 2; act = max([k for k, q in enumerate(c[3]) if q <= t + .02] or [0]); base = META.get('base', {}).get(c[4], '#ffffff' if c[4] == 'G' else '#ffb066')
    for k, w in enumerate(ws):
        hot = re.sub(r'[^a-z0-9]', '', w.lower()) in HOT; col = '#ff5a4a' if hot and k <= act else '#ffd92e' if k == act else base
        dr.text((x, 150), w, font=font(s), fill='black', stroke_width=SW, stroke_fill='black', anchor='lm'); x0 = x; x += font(s).getlength(w + ' ')
    x = (W - font(s).getlength(' '.join(ws))) / 2
    for k, w in enumerate(ws):
        hot = re.sub(r'[^a-z0-9]', '', w.lower()) in HOT; col = '#ff5a4a' if hot and k <= act else '#ffd92e' if k == act else base
        dr.text((x, 150), w, font=font(s), fill=col, anchor='lm'); x += font(s).getlength(w + ' ')
    k = min(1, (t - c[0]) / .1); z = 1 + .16 * (1 - k)
    return im if z < 1.01 else im.resize((int(W * z), int(300 * z)), Image.BILINEAR)
def playbar(im, t):
    """Music-player bar across the top; its middle is marked, so viewers wait for half way. caps.json: "bar": {"flip": s, "end": s, "y": px}"""
    b = META['bar']; fl, en, y = b['flip'], b['end'], b['y']; k = .5 * t / fl if t < fl else .5 + .5 * (t - fl) / (en - fl); x0, x1 = 130, 950; S = 2; h = 130; q = Image.new('RGBA', (W * S, h * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(q); c = h // 2
    R = lambda a, z, r, col: dr.rounded_rectangle([a * S, (c - r) * S, z * S, (c + r) * S], r * S, fill=col); X = x0 + (x1 - x0) * min(1, k); m = (x0 + x1) / 2; night = t >= fl
    R(x0 - 8, x1 + 8, 17, '#17151c'); R(x0, x1, 9, '#6d6a80'); R(x0, max(X, x0 + 18), 9, '#ffd92e'); 
    if night: R(m, max(X, m + 18), 9, '#8fa4ff')
    u = t - fl; z = 1 + (.8 * math.exp(-u * 4) if night else .08 * math.sin(t * 5)); r = 33 * z; dr.ellipse([(m - r) * S, (c - r) * S, (m + r) * S, (c + r) * S], fill='#2f3a9a' if night else '#ff5a4a', outline='#17151c', width=7 * S)
    if night: a = 19 * z; dr.ellipse([(m - a) * S, (c - a) * S, (m + a) * S, (c + a) * S], fill='#fff3c8'); dr.ellipse([(m - a * .35) * S, (c - a * 1.15) * S, (m + a * 1.45) * S, (c + a * .65) * S], fill='#2f3a9a')
    else: dr.text((m * S, c * S), '?', font=font(int(48 * z) * S), fill='#ffffff', anchor='mm')
    dr.ellipse([(X - 17) * S, (c - 17) * S, (X + 17) * S, (c + 17) * S], fill='#ffffff', outline='#17151c', width=6 * S); q = q.resize((W, h), Image.LANCZOS); im.paste(q, (0, y - c), q)
r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clean, '-vf', f'scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', mix, '-af', 'loudnorm=I=-14:TP=-1.2', '-ar', '48000', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
f = 0
while True:
    b = r.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    t = f / FPS; im = Image.frombytes('RGB', (W, H), b)
    for c in chunks:
        if c[0] <= t + .02 < c[1]: q = word(c, t); im.paste(q, ((W - q.width) // 2, next((v for a, b, v in UP if a <= t < b), CY) - q.height // 2), q); break
    for st in META.get('stamps', []):
        if st.get('bubble') and st['t'] <= t < st['t'] + st['d']:  # speech bubble: x,y = middle, tail = where it points
            u = t - st['t']; z = min(1, u / .12); z = 1 + 1.9 * (z - 1) ** 3 + .9 * (z - 1) ** 2; S = 2; fz = font(st.get('size', 62) * S); ls = st['s'].split('\n'); bw = max(fz.getlength(q) for q in ls) / S + 70; bh = len(ls) * st.get('size', 62) * 1.12 + 46; q = Image.new('RGBA', (W * S, 700 * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(q); cx, cy = W / 2, 350; tx, ty = st.get('tail', [0, 120])
            for o, col in ((9, '#15100d'), (0, '#ffffff')): dr.polygon([((cx - 30 - o) * S, cy * S), ((cx + 30 + o) * S, cy * S), ((cx + tx) * S, (cy + ty + o * 1.6 * (1 if ty > 0 else -1)) * S)], fill=col); dr.rounded_rectangle([(cx - bw / 2 - o) * S, (cy - bh / 2 - o) * S, (cx + bw / 2 + o) * S, (cy + bh / 2 + o) * S], 44 * S, fill=col)
            dr.polygon([((cx - 30) * S, cy * S), ((cx + 30) * S, cy * S), ((cx + tx) * S, (cy + ty) * S)], fill='#ffffff'); dr.multiline_text((cx * S, (cy - 4) * S), st['s'], font=fz, fill='#15100d', anchor='mm', align='center', spacing=8 * S); q = q.resize((max(2, int(W * z)), max(2, int(700 * z))), Image.LANCZOS).rotate(st.get('rot', -2), Image.BICUBIC); im.paste(q, (int(st['x'] - q.width / 2), int(st['y'] - q.height / 2)), q); continue
        if st['t'] <= t < st['t'] + st['d']:
            u = t - st['t']; z = 1 + 1.4 * max(0, 1 - u / .14) ** 2; a = min(1, (st['d'] - u) / .15); q = Image.new('RGBA', (W, 460), (0, 0, 0, 0)); dr = ImageDraw.Draw(q)
            dr.text((W / 2, 230), st['s'], font=font(st.get('size', 330)), fill=st.get('col', '#ffd92e'), stroke_width=26, stroke_fill='#1a0f0a', anchor='mm', align='center', spacing=2); q = q.resize((int(W * z), int(460 * z))).rotate(-4 * 1, Image.BICUBIC)
            if a < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v * a)))
            im.paste(q, ((W - q.width) // 2, st.get('y', 330) - q.height // 2), q)
    if 'bar' in META: playbar(im, t)
    w.stdin.write(im.tobytes()); f += 1
w.stdin.close(); w.wait(); print('frames', f)
