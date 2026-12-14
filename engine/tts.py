# Kokoro TTS per scene, with natural pause and light voice polish (EQ + compression + small room).
import sys, json, os, subprocess, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/root/tts/kokoro-v1.0.onnx", "/root/tts/voices-v1.0.bin")
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; voice = spec.get("voice","af_heart")
gap = spec.get("gap", 0.18); polish = spec.get("polish", True)
os.makedirs(out, exist_ok=True)
durs=[]; envs=[]
for i, sc in enumerate(spec["scenes"]):
    ext = os.environ.get("EXT_VOICE_DIR")
    if ext:
        s, sr = sf.read(f"{ext}/s{i}.wav"); s = s if s.ndim == 1 else s.mean(axis=1)
    else:
        s, sr = k.create(sc["vo"], voice=voice, speed=spec.get("speed",1.0), lang="en-gb" if voice.startswith("b") else "en-us")
    s = np.concatenate([s, np.zeros(int(sr*gap))])
    raw = f"{out}/raw{i}.wav"; sf.write(raw, s, sr)
    if polish:
        subprocess.run(["ffmpeg","-loglevel","error","-y","-i",raw,"-af",
          f"atempo={spec.get('tempo', 1.0) if os.environ.get('EXT_VOICE_DIR') else 1.0},highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.5:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,aecho=0.8:0.5:40:0.12,loudnorm=I=-16:TP=-1.5",
          "-ar",str(sr),f"{out}/s{i}.wav"],check=True)
        s, sr = sf.read(f"{out}/s{i}.wav")
    else:
        os.rename(raw, f"{out}/s{i}.wav")
    durs.append(len(s)/sr)
    hop = sr//30; n = len(s)//hop
    rms = np.array([np.sqrt(np.mean(s[j*hop:(j+1)*hop]**2)) for j in range(n)])
    rms = np.clip(rms / (np.percentile(rms, 95)+1e-6), 0, 1)
    envs.append([round(float(x),2) for x in rms])
json.dump({"durs":durs,"envs":envs}, open(f"{out}/durs.json","w")); print([round(d,1) for d in durs], round(sum(durs),1))
