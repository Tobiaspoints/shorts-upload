"""Livelier storyteller takes of an opening (Qwen3-TTS voice design, Apache-2.0). usage: takes.py <shard>"""
import sys, os, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
i=int(sys.argv[1]); os.makedirs('out',exist_ok=True); torch.set_num_threads(4)
T="In this town, your front door tells you how many days you've got left, and this morning mine said fucking one. Yesterday it said nineteen thousand, so that's not ideal. Nobody knows how the doors know, but the last one to hit zero was Pete at number twelve, and the next morning they found him dead, underneath his own front door."
V=["A lad of about twenty from the north of England, warm Manchester accent, telling his mates a mad story that happened to him this morning. Starts hooked and urgent, his voice jumps in panic on the swear word, then goes dry and deadpan.",
"A British man of about thirty, relaxed southern accent, cheeky and quick, telling a gripping story to a friend. Big changes in pitch, leans in close and quiet for the secrets, cracks up slightly at the ridiculous bits.",
"A Yorkshireman in his forties with a rich, gravelly, warm voice, a brilliant pub storyteller. Plays it dead straight, pauses before the punchline, disbelief on the swear word.",
"A nervous British teenage lad, voice slightly cracking, talking fast because he is genuinely scared, and funny without meaning to be.",
"A Welshman of about thirty with a strong musical Valleys accent, telling an unbelievable story with huge energy, pitch rising and falling, shocked on the swear word.",
"An Irishman of about thirty-five with a strong Dublin accent, natural born storyteller, playful, lilting, conspiratorial, then outraged on the swear word."]
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
for s in range(3):
    torch.manual_seed(200+10*i+s); w,sr=m.generate_voice_design(text=T,language="English",instruct=V[i]+" Sounds like a real person talking, never an announcer, never reading."); sf.write(f'out/t{i}_{s}.wav',w[0],sr); print(i,s,len(w[0])/sr,flush=True)
