"""The approved voice (sample 11), line by line with its own mood. usage: say.py make|redo <shard> <shards> | words <dir>"""
import sys, os, json, glob
H=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(H+'/tones.json'))
RD=json.load(open(H+'/redo.json')) if sys.argv[1]=='redo' else None
if sys.argv[1] in ('make','redo'):
    import torch, torchaudio as ta; from chatterbox.tts import ChatterboxTTS; torch.set_num_threads(4); os.makedirs('out',exist_ok=True); m=ChatterboxTTS.from_pretrained(device='cpu'); a,n=map(int,sys.argv[2:4])
    J=[(i,s) for s in range(8) for i in range(len(RD))][a::n] if RD else [(i,s) for s in range(6) for i in range(len(L))][a::n]; L=[r[1:] for r in RD] if RD else L
    for i,s in J: t,_,e,c=L[i]; torch.manual_seed(s*7+1); w=m.generate(t,audio_prompt_path=H+'/../voices/r2/vp232.wav',exaggeration=e*(.85 if s%3==0 else 1. if s%3==1 else 1.2),cfg_weight=c,temperature=.8); ta.save(f'out/t{RD[i][0]:02d}_r{s}.wav' if RD else f'out/t{i:02d}_{s}.wav',w,m.sr); print(i,s,w.shape[-1]/m.sr,flush=True)
else:
    import soundfile as sf; from scipy.signal import resample_poly; from faster_whisper import WhisperModel; m=WhisperModel('small.en',compute_type='int8'); o={}
    for f in sorted(glob.glob(sys.argv[2]+'/t*.wav')): x,sr=sf.read(f,dtype='float32'); x=resample_poly(x,160,sr//100).astype('float32'); o[os.path.basename(f)[:-4]]=[[w.word.strip(),round(w.start,2),round(w.end,2)] for s in m.transcribe(x,word_timestamps=True)[0] for w in s.words]
    json.dump(o,open(sys.argv[2]+'/words.json','w'))
