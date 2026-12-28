# Back Then Was Worse v2 (3D cartoon Shorts)
Blender runs from PyPI (`pip install bpy`, Python 3.13). No Blender install needed.
1. `btw3/<slug>/lines.txt`: one line per sentence, `G|` narrator (George) or `D|` Dave (Lewis). Put the slug in `voice-queue.txt`, push: btw3-voice records it into `<slug>/voice` (about 8 min).
2. `<slug>/audio.py voice lines.txt tl.json mix.wav`: timing, music, effects, mouth data.
3. `<slug>/film.py tl.json out c 30 5`: quick stills, one per shot (`cc` = two per shot). Fix the look here.
4. Put the slug in `render-queue.txt`, push: btw3-render splits frames over 19 free GitHub machines and commits `<slug>/clean.mp4`.
5. `finish.py <slug> clean.mp4 mix.wav final.mp4`: captions (caps.json), sound, 1080x1920.
`kit.py` holds the characters (Char.pose), props and camera; film.py has sets and one function per shot.

`music.py` and `snd.py`: shared pieces for the music stories (props, people, sound kit; gaps between lines live in `<slug>/gap.json`).
