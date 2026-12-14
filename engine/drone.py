# Generate a free, original dark ambient drone bed of a given length.
import sys, numpy as np, soundfile as sf
out, secs = sys.argv[1], float(sys.argv[2]); sr = 24000
t = np.arange(int(sr*secs))/sr; rng = np.random.default_rng(7)
x = np.zeros_like(t)
for f0, a in [(55,0.5),(55.4,0.4),(82.4,0.25),(110.3,0.12),(164.8,0.05)]:
    x += a*np.sin(2*np.pi*f0*t + 0.6*np.sin(2*np.pi*0.07*t))
noise = rng.standard_normal(len(t)); k = 400
noise = np.convolve(noise, np.ones(k)/k, mode='same')*8
x = x*(0.75+0.25*np.sin(2*np.pi*0.05*t)) + noise*0.3
# soft heartbeat-like pulse every ~1.6s
beat = np.zeros_like(t)
for s in np.arange(0.8, secs, 1.6):
    for d in (0, 0.22):
        i = int((s+d)*sr); n = int(0.18*sr)
        if i+n < len(t): beat[i:i+n] += np.sin(2*np.pi*48*np.arange(n)/sr)*np.exp(-np.arange(n)/(0.04*sr))*(1 if d==0 else 0.7)
x += beat*0.6
fade = np.minimum(1, np.minimum(t/1.5, (secs-t)/1.5))
x = x*fade; x = x/np.max(np.abs(x))*0.8
sf.write(out, x.astype(np.float32), sr)
