# Daily "What if...?" Shorts runbook (channel shorts.9)

Goal: 3 new, unique 30-40s "What if...?" shorts per day, scheduled 12:00, 16:00, 20:00 UK. Voice am_echo speed 1.15. Presenter Milo (engine/src/Character.tsx), give each scene a "pose": wave|point|open|shrug|think|cross.

1. Pick 3 new titles not in titles.txt. Varied topics (space, body, earth, animals, history, tech, money). Original script, real facts, a twist, end "Follow for a new what if every day."
2. Write jobs/<slug>.json (see jobs/moon.json): 7-9 scenes, ~4-5s each, visuals: emoji | stat | bars | cta. Headline accent word wrapped in *stars*. Total 30-40s.
3. Setup (fresh container only): cd engine && npm i remotion@4 @remotion/cli@4 @remotion/renderer@4 react@18 react-dom@18 typescript (project dir ~/vm with src/ = engine/src);
   pip install kokoro-onnx soundfile; download kokoro-v1.0.onnx + voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ into /root/tts.
4. Render: engine/make.sh jobs/<slug>.json <slug>  -> /root/out/<slug>.mp4 (check a few frames).
5. Copy to videos/<slug>.mp4, add to titles.txt, commit + push (repo is public so YouTube Studio can fetch raw URL).
6. Upload: built-in Claude browser on the user's Mac, studio upload page (navigate fresh each time), run engine/upload.js (fill placeholders; or python3 engine/upjs.py <name> <HH:MM> "<D Mon YYYY>"). It sets the date too. Channel is phone-verified (10 Dec), so no daily upload cap issue. Verify in Studio Shorts list.
7. Delete videos older than 2 days from videos/ to keep the repo small.
