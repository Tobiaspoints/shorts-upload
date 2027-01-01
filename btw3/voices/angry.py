"""Angry made-up voices. usage: angry.py qwen|chat <shard>. qwen = Qwen3-TTS voice design (Apache-2.0), chat = Chatterbox (MIT) copying the angry clip."""
import sys, os, glob, torch
k,i=sys.argv[1],int(sys.argv[2]); os.makedirs('out',exist_ok=True); torch.set_num_threads(4)
T="Your boss has fucked off hunting, and left you in charge of a dead whale. It's your first day, it's forty-five feet long, it's been on the beach for three days, and it absolutely fucking stinks. And this bloke walks over and goes, mate, you only need twenty sticks. So you go, do I come to YOUR work?"
E="Genuinely wound up and ranting, loud, fast, breathless, voice cracking with disbelief, shouting the funniest words, then dropping to a seething mutter. Sounds like a real bloke losing his temper in the pub, never an announcer, never reading."
V=["A big Englishman in his forties with a strong Yorkshire accent and a rough, gravelly voice. ",
"A big Englishman in his forties with a strong West Country, Bristol farmer accent and a deep, rough voice. ",
"A big Cockney Englishman in his forties with a strong East London accent and a hoarse, gravelly voice. ",
"An Englishman in his thirties with a strong Birmingham, Black Country accent and a nasal, exasperated voice. ",
"An Englishman in his thirties with a strong Liverpool Scouse accent and a high, outraged voice. ",
"An ordinary Englishman about thirty with an everyday southern accent, sarcastic and at the end of his tether. "]
if k=='qwen':
    import soundfile as sf; from qwen_tts import Qwen3TTSModel
    m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
    for s in range(3): torch.manual_seed(70+10*i+s); w,sr=m.generate_voice_design(text=T,language="English",instruct=V[i]+E); sf.write(f'out/g{i}_{s}.wav',w[0],sr); print(i,s,len(w[0])/sr,flush=True)
else:
    import torchaudio as ta; from chatterbox.tts import ChatterboxTTS; m=ChatterboxTTS.from_pretrained(device='cpu')
    for r in sorted(glob.glob('out/g*.wav')):
        for e in (.7,1.1): torch.manual_seed(3); w=m.generate(T,audio_prompt_path=r,exaggeration=e,cfg_weight=.3,temperature=.85); p=f'out/c{os.path.basename(r)[1:-4]}_{int(e*10)}.wav'; ta.save(p,w,m.sr); print(p,w.shape[-1]/m.sr,flush=True)
