"""Pub story voices. usage: say.py nar <shard> <shards> | cast 0   (lines numbered from 2; lines 0-1 are the picked take 1)"""
import sys, os, json, torch
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs('out',exist_ok=True); torch.set_num_threads(4)
if sys.argv[1]=='nar':
    import torchaudio as ta; from chatterbox.tts import ChatterboxTTS; a,n=map(int,sys.argv[2:4]); L=json.load(open(H+'/tones.json')); R=json.load(open(H+'/redo.json')) if os.path.exists(H+'/redo.json') else None; IX=[r[0] for r in R] if R else [i+2 for i in range(len(L))]; L=[r[1:] for r in R] if R else L; m=ChatterboxTTS.from_pretrained(device='cpu')
    for i,s in [(i,s) for s in range(14 if R else 7) for i in range(len(L))][a::n]:
        t,_,e,c=L[i]; torch.manual_seed(s*7+8); w=m.generate(t,audio_prompt_path=H+'/../voices/r6/t0_2.wav',exaggeration=e*(1.,.85,1.2)[s%3],cfg_weight=c,temperature=.8); ta.save(f'out/t{IX[i]:02d}_{s}.wav',w,m.sr); print(i,s,flush=True)
else:
    import soundfile as sf; from qwen_tts import Qwen3TTSModel; m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
    C=dict(keith=("What the fuck is that?! Keep your voice down. I've known since two thousand and three. One pound eighty.","A man of sixty from the north of England, gravelly, low smoker's voice, Lancashire accent, an old regular at the pub. First he is suspicious and barks the question. Then he leans in close and mutters a secret, very dry. Then he is quietly smug. A real person talking, never an announcer."),
      mum=("Hiya love, it's your mum!","A woman of fifty-five from the north of England, warm, bright and loud, Lancashire accent, leaving a cheerful message on the phone, sing-song. A real person talking, never an announcer."))
    for k,(t,v) in C.items():
        for s in (1,2,3,4,5,6): torch.manual_seed(s); w,sr=m.generate_voice_design(text=t,language="English",instruct=v); sf.write(f'out/{k}_{s}.wav',w[0],sr)
