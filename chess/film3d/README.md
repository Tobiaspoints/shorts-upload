# 3D famous-game videos
`kit.py` (cartoon people), `set3d.py` (pieces, playable board, players), `snd.py`, `voice.py`, `finish.py`. One folder per game, e.g. `carlsen/`.
1. `lines.txt`, `gap.json` -> `voice.py <game> /root/kokoro /tmp/v` -> `<game>/audio.py /tmp/v <game>/lines.txt <game>/tl.json <game>/mix.wav`
2. Quick stills: `<game>/film.py <game>/tl.json /tmp/st c 25 6`
3. Full render: put the folder name in `render-queue.txt` and push; GitHub splits it over 19 machines and commits `clean.mp4`.
4. `finish.py <game> <game>/clean.mp4 <game>/mix.wav out.mp4` adds captions, big titles (`caps.json`) and sound.
