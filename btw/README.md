# Back Then Was Worse
Animated history videos drawn as SVG in React (kit.tsx = characters/sets, night.tsx = one function per script line), rasterised with resvg, piped to ffmpeg.
1. Write `btw/<slug>/lines.txt`, put slug in `btw/queue.txt`, push: btw-voice workflow records it (Chatterbox George, Whisper-checked) into `btw/<slug>/voice`.
2. In /root/btw: copy engine, `npm i`, build fredoka.ttf from @fontsource/fredoka (woff2 -> ttf, delete GSUB or "fi" breaks).
3. `audio.py voice lines.txt tl.json mix.wav`, `b.sh`, `render.js tl.json video k 4 pK.mp4` for k=0..3, concat, mux.
4. `shorts.js <clip> out.mp4` for Shorts. Check with `sheet` mode before rendering.
