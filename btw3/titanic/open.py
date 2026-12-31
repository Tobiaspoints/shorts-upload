"""usage: open.py <clean.mp4> <mix.wav> <work dir>   puts a 2 s flash-forward (the ice hitting) in front; work dir then goes to finish.py"""
import sys, os, json, subprocess, numpy as np, soundfile as sf
c, m, w = sys.argv[1:4]; D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(w, exist_ok=True); F = 24
T = json.load(open(f'{D}/tl.json')); L = T['lines']; e = lambda i: L[i]['at'] + max(x[2] for x in L[i]['words'])
a = round((e(14) + .6) * F); n = 44; O = n / F
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c, '-filter_complex', f'[0]split[p][q];[p]trim=start_frame={a}:end_frame={a + n},setpts=PTS-STARTPTS[x];[q]setpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=1[o]', '-map', '[o]', '-r', str(F), '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', f'{w}/clean.mp4'], check=True)
x, sr = sf.read(m); k = int(O * sr); s = lambda t: int(t * sr); y = x[s(a / F):s(a / F) + k].copy() * .75
v = x[s(L[11]['at'] - .02):s(e(11) + .15)].copy(); r = int(.03 * sr); v[-r:] *= np.linspace(1, 0, r).reshape(-1, *([1] * (v.ndim - 1))); o = s(.12); y[o:o + len(v)] += v[:len(y) - o] * 1.1
y[:240] *= np.linspace(0, 1, 240).reshape(-1, *([1] * (y.ndim - 1))); y[-960:] *= np.linspace(1, 0, 960).reshape(-1, *([1] * (y.ndim - 1))); z = np.concatenate([y, x]); sf.write(f'{w}/mix.wav', z / max(1, np.abs(z).max() / .97), sr)
new = [dict(L[11], at=.14, d=O - .14)] + [dict(q, at=q['at'] + O) for q in L]; json.dump(dict(T, lines=new), open(f'{w}/tl.json', 'w'))
C = json.load(open(f'{D}/caps.json')); C['stamps'] = [dict(q, t=q['t'] + O) for q in C['stamps']]; C['stamps'][0].update(s='10 PM\n14 APRIL 1912', y=300, d=2.2); json.dump(C, open(f'{w}/caps.json', 'w'))
