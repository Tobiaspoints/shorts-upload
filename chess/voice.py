"""Voice + sound for a chess Short. usage: voice.py story.json outdir modeldir"""
from say import say
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
story, out, models = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
SR = 24000; t = 0.15; track = []; beats = []
for b in story["beats"]:
    beat = {"id": b["id"], "start": t}
    if "say" in b:
        s, _ = k.create(say(b["say"]), voice=story["voice"], speed=story["speed"], lang="en-gb")
        track.append((t, s)); beat["voice"] = len(s) / SR; t += len(s) / SR + b.get("gap", .3)
    else: t += b["wait"]
    beat["end"] = t; beats.append(beat)
total = t + .3; mix = np.zeros(int(total * SR) + SR)
def add(at, s, g=1.): i = int(at * SR); mix[i:i+len(s)] += s[:len(mix)-i] * g
def env(d, k): x = np.arange(int(d * SR)) / SR; return x, np.exp(-x * k)
rng = np.random.default_rng(1)
def knock():
    x, e = env(.18, 38); return (np.sin(2*np.pi*190*x) + .5*np.sin(2*np.pi*430*x)) * e + rng.normal(0, .25, len(x)) * np.exp(-x*160)
def tick(f):
    x, e = env(.09, 60); return np.sin(2*np.pi*f*x) * e
def bell():
    x, e = env(1.6, 3); return sum(np.sin(2*np.pi*f*x) * a for f, a in ((523, 1), (784, .6), (1047, .4))) * e
for at, s in track: add(at, s / np.abs(s).max(), .85)
start = {b["id"]: b["start"] for b in beats}
for i in range(5): add(start["count"] + i, tick(1100 if i < 4 else 1500), .3)
for c in story["cues"]: add(start[c["beat"]] + c["at"], knock(), .55)
add(start[story["bell"]["beat"]] + story["bell"]["at"], bell(), .13)
x = np.arange(len(mix)) / SR   # quiet low pad so silence is never dead air
mix += .018 * sum(np.sin(2*np.pi*f*x + p) for f, p in ((110, 0), (164.8, 1), (220.5, 2))) * (1 + .3*np.sin(2*np.pi*.2*x))
mix = mix[:int(total * SR)]; mix *= .9 / np.abs(mix).max()
sf.write(f"{out}/audio.wav", mix, SR)
json.dump({"beats": beats, "total": total}, open(f"{out}/timing.json", "w"), indent=1); print(json.dumps(beats), total)
