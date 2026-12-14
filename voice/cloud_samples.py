# Voice samples for both channels with Chatterbox (MIT), run on a free GitHub Actions runner.
import os, urllib.request, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
torch.manual_seed(7)
m = ChatterboxTTS.from_pretrained(device="cpu")
out = "out"; os.makedirs(out, exist_ok=True)
MAIN = "https://raw.githubusercontent.com/Tobiaspoints/shorts-upload/main/voice/"
SU = "https://raw.githubusercontent.com/Tobiaspoints/shorts-upload/claude/project-thread-awkgz2/voice/"
def get(url, name):
    p = os.path.join(out, name)
    if not os.path.exists(p): urllib.request.urlretrieve(url, p)
    return p
WI = "If friction stopped for five seconds, you'd fall before you could blink. But that's not the worst part. Every car on the road can't brake or steer."
SUT = "In December nineteen hundred, a boat reached the Flannan Isles lighthouse. All three keepers were gone. The table was set, the clock had stopped, and one coat was still on its hook."
jobs = [
  ("whatif_A_default", WI, None, 0.5, 0.5),
  ("whatif_B_default_energetic", WI, None, 0.7, 0.4),
  ("whatif_C_michael", WI, get(MAIN+"ref_michael.wav","ref_michael.wav"), 0.6, 0.5),
  ("unexplained_A_onyx", SUT, get(SU+"su_ref_am_onyx.wav","su_onyx.wav"), 0.35, 0.3),
  ("unexplained_B_george", SUT, get(SU+"su_ref_bm_george.wav","su_george.wav"), 0.35, 0.3),
  ("unexplained_C_lewis", SUT, get(SU+"su_ref_bm_lewis.wav","su_lewis.wav"), 0.35, 0.3),
]
for name, text, ref, ex, cfg in jobs:
    kw = {"audio_prompt_path": ref} if ref else {}
    w = m.generate(text, exaggeration=ex, cfg_weight=cfg, **kw)
    ta.save(f"{out}/{name}.wav", w, m.sr)
    print("made", name, flush=True)
