# Daily run: 2 MARK II videos

Each daily run makes 2 new videos and schedules them in Metricool. Follow every step; don't ask the user anything (nobody is watching). If a step fails, retry once, then finish what you can and report clearly.

## 0. Setup
- add_repo malcommuresan/mark2-content with access "push", clone it, work inside it.
- Commit with `git -c push.negotiate=true push -q origin main` (end commit messages with the attribution lines the session gives you).
- Read this file, `engine/scenes.py` (PRESETS and their params) and the 3 most recent `jobs/*.json` (as format examples, and to avoid repeating topics).

## 1. Inspiration (free)
- Monid: run `/free/tiktok/videos` (provider sft, body `{"handle": "...", "limit": 10}`, maxCost 0) on 2 of these handles (rotate by day): tothesummit1, humainement.smart, traitriche, whatopia4, cluberich.
- Pick the 1–2 top-viewed videos and get `/free/tiktok/transcript` (body `{"video": "<video url>"}`; 404 means the video has no speech, so pick another) to study the mechanic: confrontational or counter-intuitive hook, a real study, story or number, a metaphor, 30–40 s.
- cluberich mechanic (11.9M, 340K and 294K views): a direct "bro" speech to the viewer, about 60–70 s, short punchy imperative lines ("Make the call. Start the business. Hit the gym."), "nobody's coming to save you", time running out, "one morning you wake up and 10 years are gone". Good for 1 of the 2 daily videos (a longer, rhythmic 'lock in' speech).
- NEVER copy or translate their scripts: only reuse the mechanic. Topics: discipline, procrastination, habits, dopamine, focus, self-image, consistency.
- Check `jobs/` so no topic, study or metaphor is reused.

## 2. Scripts (English)
- Each script is 9–12 lines, ~75–95 words, 30–40 s once spoken.
- Tone: PROVOCATIVE and aggressive. Call the viewer out ("You're not lazy. You're...", "Your brain is lying to you..."), challenge excuses, no soft motivation. Only cite studies that really exist; when unsure, use a story or metaphor instead.
- HOOK (line 1, under 2.5 s, under 12 words): a confrontational or shocking claim aimed at the viewer that opens a loop. Line 2 teases the proof ("A Harvard psychologist proved it... with a guitar.") so viewers stay for the payoff. Then keep one open question alive until near the end, with a twist or punch every 3–4 s.
- Every script includes ONE sentence explaining MARK II, placed just before the ending, for example: "MARK II turns your goals into daily missions, with XP and levels, so today's you actually shows up." (vary the wording, keep the idea: goals → daily missions → XP → levels).
- Then one provocative closer ("Make it easy... or keep scrolling your life away."), then the final line.
- The last line is always exactly: `That's why I built... MARK II.` (scene `phone_app`). Never say "link in bio" or any CTA; mention the app only in that last line.
- Each line gets a `scene` from PRESETS (or `"black"` for a black screen with word-by-word subtitles; use `hot` for red words) and a `caption` {pre, big, post, big_at, color}. Use 1–2 black lines right after the hook.
- Line 1 = hook. It must make sense with the sound off.

## 3. Voice (ElevenLabs MCP)
- `creative_generate_speech`: model `eleven_v4`, voice_id `QAmlwgbPtjxpk7u98Qs9` (Adam - Compelling), generations_count 1, flow_id `vqtDh9bXAbi8HG8zlhdx`.
- Text = the lines joined with spaces, starting with an audio tag like `[serious]` or `[intense]`; add `[pause]` or `...` for drama.
- Exactly ONE generation per script, never a retry call (it costs credits again). Then call `creative_get_generations` to get the `preview_url`. It expires after ~2 h, so render right away.
- Budget: ~300 credits per video. Check `account_get_usage` first. If fewer than 700 credits are left, make only what fits and say so.

## 4. Render (GitHub Actions)
- Write `jobs/<YYYY-MM-DD>-<slug>.json` with: id, language "en", rev 1, audio_url (preview_url), `"music": "assets/music/track.mp3"` and `"music_offset": 10.0` (ALWAYS: the user's own background track, the drop lands ~1.5 s in; never use another music), lines, caption (1 punchy line + emoji, a blank line, then 5 hashtags), cover.title (3 short rows, the last one is the payoff).
- Smoke test before pushing: in `engine/`, call `scenes.PRESETS[scene](neon.Frame(), u, 3.0, params)` for each non-black line.
- Push both jobs in one commit. The `render` workflow takes ~4–6 min.
- Then `git pull` every minute until `status/<id>.json` exists (up to 20 min).
  - If `ok` is false: read the error, fix the job or the engine, bump `rev` and push again.

## 5. Schedule (Metricool MCP)
`createScheduledPost` with blogId `8735876`. Video 1 goes at 12:30, video 2 at 18:30 (Europe/Paris, same day). `info` (JSON string):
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
- In `status/<id>.json`, set `"published": true`, add the Metricool post id, then commit.
- Final message (in French, short): the 2 titles, their times, credits left.
