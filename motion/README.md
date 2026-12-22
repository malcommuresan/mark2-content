# 3D motion engine (test, waiting for Malcom's approval)

- `lib.js`: shared toolbox (3D extruded text, bursts, lighting, bloom and camera effects, word-synced captions).
- `videos/<id>/`: one hand-written film per video: `scene.js` (shots), `words.js` (word timings), `sfx.py` (sound effects). Never reuse a shot from another video.
- `npm ci && node render.mjs <id> --still 1.2,5.5 --scale .4 --out dir` for check frames, `--from a --to b --out part.mp4` for the video (about 1.4 s per frame on 2 CPUs; run two halves in parallel).
- Then mix the voice, music and `sfx.py` output with ffmpeg, and re-encode at about 10 Mbit/s.
