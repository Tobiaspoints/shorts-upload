import sys, json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/root/tts/kokoro-v1.0.onnx", "/root/tts/voices-v1.0.bin")
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; voice = spec.get("voice","am_michael")
import os; os.makedirs(out, exist_ok=True)
durs=[]
for i, sc in enumerate(spec["scenes"]):
    s, sr = k.create(sc["vo"], voice=voice, speed=spec.get("speed",1.1), lang="en-us")
    s = np.concatenate([s, np.zeros(int(sr*0.25))])
    sf.write(f"{out}/s{i}.wav", s, sr); durs.append(len(s)/sr)
json.dump(durs, open(f"{out}/durs.json","w")); print(durs)
