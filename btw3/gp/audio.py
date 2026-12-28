"""usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voice + original music + synthesised effects"""
import sys, json, re, difflib, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly, lfilter, butter, sosfilt
from math import gcd
vd, lt, tj, out = sys.argv[1:5]; SR = 48000; FPS = 24; TEMPO = 1.07; rg = np.random.default_rng(3)
lines = [l.strip().split('|', 1) for l in open(lt) if l.strip()]
gap = {0: .22, 1: .55, 2: .12, 3: .5, 4: .28, 5: .3, 6: .15, 7: .45, 8: .1, 9: .4, 10: .2, 11: .45, 12: .4, 13: .55, 14: .4, 15: .75}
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
    if i == 9: w[0][1] = 0.0; w[1][1] = 1.0  # Whisper merged these two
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
HOLD = [4, -9, 2, 4, 5, -9, 4, -9, 3, -9, 1, 3, 4, -9, 3, -9, 2, -9, 0, 2, 3, -9, 2, -9, 1, 2, 1, 0, -1, -9, 0, -9]
TUNE = [7, 9, 11, 9, 10, 9, 8, 7, 6, 8, 10, 8, 9, 8, 7, 4, 7, 9, 11, 13, 12, 11, 10, 9, 8, 10, 9, 8, 7, 4, 7, -9]
def hold(a, b):  # cheesy telephone hold music
    x = np.zeros(int((b - a) * SR) + SR * 2); q = .17
    for j in range(int((b - a) / q)):
        t = int(j * q * SR); s = HOLD[j % 32]
        def p(y, g): x[t:t + len(y)] += y[:len(x) - t] * g
        if s > -9: p(tone(nt(s + 7, ST, 261.6), .3, .006, .12, (1, .3, .15)), .5)
        if j % 4 == 0: p(tone(nt([0, 3, 4, 0][(j // 8) % 4], ST, 130.8), .4, .005, .16, (1, .4)), .6)
        if j % 4 == 2: [p(tone(nt([0, 3, 4, 0][(j // 8) % 4] + c, ST, 261.6), .2, .005, .06, (1, .2)), .25) for c in (2, 4)]
        p(noise(.05, 6000, 12000, .001, .012), .12)
    x = x[:int((b - a) * SR)]; f = int(.02 * SR); x[-f:] *= np.linspace(1, 0, f); add(bed, a, np.tanh(sosfilt(butter(2, [350, 3400], 'band', fs=SR, output='sos'), x) * 1.3), .55)
def lute(a, b, tune, sc=DO, root=146.83, q=.185, drum=True, g=.5):
    t = a; j = 0
    while t < b - .05:
        s = tune[j % len(tune)]; r = [0, -3, -1, -4][(j // 8) % 4]
        if s > -9: add(bed, t + rg.uniform(0, .008), pluck(nt(s, sc, root)), g)
        if j % 4 == 0: add(bed, t, pluck(nt(r, sc, root) / 2), .6); drum and add(bed, t, tone(82, .2, .002, .06), .7)
        if j % 4 == 2: add(bed, t, pluck(nt(r + 4, sc, root) / 2), .35); drum and add(bed, t, noise(.08, 1500, 6000, .001, .02), .25)
        t += q; j += 1
fall = W(1, 'bad') + .22; land = W(1, 'Try') - .08 + .34; n47 = W(15, 'Number') - .08; f1 = W(15, 'first') - .12
hold(0, fall); lute(land + .15, W(3, 'oh') - .1, TUNE); lute(A(4) + 1.0, A(7), TUNE, g=.55); lute(A(7) + .8, W(9, 'get') - .1, TUNE[8:]); lute(A(10), A(12) - .1, [0, 4, 7, 4, 3, 6, 8, 6], drum=False, q=.23)
lute(A(12), A(13) - .1, [s + 7 if s > -9 else s for s in HOLD], sc=ST, root=130.8, q=.17); lute(A(13), W(13, 'faint'), TUNE); lute(A(15), n47, TUNE); hold(n47, f1); lute(f1, at, TUNE)
bed = sosfilt(butter(2, 7000, 'low', fs=SR, output='sos'), bed)
add(fx, 0, tone(440, .35, .01, .5) + tone(480, .35, .01, .5), .05); add(fx, W(0, 'forty') - .05, ding(), .16); add(fx, W(0, 'number') - .2, whoosh(), .12)
add(fx, fall, slide(1500, 260, land - fall), .11); add(fx, fall - .1, pop(.6), .3); add(fx, land, thud(), .85); add(fx, land, noise(.5, 200, 2200, .004, .1), .6); [add(fx, land + .1 + k * .32, cluck(), .09) for k in range(3)]
add(fx, W(2, 'wee') - .1, pop(1.2), .22); add(fx, W(2, 'He', 1), tone(900, .6, .002, .2, (.5, .2)), .06)
for k in (0, .22): add(fx, W(3, 'sniffs') + k, noise(.16, 900, 4500, .05, .06), .16)
g = W(3, 'then') + .35; [add(fx, g + k * .17, slide(260, 420, .09), .14) for k in range(3)]; add(fx, W(3, 'oh') - .08, slide(700, 300, .3), .06)
add(fx, W(4, 'So') - .05, whoosh(), .2); add(fx, W(4, 'So') + .12, shing(), .13)
for k in np.arange(A(5), W(5, 'teeth') - .1, .14): add(fx, k, noise(.05, 4000, 12000, .001, .012), .3)
add(fx, W(5, 'teeth') - .02, pop(.5), .5); [add(fx, W(5, 'surgery') + k * .2, noise(.17, 700, 3500, .06, .07), .22) for k in range(4)]; add(fx, W(5, 'Same'), thud(), .4); add(fx, W(5, 'Same', 1), shing(), .12)
b = noise(1.9, 100, 400, .4, 5) * 0; n = int(1.9 * SR); t = np.arange(n) / SR; add(fx, W(6, 'bowl') - .5, np.sign(np.sin(2 * np.pi * (190 * t + 3 * np.sin(2 * np.pi * 2.3 * t)))) * np.hanning(n), .014)
add(fx, A(7), thud(), .6); add(fx, A(7) + .12, thud(), .35); add(fx, W(7, 'ban') + .1, noise(.6, 300, 1500, .1, .25), .16)
add(fx, W(9, 'get') - .05, shing(), .22); add(fx, W(11, 'Moon') - .1, ding(660), .12); add(fx, W(11, "Can't") - .05, pop(.5), .2); add(fx, A(12), cluck(), .06)
for k in np.arange(W(13, 'drains'), W(13, 'faint') + .2, .13): add(fx, k, slide(500 + rg.uniform(0, 250), 900, .05), .05)
add(fx, W(13, 'faint') + .05, slide(900, 180, .5), .09); add(fx, W(13, 'faint') + .5, thud(), .6); add(fx, W(14, 'Stopped') - .05, pop(1.3), .25); add(fx, W(15, 'Dave') - .05, shing(), .2)
for a in (n47, f1): add(fx, a, whoosh(), .1)
e = np.sqrt(np.convolve(voice[::480] ** 2, np.ones(24) / 24, 'same')); duck = np.interp(np.arange(N) / 480, np.arange(len(e)), 1 - .5 * np.clip(e / .05, 0, 1))
mix = sosfilt(butter(2, 70, 'high', fs=SR, output='sos'), voice) * 1.15 + bed * .11 * duck + fx * .8; mix = np.tanh(mix[:int(at * SR)] * 1.15); mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))
sf.write(out, mix, SR)
H = SR // FPS; ev = [float(np.sqrt(np.mean(voice[i * H:(i + 1) * H] ** 2))) for i in range(int(at * FPS) + 2)]; m = max(ev)
ev = [min(1, (x / m) ** .8 * 1.5) for x in ev]; ev = [round(.65 * ev[i] + .35 * ev[max(0, i - 1)], 3) if ev[i] > .05 else 0 for i in range(len(ev))]
json.dump({'lines': TL, 'env': ev}, open(tj, 'w')); print('length', round(at, 2))
