"""Which words does each sample really say? usage: words.py folder"""
import sys, glob, json, os
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8'); o={}
for f in sorted(glob.glob(sys.argv[1]+'/x_*.wav')): o[os.path.basename(f)]=' '.join(s.text.strip() for s in m.transcribe(f)[0]); print(f,o[os.path.basename(f)],flush=True)
json.dump(o,open(sys.argv[1]+'/words.json','w'),indent=1)
