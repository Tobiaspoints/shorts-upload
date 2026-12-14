import sys, json, os, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/root/tts/kokoro-v1.0.onnx", "/root/tts/voices-v1.0.bin")
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; voice = spec.get("voice","am_michael")
os.makedirs(out, exist_ok=True)
durs=[]; envs=[]
for i, sc in enumerate(spec["scenes"]):
    s, sr = k.create(sc["vo"], voice=voice, speed=spec.get("speed",1.1), lang="en-gb" if voice.startswith("b") else "en-us")
    s = np.concatenate([s, np.zeros(int(sr*spec.get("gap",0.25)))])
    sf.write(f"{out}/s{i}.wav", s, sr); durs.append(len(s)/sr)
    hop = sr//30; n = len(s)//hop
    rms = np.array([np.sqrt(np.mean(s[j*hop:(j+1)*hop]**2)) for j in range(n)])
    rms = np.clip(rms / (np.percentile(rms, 95)+1e-6), 0, 1)
    envs.append([round(float(x),2) for x in rms])
json.dump({"durs":durs,"envs":envs}, open(f"{out}/durs.json","w")); print([round(d,1) for d in durs])
