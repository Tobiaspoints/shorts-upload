"""Chatterbox over every reference in refs/. usage: chatter2.py <shard> <shards>"""
import sys, torch, os, glob, torchaudio as ta
a,n=map(int,sys.argv[1:]); os.makedirs('out',exist_ok=True); torch.set_num_threads(4)
T="It's your first day as a co-pilot, and your plane has just run out of fuel. In the sky. With sixty nine people on it. And you checked the fuel yourself. But the gauge was broken, so you worked it out by hand. In pounds. The plane uses kilos."
refs=sorted(glob.glob('refs/*.wav'))[a::n]; print(refs)
from chatterbox.tts_turbo import ChatterboxTurboTTS as A; from chatterbox.tts import ChatterboxTTS as B
for nm,C,o in (('t',A,dict(temperature=.8)),('o',B,dict(exaggeration=.6,cfg_weight=.3))):
    m=C.from_pretrained(device='cpu')
    for r in refs:
        for s in (1,2): torch.manual_seed(s); w=m.generate(T,audio_prompt_path=r,**o); p=f'out/x_{nm}_{os.path.basename(r)[:-4]}_{s}.wav'; ta.save(p,w,m.sr); print(p,w.shape[-1]/m.sr,flush=True)
