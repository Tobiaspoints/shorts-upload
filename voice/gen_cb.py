# Generate shorts.9 voiceovers with Chatterbox (MIT, Resemble AI) on a Mac.
# usage: python gen_cb.py OUTDIR [slug ...]   (no slugs = samples only)
import sys, os, json, urllib.request, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
dev = "mps" if torch.backends.mps.is_available() else "cpu"
m = ChatterboxTTS.from_pretrained(device=dev)
RAW = "https://raw.githubusercontent.com/Tobiaspoints/shorts-upload/main/"
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
ref = os.path.join(out, "ref_michael.wav")
if not os.path.exists(ref): urllib.request.urlretrieve(RAW + "voice/ref_michael.wav", ref)
slugs = sys.argv[2:]
if not slugs:
    t = "If friction stopped for five seconds, you'd fall before you could blink. But that's not the worst part."
    for name, kw in [("default", {}), ("michael", {"audio_prompt_path": ref})]:
        for ex in (0.5, 0.7):
            w = m.generate(t, exaggeration=ex, cfg_weight=0.5, **kw)
            ta.save(f"{out}/sample_{name}_{ex}.wav", w, m.sr)
    print("samples done"); sys.exit()
for s in slugs:
    spec = json.load(urllib.request.urlopen(RAW + f"jobs3/{s}.json"))
    os.makedirs(f"{out}/{s}", exist_ok=True)
    for i, sc in enumerate(spec["scenes"]):
        p = f"{out}/{s}/s{i}.wav"
        if os.path.exists(p): continue
        w = m.generate(sc["vo"], audio_prompt_path=ref, exaggeration=0.6, cfg_weight=0.5)
        ta.save(p, w, m.sr)
    print("done", s, flush=True)
