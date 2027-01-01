"""First-line takes in Johnathan's picked voice (r6/t0_2, made up). usage: first.py index|chat|qwen <shard>"""
import sys, os, torch
H=os.path.dirname(os.path.abspath(__file__)); k,i=sys.argv[1],int(sys.argv[2]); O=H+'/out'; os.makedirs(O,exist_ok=True); torch.set_num_threads(4); REF=H+'/r6/t0_2.wav'
P=["It's your first day at the pub, and there's only one rule.","Do not tell the bloke in the corner what fucking year it is.","And you go, why? And your boss goes, because he thinks it's nineteen ninety-nine."]
if k=='index':
    from indextts.infer_v2_5 import IndexTTS2; import torchaudio as ta
    # happy angry sad afraid disgust low surprise calm, per line
    M={'whisper':[[0,0,0,.35,0,.2,0,.3],[0,.15,0,.6,0,0,.1,0],[0,0,0,.3,0,.2,.3,0]],'deadly':[[0,.3,0,0,0,.2,0,.3],[0,.75,0,.1,0,0,0,0],[.1,.2,0,0,0,0,.35,0]],'panic':[[0,0,0,.5,0,0,.35,0],[0,.35,0,.6,0,0,.3,0],[0,0,0,.4,0,0,.6,0]]}
    n=list(M)[i]; t=IndexTTS2(cfg_path="checkpoints/config.yaml",model_dir="checkpoints",use_bf16=False)
    for s in (5,11):
        o=[]
        for j,p in enumerate(P): torch.manual_seed(s); f=f'/tmp/p{j}.wav'; t.infer(spk_audio_prompt=REF,text=p,lang="EN",output_path=f,emo_vector=list(M[n][j]),use_random=False,duration_factor=.95); w,sr=ta.load(f); o+=[w,torch.zeros(w.shape[0],int(.1*sr))]
        ta.save(f'{O}/f_index_{n}_{s}.wav',torch.cat(o,1),sr)
elif k=='chat':
    import torchaudio as ta; from chatterbox.tts import ChatterboxTTS; m=ChatterboxTTS.from_pretrained(device='cpu')
    for e,c in ((.5,.4),(.8,.3),(1.2,.3)):
        for s in (3,8): torch.manual_seed(s); w=m.generate(' '.join(P),audio_prompt_path=REF,exaggeration=e,cfg_weight=c,temperature=.85); ta.save(f'{O}/f_chat_{int(e*10)}_{s}.wav',w,m.sr)
else:
    import soundfile as sf; from qwen_tts import Qwen3TTSModel
    V="A lad of about twenty from the north of England, warm Manchester accent, "; D=["leaning in and warning his mate about something deadly serious. Hushed and tense, then the swear word bursts out of him, then dry and deadpan.","telling his mates the maddest thing that has ever happened to him. Instantly gripping from the first word, urgent, big jumps in pitch, his voice cracks on the swear word, then goes dry and deadpan."]
    m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
    for a,d in enumerate(D):
        for s in (202,31,44): torch.manual_seed(s); w,sr=m.generate_voice_design(text=' '.join(P),language="English",instruct=V+d+" Sounds like a real person talking, never an announcer, never reading."); sf.write(f'{O}/f_qwen_{a}_{s}.wav',w[0],sr)
