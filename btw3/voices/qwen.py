"""Qwen3-TTS voice-design samples (Apache-2.0). usage: qwen.py <index>"""
import sys, torch, soundfile as sf, os
from qwen_tts import Qwen3TTSModel
i=int(sys.argv[1]); os.makedirs('out',exist_ok=True); torch.set_num_threads(4)
T="It's your first day working on the roads, and your boss hands you half a ton of dynamite. You go, what's this for? And he points at a dead whale. So you wait for him to laugh. He's not laughing."
V=["A real young man from London in his early twenties telling his mates a ridiculous true story down the pub. Natural British accent, casual, quick, dry and amused, slightly cheeky, talking not reading, with big natural ups and downs in pitch.",
"A British man in his late twenties, warm relaxed Northern English accent, dry deadpan comedian telling a funny story to a friend. Conversational, unpolished, close to the microphone, speeds up and slows down naturally.",
"A young British male YouTuber, low relaxed voice, fast and confident, sarcastic and amused, sounds like a real person talking off the cuff, not an announcer.",
"A young American man in his twenties with a low, slightly raspy, relaxed voice, telling a ridiculous story fast and deadpan to a friend, amused and casual, not an announcer."]
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
for s in range(3):
    torch.manual_seed(100*i+s); w,sr=m.generate_voice_design(text=T,language="English",instruct=V[i]); sf.write(f'out/q{i}_{s}.wav',w[0],sr); print(i,s,len(w[0])/sr,flush=True)
