"""usage: voice.py <story dir> <kokoro dir> <out dir>   Kokoro voice per line, with estimated word times (anchored to the pauses)"""
import sys, os, re, json, glob, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import say
say.SOUNDS += [("kˈɑːdʒɐkˌɪn", "kɑːjˈɑːkɪn"), ("sˈɜːdʒi", "sɜːɡˈeɪ"), ("tˈuː θˈaʊzənd ən sˈɪkstiːn", "twˈɛnti sˌɪkstˈiːn")]
from kokoro_onnx import Kokoro
d, kd, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
k = Kokoro(glob.glob(kd + '/*.onnx')[0], glob.glob(kd + '/voices*')[0])
for i, l in enumerate(x.strip().split('|', 1)[1] for x in open(f'{d}/lines.txt') if x.strip()):
    ph = k.tokenizer.phonemize(say.say(l), 'en-gb')
    for x, y in say.SOUNDS: ph = ph.replace(x, y)
    a, sr = say.speak(k, l, 'bm_george', 1.1); print(i, round(len(a) / sr, 2), ph)
    e = np.array([np.abs(a[j:j + sr // 100]).max() for j in range(0, len(a), sr // 100)]); loud = e > .03 * e.max(); s0 = np.argmax(loud) / 100; s1 = (len(loud) - np.argmax(loud[::-1])) / 100
    gaps = []; j = 0
    while j < len(loud):
        if not loud[j]:
            q = j
            while q < len(loud) and not loud[q]: q += 1
            if s0 < j / 100 and q / 100 < s1 and q - j >= 7: gaps.append((j / 100, q / 100))
            j = q
        else: j += 1
    ws = l.split(); wt = [len(re.sub(r'[ˈˌː ]', '', k.tokenizer.phonemize(say.say(w), 'en-gb'))) + 1 for w in ws]; cum = np.r_[0, np.cumsum(wt)] / sum(wt); L = s1 - s0
    br = [n + 1 for n, w in enumerate(ws[:-1]) if w[-1] in ',.?!']; talk = L - sum(b - a_ for a_, b in gaps); pts = [(0, s0, s0)]
    for n in br:
        best = None
        for g in gaps:
            before = sum(b - a_ for a_, b in gaps if b <= g[0]); err = abs((g[0] - s0 - before) / talk - cum[n]) - .15 * min(.4, g[1] - g[0])
            if g[0] > pts[-1][2] and (best is None or err < best[0]): best = (err, g)
        if best and best[0] < .12: pts.append((n, best[1][0], best[1][1]))
    pts.append((len(ws), s1, s1)); W = []
    for (n0, _, t0), (n1, t1, _) in zip(pts, pts[1:]):
        for n in range(n0, n1): f = lambda c: t0 + (t1 - t0) * (c - cum[n0]) / (cum[n1] - cum[n0]); W.append([ws[n], round(float(f(cum[n])), 3), round(float(f(cum[n + 1])), 3)])
    sf.write(f'{out}/l{i:03d}.wav', a, sr); json.dump({'words': W}, open(f'{out}/l{i:03d}.json', 'w')); print('   pauses', [round(p[1], 2) for p in pts[1:-1]], 'of', br)
