"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voice + original music + synthesised effects"""
import sys, json, re, difflib, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly, lfilter, butter, sosfilt
from math import gcd
vd, lt, tj, out = sys.argv[1:5]; SR = 48000; FPS = 24; TEMPO = 1.13; rg = np.random.default_rng(3)
lines = [l.strip().split('|', 1) for l in open(lt) if l.strip()]
gap = {0: .2, 1: .4, 2: .1, 3: .25, 4: .85, 5: .45, 6: .5, 7: .2, 8: .45, 9: .5, 10: .15, 11: 1.0, 12: .5, 13: .6, 14: .35, 15: .3, 16: 1.1}
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def align(script, heard, dur):
    a = script.split(); A = [norm(x) for x in a]; H = [norm(h[0]) for h in heard]; res = [None] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, A, H, autojunk=False).get_matching_blocks():
        for k in range(n): res[i + k] = (heard[j + k][1], heard[j + k][2])
    known = [(-1, (0, .03))] + [(i, r) for i, r in enumerate(res) if r] + [(len(a), (dur, dur))]
    for (i0, r0), (i1, r1) in zip(known, known[1:]):
        for i in range(i0 + 1, i1): f = (i - i0 - 1) / max(1, i1 - i0 - 1 + (i1 < len(a)) * 0); t = r0[1] + (r1[0] - r0[1]) * min(.95, f); res[i] = (t, t + .2)
    return [[w, round(r[0], 3), round(r[1], 3)] for w, r in zip(a, res)]
TL = []; V = []; at = 0
for i, (who, l) in enumerate(lines):
    x, sr = sf.read(f'{vd}/l{i:03d}.wav'); x = x if x.ndim == 1 else x[:, 0]; J = json.load(open(f'{vd}/l{i:03d}.json'))
    th = .02 * np.abs(x).max(); nz = np.where(np.abs(x) > th)[0]; s0 = max(0, nz[0] - int(.03 * sr)); s1 = min(len(x), nz[-1] + int(.1 * sr)); x = x[s0:s1]
    if who == 'D': x = resample_poly(x, 100, 95); J['words'] = [[w, a / .95, b / .95] for w, a, b in J['words']]; s0 /= .95  # Dave a touch deeper
    sf.write('/tmp/a.wav', x, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/a.wav', '-af', f'atempo={TEMPO}', '-ar', str(SR), '/tmp/b.wav'], check=True)
    x, _ = sf.read('/tmp/b.wav'); x = x / np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2)) * .12
    f = int(.008 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); D = len(x) / SR
    w = align(l, [[h[0], max(0, h[1] - s0 / sr) / TEMPO, max(0, h[2] - s0 / sr) / TEMPO] for h in J['words']], D)
    TL.append(dict(who=who, at=round(at, 4), d=round(D + gap[i], 4), words=w)); V.append((at, x)); at += D + gap[i]
N = int(at * SR) + SR; voice, bed, fx = np.zeros(N), np.zeros(N), np.zeros(N)
for t, x in V: a = int(t * SR); voice[a:a + len(x)] += x
def add(buf, t, x, g=1.):
    a = int(max(0, t) * SR); x = x[:max(0, N - a)]; buf[a:a + len(x)] += x * g
def W(i, s, k=0):
    m = [w[1] for w in TL[i]['words'] if norm(w[0]).startswith(norm(s))]; return TL[i]['at'] + m[min(k, len(m) - 1)]
A = lambda i: TL[i]['at']
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def noise(d, lo, hi, a, dc): n = int(d * SR); return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rg.normal(size=n)) * env(n, a, dc)
def tone(f, d, a, dc, h=(1,)): n = int(d * SR); t = np.arange(n) / SR; return sum(g * np.sin(2 * np.pi * f * (k + 1) * t) for k, g in enumerate(h)) * env(n, a, dc)
def pop(p=1): n = int(.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (420 * p * t + 1700 * p * t * t)) * env(n, .003, .03)
def thud(): n = int(.4 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (90 * t - 60 * t * t)) * env(n, .002, .09) + noise(.4, 100, 900, .002, .04) * .6
def slide(f0, f1, d): n = int(d * SR); f = np.geomspace(f0, f1, n); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, n)) ** .4
def ding(f=1320): return sum(g * tone(f * r, 1.6, .001, dc) for r, g, dc in ((1, .6, .5), (2.76, .25, .25), (5.4, .12, .1)))
def shing(): return noise(.9, 5000, 14000, .004, .16) * .8 + tone(3150, .9, .004, .3, (.3, .2)) + tone(4710, .9, .004, .25, (.2,))
def whoosh(): n = int(.4 * SR); return sosfilt(butter(2, [300, 3500], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.hanning(n)
def cluck(): return np.concatenate([tone(f, .09, .01, .05, (1, .6, .4)) for f in (620, 700, 980)])
PC = {}
def pluck(f, dur=1.4):
    k = round(f, 1)
    if k not in PC:
        n = int(SR / f); b = np.convolve(rg.uniform(-1, 1, n), np.ones(5) / 5, 'same'); a = np.zeros(n + 2); a[0] = 1; a[n] = a[n + 1] = -.4975
        x = lfilter([1], a, np.r_[b, np.zeros(int(dur * SR) - n)]) * np.exp(-np.arange(int(dur * SR)) / SR * 1.9); PC[k] = x / np.abs(x).max()
    return PC[k]
ST = [0, 2, 4, 5, 7, 9, 11]; DO = [0, 2, 3, 5, 7, 9, 10]; nt = lambda s, sc, r: r * 2 ** ((sc[s % 7] + 12 * (s // 7)) / 12)

def fit(b, a, x, g): add(b, a, x, g)
def m2f(m): return 440 * 2 ** ((m - 69) / 12)
def rhodes(m, d, g=1.):
    n = int(d * SR); t = np.arange(n) / SR; f = m2f(m); return g * (np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 3) * np.sin(2 * np.pi * f * t * 2)) * np.exp(-t * .9)) * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .12) * (1 + .12 * np.sin(2 * np.pi * 4.6 * t))
def kick(): n = int(.32 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 32)))) * np.exp(-t * 9) + noise(.32, 800, 4000, .001, .004) * .25
def snare(): n = int(.26 * SR); t = np.arange(n) / SR; return noise(.26, 900, 7500, .001, .055) * .75 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 24) * .5
def hat(o=0): return noise(.2 if o else .06, 6500, 14000, .001, .06 if o else .014) * .5
K_, S_, H_ = kick(), snare(), hat(); H2 = hat(1)
CH = [(45, 60, 64, 67, 71), (41, 57, 60, 64, 67), (38, 57, 60, 65, 69), (40, 56, 59, 62, 67)]; BAR = 60 / 92 * 4
def beat(a, b, drums=True, keys=1., bass=True, lead=False):
    """Dusty sampled-sounding loop, written here from scratch (Am9 Fmaj9 Dm9 E7#9)."""
    t = a; j = 0; q = BAR / 16; sw = .16 * q * 2
    while t < b - .02:
        c = CH[(j // 16) % 4]; st = j % 16; u = t + (sw if st % 2 else 0)
        if st in (0, 7): [add(bed, u + rg.uniform(0, .012), rhodes(m, BAR * (.42 if st else .44)), .16 * keys) for m in c[1:]]
        if bass and st in (0, 3, 10): add(bed, u, rhodes(c[0] - 12 + (7 if st == 10 else 0), .42), .75)
        if drums:
            if st in (0, 7, 10): add(bed, u, K_, .95)
            if st in (4, 12): add(bed, u, S_, .55)
            if st % 2 == 0: add(bed, u, H2 if st == 14 else H_, .3)
        if lead and st in (2, 5, 8, 11): add(bed, u, rhodes(c[1 + (st // 3) % 4] + 12, .5), .13)
        t += q; j += 1
def pad(a, b, ms, g=.1):
    n = int((b - a) * SR); t = np.arange(n) / SR; e = np.minimum(1, t / .8) * np.minimum(1, (b - a - t) / .8); add(bed, a, sum(np.sin(2 * np.pi * m2f(m) * t + .3 * np.sin(2 * np.pi * .3 * t + m)) + .4 * np.sin(2 * np.pi * m2f(m) * 1.003 * t) for m in ms) * e, g)
def crowd(d, lo, hi, g, wob=5):
    """Murmur or boo: many slightly detuned voices."""
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for k in range(26):
        f = rg.uniform(lo, hi) * (1 - .12 * t / d); ph = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * rg.uniform(3, wob) * t + k))) / SR; e = np.clip(np.minimum((t - rg.uniform(0, .25)) / .2, (d - rg.uniform(0, .4) - t) / .3), 0, 1)
        x += sum(np.sin(ph * h) * a for h, a in ((1, 1), (2, .8), (3, .35), (4, .12))) * e
    x = sosfilt(butter(2, [180, 1100], 'band', fs=SR, output='sos'), x) + rg.normal(size=n) * .5 * np.minimum(1, np.minimum(t / .2, (d - t) / .4)); return x / np.abs(x).max() * g
def cheer(d, g): n = int(d * SR); t = np.arange(n) / SR; return sosfilt(butter(2, [500, 4500], 'band', fs=SR, output='sos'), rg.normal(size=n)) * np.minimum(1, np.minimum(t / .25, (d - t) / .6)) * (1 + .3 * np.sin(2 * np.pi * 7 * t)) * g
ex = W(0, 'Except') - .06; hit = W(4, 'hit') - .1; sad = A(5); clang = W(9, 'metal') + .55; died = W(13, 'Doom') - .15; hw = W(14, 'The', 1) - .3; bu = W(16, 'But') - .1
add(fx, 0, crowd(ex + .15, 150, 260, .4)); [add(fx, k, noise(.12, 300, 2600, .001, .03), .4) for k in np.arange(.35, ex - .1, .47)]
beat(ex, hit - .02); 
add(fx, W(2, 'back') - .15, noise(.5, 600, 6000, .3, .3), .22)
sk = int(1.0 * SR); f = np.concatenate([np.geomspace(500, 230, sk // 2), np.geomspace(230, 190, sk // 2)]); add(fx, hit - .05, sosfilt(butter(2, [700, 5000], 'band', fs=SR, output='sos'), np.sign(np.sin(2 * np.pi * np.cumsum(f * 2.6) / SR)) + rg.normal(size=len(f))) * np.hanning(len(f)), .1)
add(fx, hit + .5, kick(), .8); pad(hit + .5, W(5, 'And'), (45, 57, 60, 64), .05)
for k, m in enumerate((76, 72, 71, 69)): add(bed, hit + 1.3 + k * .85, rhodes(m, 1.6), .3)
rf = W(5, 'refuses') + .24; pad(W(5, 'And'), A(7), (41, 53, 57, 60), .05); add(fx, rf, thud(), 1.1); add(fx, rf, kick(), .8)
for k, m in enumerate((69, 72, 76, 74, 72, 71, 67, 64)): add(bed, A(6) + .2 + k * .72, rhodes(m, 1.5), .26)
w = noise(E6 - A(6), 200, 900, 1.0, 9) if (E6 := A(6) + TL[6]['d']) else 0; add(fx, A(6), w, .05)
st = W(7, 'stranger') - .15; add(fx, st, pop(.5), .4); add(fx, st, thud(), .3); beat(st, W(8, 'Nobody') - .05, drums=False, keys=.8); beat(W(8, 'Nobody'), W(9, 'And') - .4, lead=False)
add(fx, W(7, 'tights') - .2, slide(300, 900, .18), .12)
add(fx, clang, sum(tone(f0, 1.8, .001, dc, (1, .3)) * g for f0, dc, g in ((420, .5, .5), (1130, .4, .3), (1870, .3, .25), (2940, .2, .2))), .28); add(fx, clang - .5, whoosh(), .25)
vl = W(9, 'And') - .05; beat(vl, W(11, 'does') - .12, lead=True); add(fx, W(9, 'M') - .05, kick(), 1.0); add(fx, A(10), cheer(TL[10]['d'], .09))
g0 = W(11, 'does') - .1; n = 5; per = max(.3, (A(12) - g0) / n); [(add(fx, g0 + k * per, pop(.9 + .12 * k), .4), add(fx, g0 + k * per, shing(), .05)) for k in range(n)]
beat(A(12), W(13, 'family') - .5, lead=True); a = W(12, 'The') - .1; add(fx, a, crowd(W(12, 'He', 1) - a, 160, 280, .32)); [add(fx, A(12) + k * .13, thud(), .3) for k in range(5)]
for k in (0, .5, .95): add(fx, A(13) + .15 + k, kick(), .35); add(fx, A(13) + .3 + k, noise(.7, 2000, 9000, .01, .22), .1)
pad(W(13, 'family') - .5, A(15), (45, 57, 60, 64), .045)
for k, m in enumerate((76, 72, 71, 69)): add(bed, died + .1 + k * .7, rhodes(m, 1.8), .28)
fl = W(14, 'He') - .3; [add(fx, fl + k * .17, noise(.13, 900, 7000, .03, .04), .3) for k in range(4)]; add(fx, hw, thud(), .5)
for k, m in enumerate((69, 75, 68, 74)): add(bed, hw + .15 + k * .42, rhodes(m, 1.2), .3)
pad(A(15), bu, (41, 53, 57, 60), .05); [add(bed, A(15) + .2 + k * .8, rhodes(m, 1.8), .26) for k, m in enumerate((72, 76, 69, 71))]
beat(bu, at + .1, lead=True); add(fx, bu, cheer(at - bu, .12))
cr = rg.normal(size=N) * .012; p = rg.integers(0, N, int(at * 9)); cr[p] += rg.uniform(-.5, .5, len(p)); bed += sosfilt(butter(2, [900, 7000], 'band', fs=SR, output='sos'), cr) * .55
bed = sosfilt(butter(2, 6500, 'low', fs=SR, output='sos'), bed)
e = np.sqrt(np.convolve(voice[::480] ** 2, np.ones(24) / 24, 'same')); duck = np.interp(np.arange(N) / 480, np.arange(len(e)), 1 - .5 * np.clip(e / .05, 0, 1))
mix = sosfilt(butter(2, 70, 'high', fs=SR, output='sos'), voice) * 1.15 + bed * .13 * duck + fx * .8; mix = np.tanh(mix[:int(at * SR)] * 1.15); mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))
sf.write(out, mix, SR)
H = SR // FPS; ev = [float(np.sqrt(np.mean(voice[i * H:(i + 1) * H] ** 2))) for i in range(int(at * FPS) + 2)]; m = max(ev)
ev = [min(1, (x / m) ** .8 * 1.5) for x in ev]; ev = [round(.65 * ev[i] + .35 * ev[max(0, i - 1)], 3) if ev[i] > .05 else 0 for i in range(len(ev))]
json.dump({'lines': TL, 'env': ev}, open(tj, 'w')); print('length', round(at, 2))
