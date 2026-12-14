# Still Unexplained: voice every scene of the jobs in jobs-su/queue.txt with Chatterbox (MIT) on a GitHub runner.
# Output: voice/su-out/<slug>/s{i}.wav (one wav per scene). Settings in jobs-su/voice.json.
import os, json, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
cfg = json.load(open("jobs-su/voice.json"))
torch.manual_seed(cfg.get("seed", 7))
m = ChatterboxTTS.from_pretrained(device="cpu")
for slug in [l.strip() for l in open("jobs-su/queue.txt") if l.strip()]:
    spec = json.load(open(f"jobs-su/{slug}.json")); out = f"voice/su-out/{slug}"; os.makedirs(out, exist_ok=True)
    for i, sc in enumerate(spec["scenes"]):
        w = m.generate(sc["vo"], audio_prompt_path=cfg["ref"], exaggeration=cfg["exaggeration"], cfg_weight=cfg["cfg"])
        ta.save(f"{out}/s{i}.wav", w, m.sr); print("made", slug, i, flush=True)
