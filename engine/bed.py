# Original synthesized music bed for EpicShort: driving pulse + whoosh at each cut + boom on impact scenes.
import sys, json, numpy as np, soundfile as sf
spec = json.load(open(sys.argv[1])); durs = json.load(open(sys.argv[2]))['durs']; out = sys.argv[3]
sr = 24000; secs = sum(durs) + 0.6; t = np.arange(int(sr*secs))/sr; x = np.zeros_like(t)
rng = np.random.default_rng(3); bpm = 112; beat = 60/bpm
root = [55.0, 55.0, 43.65, 49.0]  # A, A, F, G (bass roots, cycles per bar)
for k, s in enumerate(np.arange(0, secs, beat/2)):
    i = int(s*sr); n = int(0.22*sr)
    if i+n >= len(t): break
    env = np.exp(-np.arange(n)/(0.06*sr))
    f0 = root[int(s/(beat*4)) % 4]
    x[i:i+n] += 0.5*np.sin(2*np.pi*f0*np.arange(n)/sr)*env           # sub pulse
    if k % 2 == 0:
        kn = int(0.12*sr); x[i:i+kn] += 0.9*np.sin(2*np.pi*(60*np.exp(-np.arange(kn)/(0.03*sr))+40)*np.arange(kn)/sr)*np.exp(-np.arange(kn)/(0.05*sr))  # kick
    else:
        hn = int(0.04*sr); x[i:i+hn] += 0.12*rng.standard_normal(hn)*np.exp(-np.arange(hn)/(0.008*sr))  # hat
# soft pad
for f0, a in [(220, 0.05), (277.2, 0.04), (329.6, 0.04)]:
    x += a*np.sin(2*np.pi*f0*t)*(0.6+0.4*np.sin(2*np.pi*0.1*t))
acc = 0
for i, d in enumerate(durs):
    if i > 0:  # whoosh into each cut
        n = int(0.35*sr); s0 = int(max(0, acc-0.3)*sr)
        w = rng.standard_normal(n); w = np.convolve(w, np.ones(30)/30, mode='same')
        x[s0:s0+n] += 0.9*w*np.sin(np.linspace(0, np.pi, n))**2
    fx = spec['scenes'][i].get('visual', {}).get('fx')
    if fx in ('shake', 'flash'):
        n = int(0.9*sr); s0 = int(acc*sr)
        x[s0:s0+n] += 1.4*np.sin(2*np.pi*(40+30*np.exp(-np.arange(n)/(0.1*sr)))*np.arange(n)/sr)*np.exp(-np.arange(n)/(0.25*sr))
    acc += d
fade = np.minimum(1, np.minimum(t/0.05, (secs-t)/0.4)); x *= fade
x = np.tanh(x*1.2); x = x/np.max(np.abs(x))*0.9
sf.write(out, x.astype(np.float32), sr)
