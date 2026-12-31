# Voices btw/<slug>/lines.txt with Chatterbox (George), checks each line with Whisper, retries bad takes.
import os, sys, json, re, difflib, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
slug, shard, n = sys.argv[1], int(sys.argv[-2]), int(sys.argv[-1]); ONLY=[int(x) for x in sys.argv[2:-2]]  # queue file: '<slug> [line numbers to redo]'
lines=[l.strip() for l in open(f"btw3/{slug}/lines.txt") if l.strip()]
out=f"out"; os.makedirs(out,exist_ok=True)
m=ChatterboxTTS.from_pretrained(device="cpu"); w=WhisperModel("small.en",device="cpu",compute_type="int8")
norm=lambda s: re.sub(r"[^a-z ]","",s.lower().replace("-"," ")).split()
REF={"Y":("voice/t_y.wav",.75,.35),"L":("voice/t_l.wav",.8,.35),"S":("voice/t_s.wav",.8,.35),"P":("voice/t_p.wav",.4,.4),"C":("voice/t_c.wav",.45,.4)}
for i,l in enumerate(lines):
    if ONLY and i not in ONLY or (ONLY.index(i) if ONLY else i)%n!=shard: continue
    who,l=l.split("|",1); ref,ex,cf=REF[who]; best=None
    for t in range(4):
        torch.manual_seed(7+t*13)
        a=m.generate(l,audio_prompt_path=ref,exaggeration=ex,cfg_weight=cf)
        p=f"/tmp/t{t}.wav"; ta.save(p,a,m.sr)
        seg,_=w.transcribe(p,word_timestamps=True); ws=[x for s in seg for x in s.words]
        txt=" ".join(x.word for x in ws); r=difflib.SequenceMatcher(None,norm(l),norm(txt)).ratio()
        dur=a.shape[-1]/m.sr; wps=len(l.split())/dur
        score=r-(0.2 if wps<1.7 or wps>4.2 else 0)
        if best is None or score>best[0]: best=(score,a,txt,[[x.word.strip(),round(x.start,2),round(x.end,2)] for x in ws],dur)
        if score>0.9: break
    ta.save(f"{out}/l{i:03d}.wav",best[1],m.sr)
    json.dump({"i":i,"score":round(best[0],3),"heard":best[2],"words":best[3],"dur":best[4]},open(f"{out}/l{i:03d}.json","w"))
    print(i,round(best[0],2),best[2],flush=True)
