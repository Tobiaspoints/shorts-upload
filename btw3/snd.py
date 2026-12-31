"""Shared sound kit; a story's audio.py does `from snd import *`. usage: audio.py <voice dir> <lines.txt> <timeline.json> <mix.wav>   voice + original music + synthesised effects"""
import os, sys, json, re, difflib, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly, lfilter, butter, sosfilt
from math import gcd
vd, lt, tj, out = sys.argv[1:5]; SR = 48000; FPS = 24; TEMPO = float(os.environ.get('TEMPO', 1.13)); rg = np.random.default_rng(3)
lines = [l.strip().split('|', 1) for l in open(lt) if l.strip()]
gap = {int(k): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(lt)), 'gap.json'))).items()}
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
    sf.write('/tmp/snd_a.wav', x, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/snd_a.wav', '-af', f'atempo={TEMPO}', '-ar', str(SR), '/tmp/snd_b.wav'], check=True)
    x, _ = sf.read('/tmp/snd_b.wav'); x = x / np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2)) * .12
    f = int(.008 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); D = len(x) / SR
    w = align(l, [[h[0], max(0, h[1] - s0 / sr) / TEMPO, max(0, h[2] - s0 / sr) / TEMPO] for h in J['words']], D)
    TL.append(dict(who=who, at=round(at, 4), d=round(D + gap.get(i, .3), 4), words=w)); V.append((at, x)); at += D + gap.get(i, .3)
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

def m2f(m): return 440 * 2 ** ((m - 69) / 12)
def rhodes(m, d, g=1.):
    n = int(d * SR); t = np.arange(n) / SR; f = m2f(m); return g * (np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 3) * np.sin(2 * np.pi * f * t * 2)) * np.exp(-t * .9)) * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .12) * (1 + .12 * np.sin(2 * np.pi * 4.6 * t))
def kick(): n = int(.32 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 32)))) * np.exp(-t * 9) + noise(.32, 800, 4000, .001, .004) * .25
def snare(): n = int(.26 * SR); t = np.arange(n) / SR; return noise(.26, 900, 7500, .001, .055) * .75 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 24) * .5
def hat(o=0): return noise(.2 if o else .06, 6500, 14000, .001, .06 if o else .014) * .5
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
def finish(bedgain=.16, lp=9000):
    """Mix voice, music and effects; write the wav and the timeline with mouth levels."""
    b = sosfilt(butter(2, lp, 'low', fs=SR, output='sos'), bed)
    e = np.sqrt(np.convolve(voice[::480] ** 2, np.ones(24) / 24, 'same')); duck = np.interp(np.arange(N) / 480, np.arange(len(e)), 1 - .45 * np.clip(e / .05, 0, 1))
    v = sosfilt(butter(2, 70, 'high', fs=SR, output='sos'), voice) * 1.15; m = b * bedgain * duck
    r = lambda x: 20 * np.log10(np.sqrt(np.mean(x[:int(at * SR)] ** 2)) + 1e-9); print('music vs voice dB', round(r(m) - r(v), 1))
    mix = np.tanh((v + m + fx * .8)[:int(at * SR)] * 1.15); mix[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR)); sf.write(out, mix, SR); json.dump({'lines': TL}, open(tj, 'w')); print('length', round(at, 2))
