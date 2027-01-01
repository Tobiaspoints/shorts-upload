"""Reference voices. usage: refs2.py vctk | a | b
vctk: VCTK corpus (CC BY 4.0, volunteers who recorded for speech synthesis; credit it in the description). a/b: made-up voices from Qwen3-TTS (Apache-2.0)."""
import sys, os, io, numpy as np, soundfile as sf
k=sys.argv[1]; os.makedirs('out',exist_ok=True)
if k=='vctk':
    import pyarrow.parquet as pq; from huggingface_hub import HfFileSystem; from concurrent.futures import ThreadPoolExecutor
    fs=HfFileSystem(); F=sorted(fs.glob('datasets/sanchit-gandhi/vctk/**/*.parquet')); want={'p226','p232','p243','p254','p258','p273','p274','p278'}
    def scan(f):
        p=pq.ParquetFile(fs.open(f)); r=[]
        for g in range(p.num_row_groups):
            t=p.read_row_group(g,columns=['speaker_id','text']).to_pydict()
            if want&set(t['speaker_id']): r.append((f,g,set(t['speaker_id'])&want))
        return r
    R=sum(ThreadPoolExecutor(8).map(scan,F),[]); print(len(F),len(R),flush=True)
    for s in sorted(want):
        C=[]
        for f,g,S in R:
            if s in S and len(C)<60:
                t=pq.ParquetFile(fs.open(f)).read_row_group(g).to_pylist(); print(s,f[-20:],g,[c for c in t[0]],flush=True)
                for r in t:
                    if r['speaker_id']!=s or 'mic2' in str(r.get('file','')): continue
                    x,sr=sf.read(io.BytesIO(r['audio']['bytes'])); e=np.abs(x)>.02*np.abs(x).max(); i=np.where(e)[0]; x=x[max(0,i[0]-2000):i[-1]+2000]; C.append((len(x)/sr,r['text'],x,sr))
        C.sort(key=lambda c:-min(c[0],6)); o=[]; d=0; seen=set()
        for l,tx,x,sr in C:
            if tx in seen: continue
            seen.add(tx); o+=[x/np.abs(x).max()*.7,np.zeros(int(.12*sr))]; d+=l
            if d>12: break
        if o: sf.write(f'out/v{s}.wav',np.concatenate(o),sr); print(s,round(d,1),list(seen),flush=True)
else:
    import torch; from qwen_tts import Qwen3TTSModel; torch.set_num_threads(4)
    V=dict(a="A real English man in his early thirties chatting to a friend. Southern English accent, relaxed, calm, casual, slightly low voice, close to the microphone, dry and a little amused, natural unplanned rhythm with real ups and downs, like a podcast guest telling a story, not an announcer.",
           b="A laid-back English man, about thirty, medium-low warm voice, ordinary everyday British accent, telling his mate a mad story in a quiet room. Understated, conversational, words run together naturally, emphasises the funny bits, never sounds like he is reading.")[k]
    T="So my mate started this new job, right, and on the first morning the boss just hands him the keys to a digger. And he's going, I've never driven a digger in my life. And the boss goes, yeah, neither have I. Honestly, I couldn't believe it."
    m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
    for s in range(3): torch.manual_seed(40+s); w,sr=m.generate_voice_design(text=T,language="English",instruct=V); sf.write(f'out/{k}{s}.wav',w[0],sr); print(k,s,len(w[0])/sr,flush=True)
