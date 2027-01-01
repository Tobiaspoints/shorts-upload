"""VoxCPM2 acting pass. usage: voice2.py <slug> <take no> <seed>. takes.json: [{who, lines:[..], style}] ; consecutive lines are spoken in one breath, then cut at the pauses."""
import sys, os, json, re, difflib, numpy as np, soundfile as sf, torch
slug, tk, sd = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs('out', exist_ok=True); torch.set_num_threads(4)
D = f'btw3/{slug}'; T = json.load(open(f'{D}/takes.json')); R = T['refs']; tk_ = T['takes'][tk]; L = [l.strip().split('|', 1) for l in open(f'{D}/lines.txt') if l.strip()]
who = L[tk_['lines'][0]][0]; ref = R[tk_.get('ref', who)]; txt = ' '.join(L[i][1] for i in tk_['lines'])
from voxcpm import VoxCPM; from faster_whisper import WhisperModel
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); sr = m.tts_model.sample_rate; w = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split(); mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
import librosa
for sd in range(sd + tk * 100, sd + tk * 100 + int(sys.argv[4])):
    torch.manual_seed(sd); np.random.seed(sd); kw = dict(cfg_value=tk_.get('cfg', 2.0), inference_timesteps=12, reference_wav_path=ref['wav'])
    if tk_.get('style'): txt_ = f"({tk_['style']}){txt}"
    else: txt_ = txt; kw.update(prompt_wav_path=ref['wav'], prompt_text=ref['text'])
    a = np.asarray(m.generate(text=txt_, **kw)).squeeze(); p = f'out/t{tk:02d}_{sd}.wav'; sf.write(p, a, sr)
    ws = [[x.word.strip(), round(x.start, 3), round(x.end, 3)] for s in w.transcribe(p, word_timestamps=True, beam_size=5)[0] for x in s.words]; heard = ' '.join(x[0] for x in ws)
    y = librosa.resample(a, orig_sr=sr, target_sr=16000); f0, vf, _ = librosa.pyin(y, fmin=60, fmax=450, sr=16000); st = 12 * np.log2(f0[~np.isnan(f0)] / 100) if np.any(~np.isnan(f0)) else np.zeros(1)
    J = dict(take=tk, seed=sd, who=who, lines=tk_['lines'], text=txt, heard=heard, score=round(difflib.SequenceMatcher(None, norm(txt), norm(heard)).ratio(), 3), mos=round(float(mos(torch.from_numpy(y).float()[None], 16000)), 2), pitch=round(float(np.median(st)), 1), lively=round(float(np.std(st)), 2), dur=round(len(a) / sr, 2), words=ws)
    json.dump(J, open(p[:-3] + 'json', 'w')); print({k: v for k, v in J.items() if k != 'words'}, flush=True)
