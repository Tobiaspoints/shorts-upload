"""IndexTTS 2.5 with an anger dial (the engine inside VoiceStudio; bilibili licence: free incl. commercial under 100M users). usage, from the index-tts folder: index.py <shard> <shards>"""
import sys, os, glob, torch
H=os.path.dirname(os.path.abspath(__file__)); a,n=map(int,sys.argv[1:3]); os.makedirs(H+'/out',exist_ok=True); torch.set_num_threads(4)
R=open(H+'/index_refs.txt').read().split()
M=dict(rant=[0,.75,0,0,.1,0,.1,0], fume=[0,.45,0,0,.2,0,.3,0], mix=None)
P=["Your boss has fucked off hunting, and left you in charge of a dead whale.","It's your first day, it's forty-five feet long, it's been on the beach for three days, and it absolutely fucking stinks.","And this bloke walks over and goes, mate, you only need twenty sticks.","So you go, do I come to YOUR work?"]
MIX=[[0,.5,0,0,0,0,.3,0],[0,.6,0,0,.3,0,0,0],[.2,0,0,0,0,0,0,.4],[0,1.,0,0,0,0,.1,0]]
J=[(r,m) for r in R for m in M][a::n]
from indextts.infer_v2_5 import IndexTTS2; import torchaudio as ta
t=IndexTTS2(cfg_path="checkpoints/config.yaml",model_dir="checkpoints",use_bf16=False)
for r,m in J:
    o=[]
    for i,p in enumerate(P):
        torch.manual_seed(5); f=f'/tmp/p{i}.wav'; t.infer(spk_audio_prompt=H+'/'+r,text=p,lang="EN",output_path=f,emo_vector=list(MIX[i] if m=='mix' else M[m]),use_random=False,duration_factor=.92); w,sr=ta.load(f); o+=[w,torch.zeros(w.shape[0],int(.12*sr))]
    p=f"{H}/out/i_{os.path.basename(r)[:-4]}_{m}.wav"; w=torch.cat(o,1); ta.save(p,w,sr); print(p,w.shape[1]/sr,flush=True)
