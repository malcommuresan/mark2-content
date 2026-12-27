# Motion engine

Style wanted by Malcom (2026-12-22): stick figures telling a story in ONE continuous side-view world, with the usual MARK II charter
(yellow neon figure, dark navy, light cones, small lead-in + BIG glowing caption at the top). Reference: tiktok nutriclip.io. The 3D "ad" look was refused.

- `stick.js`: toolbox (jointed figure with IK, climb/stand poses, fire, sparks, labels, captions, glow, camera). `sfxlib.py`: synthesised sounds.
- `kit.js`: shared charter kit (camera rig, walk cycle, light cones, mission cards, XP bar, giant phone, captions/vignette/grain, frame loop via `play`). Worlds, characters and props stay hand-written per film. Example: `videos/2026-12-23-feeding-later`.
- `acting.js`: shared acting helpers (poses, landing, sitting, hats, easing). `sfxkit.py`: `Kit` class to place sounds on spoken words (`k.p(k.W(i), sound, gain, pan)`) with the usual stock sounds. Examples: the films of 2026-12-28 to 2026-12-30.
- `videos/<id>/`: one hand-written film per video (`scene.js`, `words.json`, `sfx.py`). Each film gets its own world, characters and gags: never reuse one.
- Voice: push a job with `"stage": "voice"` and `tts`; the workflow writes `voices/<id>.mp3` and `voices/<id>.words.json`. Then `tighten.py` shortens the pauses.
- `npm ci`, check frames with `node render.mjs <id> --fast --scale .4 --still 1.2,5.5 --out dir`, film with `--from a --to b --out part.mp4` (about 0.5 s per frame, two halves in parallel), then mix voice, music (`track.mp3` from 10 s) and `sfx.py`.
- `lib.js` and `videos/2026-12-22-open-loop` are the refused 3D test, kept for reference only.
