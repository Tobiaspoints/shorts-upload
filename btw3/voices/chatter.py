"""Chatterbox samples (MIT). usage: chatter.py <turbo|orig> ; clones our own Qwen-designed voices, so no real person is copied."""
import sys, torch, os, torchaudio as ta
k=sys.argv[1]; os.makedirs('out',exist_ok=True); torch.set_num_threads(4)
T="It's your first day working on the roads, and your boss hands you half a ton of dynamite. You go, what's this for? And he points at a dead whale. So you wait for him to laugh. He's not laughing."
refs=[l.strip() for l in open('btw3/voices/refs.txt') if l.strip()]
if k=='turbo':
    from chatterbox.tts_turbo import ChatterboxTurboTTS as C
    opts=[dict(temperature=.8),dict(temperature=1.0)]
else:
    from chatterbox.tts import ChatterboxTTS as C
    opts=[dict(exaggeration=.7,cfg_weight=.3),dict(exaggeration=.5,cfg_weight=.4)]
m=C.from_pretrained(device='cpu')
for r in refs:
    for j,o in enumerate(opts):
        torch.manual_seed(7+j); w=m.generate(T,audio_prompt_path=f'btw3/voices/{r}.wav',**o); ta.save(f'out/c_{k}_{r}_{j}.wav',w,m.sr); print(r,j,w.shape[-1]/m.sr,flush=True)
