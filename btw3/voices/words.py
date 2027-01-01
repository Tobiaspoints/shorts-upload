"""Which words does each sample really say? usage: words.py folder names.txt"""
import sys, json
import soundfile as sf, numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8'); o={}; d=sys.argv[1]
for n in open(sys.argv[2]).read().split():
    x,sr=sf.read(f'{d}/{n}.wav',dtype='float32'); x=resample_poly(x,16000//100,sr//100).astype('float32')
    W=[[w.word.strip(),round(w.start,2),round(w.end,2)] for s in m.transcribe(x,word_timestamps=True)[0] for w in s.words]; o[n]=W; print(n,'|',' '.join(w[0] for w in W),flush=True)
json.dump(o,open(f'{d}/words.json','w'))
