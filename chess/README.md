Chess Shorts: `voice.py` (Kokoro voice + sounds, writes timing.json) then `render.py` (board from real legal moves via python-chess, asserts checkmate, HTML frames to mp4).
`opera.json` is the first story (Morphy's Opera Game, mate in 1). Pieces: Cburnett set bundled in python-chess.
Needs: pip kokoro-onnx soundfile chess playwright; npm @fontsource/archivo @fontsource/archivo-black; Kokoro v1.0 model files.
Before using a puzzle, check that exactly one move mates.
