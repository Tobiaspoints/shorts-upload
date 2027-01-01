"""choose the best try of every take, cut it into lines. usage: pick.py [take=seed ...]   writes voice/l###.wav/json and gap.json"""
import json, glob, sys, os, re, difflib, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); L = [l.strip().split('|', 1) for l in open(f'{H}/lines.txt') if l.strip()]; J = [(f, json.load(open(f))) for f in glob.glob(f'{H}/takes/*.json')]; F = dict(a.split('=') for a in sys.argv[1:]); os.makedirs(f'{H}/voice', exist_ok=True)
GAP = json.load(open(f'{H}/gapset.json')); nat = {}; norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()); N = len(json.load(open(f'{H}/takes.json'))['takes']) // 2; P0 = float(os.environ.get('PITCH', 6.5))
for tk in range(N):
    C = [x for x in J if x[1]['take'] % N == tk]
    if not C: print('missing', tk); continue
    C.sort(key=lambda x: -(x[1]['mos'] + .06 * min(5, x[1]['lively']) - 6 * max(0, .97 - x[1]['score']) - .08 * abs(x[1]['pitch'] - P0) - .25 * max(0, 3.4 - len(x[1]['text'].split()) / x[1]['dur'])))
    for f, j in C: print(tk, j['seed'], j['who'], 'match', j['score'], 'mos', j['mos'], 'lively', j['lively'], 'pitch', j['pitch'], 'dur', j['dur'], '|', j['heard'])
    f, j = next((x for x in C if str(x[1]['seed']) == F.get(str(tk))), C[0]); x, sr = sf.read(f[:-4] + 'wav'); W = j['words']; A = [norm(w) for i in j['lines'] for w in L[i][1].split()]; own = [i for i in j['lines'] for w in L[i][1].split()]; B = [norm(w[0]) for w in W]; lab = [None] * len(B)
    for a, b, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(n): lab[b + k] = own[a + k]
    last = j['lines'][0]
    for k in range(len(lab)): last = lab[k] = lab[k] if lab[k] is not None else last
    for i in j['lines']:
        ws = [w for w, q in zip(W, lab) if q == i]; pr = [w[2] for w, q in zip(W, lab) if q < i]; nx = [w[1] for w, q in zip(W, lab) if q > i]
        def quiet(a, b):  # the quietest spot between two words
            if b - a < .03: return (a + b) / 2
            e = [np.sqrt(np.mean(x[int((a + u * .01) * sr):int((a + u * .01 + .02) * sr)] ** 2)) for u in range(max(1, int((b - a) * 100)))]; return a + .01 * int(np.argmin(e)) + .01
        a = quiet(max(pr), ws[0][1]) if pr else 0; b = quiet(ws[-1][2], min(nx)) if nx else len(x) / sr
        sf.write(f'{H}/voice/l{i:03d}.wav', x[int(a * sr):int(b * sr)], sr); json.dump(dict(words=[[w, round(p - a, 3), round(q - a, 3)] for w, p, q in ws], dur=b - a), open(f'{H}/voice/l{i:03d}.json', 'w'))
        if nx: nat[str(i)] = round(max(.12, min(nx) - ws[-1][2] - .1), 2)
json.dump({str(i): GAP.get(str(i), nat.get(str(i), .25)) for i in range(len(L))}, open(f'{H}/gap.json', 'w'))
