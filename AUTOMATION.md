# Daily run: 2 MARK II videos

Each daily run makes 2 new videos (1 regular one at 12:30 + 1 "F-bomb lock-in" speech at 18:30, see 2b) and schedules them through Buffer (YouTube fallback: Metricool, see step 5). Follow every step; don't ask the user anything (nobody is watching). If a step fails, retry once, then finish what you can and report clearly.

## 0. Setup
- add_repo malcommuresan/mark2-content with access "push", clone it, work inside it.
- Commit with `git -c push.negotiate=true push -q origin main` (end commit messages with the attribution lines the session gives you).
- Read this file, `motion/README.md`, `motion/stick.js` (toolbox), `motion/videos/2026-12-22-boring-you/scene.js` (quality benchmark, approved by Malcom), and list the past `jobs/` and `motion/videos/` to avoid repeating a topic, world or gag.
- Finish and schedule video 1 completely before starting video 2.

## 1. Inspiration (free)
- Monid: run `/free/tiktok/videos` (provider sft, body `{"handle": "...", "limit": 10}`, maxCost 0) on 2 of these handles (rotate by day): nutriclip.io, tothesummit1, humainement.smart, traitriche, whatopia4, cluberich.
- Pick the 1–2 top-viewed videos and get `/free/tiktok/transcript` (body `{"video": "<video url>"}`; 404 means the video has no speech, so pick another) to study the mechanic: confrontational or counter-intuitive hook, a real study, story or number, a metaphor, 30–40 s.
- cluberich mechanic (11.9M, 340K and 294K views): a direct "bro" speech to the viewer, about 60–70 s, short punchy imperative lines ("Make the call. Start the business. Hit the gym."), "nobody's coming to save you", time running out, "one morning you wake up and 10 years are gone". Good for 1 of the 2 daily videos (a longer, rhythmic 'lock in' speech).
- NEVER copy or translate their scripts: only reuse the mechanic. Topics: discipline, procrastination, habits, dopamine, focus, self-image, consistency.
- nutriclip.io mechanic (up to 1.5M views): NO speech, one continuous side-view world, labelled stick figures in a race, knocked out one by one, the last one wins. It is the visual reference for every film.
- Check `jobs/` so no topic, study or metaphor is reused.

## 2. Scripts (English)
- Each script is 10–12 lines, ~85–110 words, 35–48 s once the pauses are tightened.
- It must be a STORY that can be drawn: characters who want something, obstacles, eliminations or reversals, a payoff. Example: "The most boring version of you is the one who wins" (four versions of you climb the same tower). A film without a visual story gets rewritten before the voice is made.
- Tone: PROVOCATIVE and aggressive. Call the viewer out ("You're not lazy. You're...", "Your brain is lying to you..."), challenge excuses, no soft motivation. Only cite studies that really exist and still hold up (check with a web search; no Zeigarnik memory claim, it failed to replicate); when unsure, use a story or metaphor instead.
- HOOK (line 1, under 2.5 s, under 12 words): a confrontational or shocking claim aimed at the viewer that opens a loop. Line 2 teases the proof ("A Harvard psychologist proved it... with a guitar.") so viewers stay for the payoff. Then keep one open question alive until near the end, with a twist or punch every 3–4 s.
- Every script includes ONE sentence explaining MARK II, placed just before the ending, for example: "MARK II turns your goals into daily missions, with XP and levels, so today's you actually shows up." (vary the wording, keep the idea: goals → daily missions → XP → levels).
- Then one provocative closer ("Make it easy... or keep scrolling your life away."), then the final line.
- The last line is always exactly: `That's why I built... MARK II.` (on the giant phone showing the app). Never say "link in bio" or any CTA; mention the app only in that last line.
- Line 1 = hook. It must make sense with the sound off.

## 2b. Video 2: the "F-bomb lock-in" speech (English)
- Pick one top-viewed direct "you" speech from the Monid results of step 1 (comeback, wasted time, people passing you, discipline) and get its transcript. Reuse ONLY its structure (the order of its beats) and its energy. Every sentence must be newly written: never copy or translate its lines or its payoff line.
- Example of the target (2026-12-11-comeback): "Your comeback has to be so fucking brutal they won't recognize you. Enough. You've burned enough years warming up. Meanwhile, people with half your talent... lapped you. [...] Make this year so fucking good... the bad ones become your origin story."
- Exactly 2 "fucking": one in the hook (line 1), one in the closer just before the final line. No other swearing, and never aimed at a group of people. Write "FUCKING" uncensored in captions/cover only where the voice says it.
- 9–11 lines, ~95–110 words, ~40–45 s, short imperative lines. Same rules as step 2 otherwise: hook under 12 words, ONE MARK II sentence (goals → daily missions → XP → levels) just before the closer, last line exactly `That's why I built... MARK II.` (on the giant phone showing the app), no CTA.
- Same stick-film style as video 1. Voice: mostly `[intense]`, `[shouting]`, `[whispers]` contrasts.

## 3. Voice (since 2026-12-22: generated by the render workflow, no connector needed)
- Don't call the ElevenLabs connector. Put the voice request in the job instead: `"tts": {"text": "<text>", "voice_id": "QAmlwgbPtjxpk7u98Qs9", "model_id": "eleven_v4"}` and leave out `audio_url`. The `render` workflow makes exactly ONE text-to-speech call with the `ELEVENLABS_API_KEY` repository secret, keeps the mp3 in `voices/<id>.mp3` (a re-render reuses it and never pays twice), and writes `elevenlabs_credits_left` into `status/<id>.json`.
- ACTING (Malcom asked for it): direct every beat, never one single tone for the whole text. Put an audio tag before almost every sentence, matched to the action on screen: `[confident] [smirking] [excited] [shouting] [deadpan] [sighs] [sarcastic] [mocking] [laughs] [calm] [whispers] [exhausted] [determined] [in awe] [proud]`. Use `!`, CAPS on shouted words and `...` for drama. Model: `jobs/2026-12-22-boring-you-v2.json`.
- Push the job with `"stage": "voice"` first: the workflow writes `voices/<id>.mp3`, `voices/<id>.words.json` and the status (~3 min).
- Cost: about 1 credit per character of text (~700–900 per video with the tags). Read `elevenlabs_credits_left` from the most recent `status/*.json` that has it; if what's left can't cover all of today's texts, make only what fits (video 1 first) and say so.
- If the status error says the `ELEVENLABS_API_KEY` secret is missing or ElevenLabs refused the key, stop the voice step and report it in French (Malcom adds the key himself in GitHub > Settings > Secrets and variables > Actions; never ask for it).

## 4. Film (stick-figure animation, approved 2026-12-22)
- Create `motion/videos/<id>/`: `scene.js`, `sfx.py` (uses `sfxlib.py`), `film.json` ({gap, keep, tail, cover_at}). Use `stick.js`; write a NEW world, new characters, gags and props for every film. Never reuse a set, and never copy the reference accounts' sets.
- Charter: yellow neon stick figure as the hero, dark navy, light cones, bokeh, small lead-in + BIG glowing caption at the top (keep the action below y = 520 on screen), mono labels, orange XP bar and mission cards for the MARK II sentence, giant phone with `app_strip.png` for the last line. Music: always `assets/music/track.mp3` from 10 s. No 3D product-ad look.
- Direction: one continuous world, the camera travels between places with real motion blur, something new happens every 2–3 s, figures have weight (anticipation, slips, reactions), sounds on every hit. The first frame must already show the characters.
- Run `python3 motion/tighten.py` on the voice (words.json), then check stills: `cd motion && npm ci && node render.mjs <id> --fast --scale .4 --still <times> --out <dir>` (at least 30 stills over the whole film, looked at as contact sheets). Fix: overlapping text, missing characters, feet under the ground, cropped labels, unreadable cards. Repeat until clean.
- Then set the job to `"stage": "film"`, bump `rev`, add `caption` (1 punchy line + emoji, a blank line, 5 hashtags) and push. The workflow runs `motion/build.py` and attaches the mp4 and cover to the release; `git pull` until `status/<id>.json` has `"stage": "film"` (~10 min). If `ok` is false, read the error, fix, bump `rev`, push again.
- Download-free check: look at the stills again with `cover_at`; the status `video_url` is what gets scheduled.
- Fallback if a film cannot be finished 20 min before its slot: move the slot by up to 2 h rather than publish something unfinished. The old `engine/` presets are no longer used.

## 5. Schedule (Buffer MCP; since 2026-12-22)
Publishing now goes through **Buffer** (organization "My organization" `6b2a3ae9700e8107b89ce3d3`). Video 1 (regular) goes at 12:30, video 2 (F-bomb lock-in) at 18:30 (Europe/Paris, same day).
- Channels: Instagram `mark2_ai` = `6b2a3bba01be4a856cae1c40`, TikTok `getmark2.app` = `6b2a3c4101be4a856cae273c`, YouTube `Mark II ™` = `6b2a3c8001be4a856cae2e72`.
- First check `list_posts` (dueAt = that day, status scheduled/sent) AND Metricool `getScheduledPosts` for the day: if a slot is already taken, skip making the video for that slot and say so.
- `upload_asset` with `url` = the release `video_url` (one upload per video, reuse the asset id on the 3 channels).
- Thumbnail (Instagram, TikTok): `{"video": {"id": "<asset id>", "metadata": {"thumbnailOffset": <cover_at in ms>}}}`.
- `create_post` once per channel, `schedulingType: "automatic"`, `mode: "customScheduled"`, `dueAt: "YYYY-MM-DDT12:30:00+01:00"`, `text` = caption, `assets: [{"video": {"id": "<asset id>"}}]`, and metadata:
  - Instagram: `{"instagram": {"type": "reel", "shouldShareToFeed": true, "isAiGenerated": true}}`
  - TikTok: `{"tiktok": {"title": "<short title>", "isAiGenerated": true}}`
  - YouTube: `{"youtube": {"type": "short", "title": "<Title Case title> #shorts", "categoryId": "27", "privacy": "public", "madeForKids": false}}`
- **Buffer allows only 1 YouTube post per day** on this account. Put video 1 on YouTube through Buffer; for video 2, schedule YouTube only through Metricool (blogId `8735876`, `providers: [{"network": "youtube"}]`, only `youtubeData`, format below).
- Buffer free plan: max 10 scheduled posts at a time.

### Metricool (YouTube fallback only) — `createScheduledPost` with blogId `8735876`, `info` (JSON string):
```
{"autoPublish": true, "draft": false, "descendants": [], "firstCommentText": "", "hasNotReadNotes": false,
 "media": ["<video_url>"], "videoThumbnailUrl": "<cover_url>", "mediaAltText": [], "shortener": false,
 "providers": [{"network": "instagram"}, {"network": "tiktok"}, {"network": "youtube"}],
 "publicationDate": {"dateTime": "YYYY-MM-DDT12:30:00", "timezone": "Europe/Paris"},
 "text": "<caption>",
 "instagramData": {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": true},
 "tiktokData": {"title": "<short title>", "privacyOption": "PUBLIC_TO_EVERYONE", "disableComment": false, "disableDuet": false, "disableStitch": false, "isAigc": true, "autoAddMusic": false},
 "youtubeData": {"title": "<Title Case title> #shorts", "type": "short", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": false, "tags": [...], "category": "EDUCATION"}}
```
- The TikTok title is required.
- If a slot time has already passed, use the next free hour.
- If the thumbnail is rejected, retry without it.

## 6. Finish
- In `status/<id>.json`, set `"published": true`, add the Buffer post ids (`buffer_post_ids`) and any Metricool post id, then commit.
- Final message (in French, short): the titles, their times, credits left.
