# Voice test: two free, Apache-licensed speech models on a short baker scene. usage: run.py <vox1|vox2|vox3|zonos>
import sys, os, json, numpy as np, soundfile as sf, torch
k = sys.argv[1]; os.makedirs('out', exist_ok=True); torch.set_num_threads(4)
S = [("Y", "dry, weary, deadpan, a bit out of breath", "Right. So... I'm hanging off the back of the Titanic."), ("Y", "deadpan, muttering to himself", "And I only came here to make bread."), ("Y", "chatty, telling a mate a story", "Let me go back a bit. Two hours ago, I was asleep."),
     ("O", "urgent, shouting down a corridor", "Joughin! Get the bread up to the boats. All of it!"), ("Y", "half asleep, confused", "What... all of it? What boats?"), ("O", "urgent, sharp", "The lifeboats, man! Go!")]
LONG = "Yeah, so, I've been a baker for years, right, and honestly nothing ever happens. You get up, you make the bread, you go back to bed. That's it. That's the job. And I was perfectly happy with that, you know?"
D = {'vox1': "A working-class man from Liverpool in his thirties, warm rough voice, dry humour, natural casual conversation", 'vox2': "A British man in his thirties, northern English accent, relaxed and funny, talking naturally to a friend", 'vox3': "A middle-aged London man, gravelly cockney voice, deadpan and tired, casual natural talking"}
if k.startswith('vox'):
    from voxcpm import VoxCPM
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); sr = m.tts_model.sample_rate; torch.manual_seed(5)
    g = lambda t, **q: np.asarray(m.generate(text=t, cfg_value=2.0, inference_timesteps=10, **q)).squeeze()
    r = g(f"({D[k]}){LONG}"); sf.write(f'out/{k}_ref.wav', r, sr)
    o = g("(A stern British ship's officer in his fifties, deep commanding voice, urgent)Everybody up! Come on, get up, get up! The captain wants every man on deck, and he wants them there now!"); sf.write(f'out/{k}_off.wav', o, sr)
    a = []
    for w, st, t in S: a += [g(f"({st}){t}", reference_wav_path=f"out/{k}_{'ref' if w == 'Y' else 'off'}.wav"), np.zeros(int(sr * .22))]; print(t, len(a[-2]) / sr, flush=True)
    sf.write(f'out/{k}_scene.wav', np.concatenate(a), sr)
else:
    from huggingface_hub import hf_hub_download; from safetensors.torch import load_file; from transformers import AutoProcessor, Zonos3MiniForConditionalGeneration as Z
    I = "Zyphra/ZONOS3-Mini"; p = AutoProcessor.from_pretrained(I); m = Z.from_pretrained(I); torch.manual_seed(5); V = {n: load_file(hf_hub_download(I, f"voices/{n}.safetensors"))["codes"] for n in ("Rupert", "Cillian", "Thaddeus")}
    def g(t, v, f):
        c = [{"role": "user", "content": [{"type": "audio"}, {"type": "text", "text": t}]}]; i = p.apply_chat_template(c, tokenize=True, return_dict=True, processor_kwargs={"language": "en", "speaker_audio_codes": [V[v]]}); o = m.generate(**i, return_dict_in_generate=True); p.save_audio(p.decode(o.audio_sequences, o.sequences), f)
    for v in ("Rupert", "Cillian"):
        g(LONG, v, f'out/z_{v}_long.wav'); a = []
        for n, (w, st, t) in enumerate(S): f = f'/tmp/{n}.wav'; g(t, v if w == 'Y' else 'Thaddeus', f); x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1); a += [x, np.zeros(int(sr * .22))]
        sf.write(f'out/z_{v}_scene.wav', np.concatenate(a), sr)
