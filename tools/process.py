"""GitHub Actions entry point: render every job in jobs/ that has no video yet.

For each jobs/<id>.json without status/<id>.json:
  get the voice (voices/<id>.mp3 if already made, else audio_url, else one ElevenLabs text-to-speech call
  from job.tts with the ELEVENLABS_API_KEY secret; the mp3 is kept in voices/ so a re-render never pays twice), transcribe it with word timings, render the video and the cover,
  attach both to a GitHub release named <id>, and write status/<id>.json with the public links.
"""
import json, os, subprocess, sys, urllib.request, urllib.error, glob

REPO = os.environ.get('GITHUB_REPOSITORY', 'malcommuresan/mark2-content')

def transcribe(audio, lang):
    from faster_whisper import WhisperModel
    model = WhisperModel('small.en' if lang == 'en' else 'small', device='cpu', compute_type='int8')
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', audio, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    pcm = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    segs, _ = model.transcribe(pcm, language=lang, word_timestamps=True, vad_filter=False, beam_size=5)
    words = []
    for s in segs:
        for w in (s.words or []):
            words.append({'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)})
    return words

XI = 'https://api.elevenlabs.io/v1'

def xi_request(path, body=None):
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key:
        raise RuntimeError('ELEVENLABS_API_KEY secret is missing in the repository (Settings > Secrets and variables > Actions)')
    req = urllib.request.Request(XI + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': '*/*'},
                                 method='POST' if body is not None else 'GET')
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'ElevenLabs {e.code} on {path}: {e.read()[:300]!r}')

def credits_left():
    try:
        sub = json.loads(xi_request('/user/subscription'))
        return sub.get('character_limit', 0) - sub.get('character_count', 0)
    except Exception as e:
        print('credits check failed:', e, flush=True); return None

def voice_for(job, jid, audio):
    """Get the voice: reuse voices/<id>.mp3 if it exists (never pay twice), else audio_url, else ONE ElevenLabs call."""
    kept = f'voices/{jid}.mp3'
    if os.path.exists(kept):
        subprocess.run(['cp', kept, audio], check=True); return
    if job.get('audio_url'):
        urllib.request.urlretrieve(job['audio_url'], audio); return
    t = job.get('tts')
    if not t or not t.get('text'):
        raise RuntimeError('job has neither audio_url nor tts.text')
    voice = t.get('voice_id', 'QAmlwgbPtjxpk7u98Qs9')
    body = {'text': t['text'], 'model_id': t.get('model_id', 'eleven_v4')}
    data = xi_request(f'/text-to-speech/{voice}?output_format=mp3_44100_128', body)  # one take, no retry
    os.makedirs('voices', exist_ok=True)
    open(kept, 'wb').write(data)
    subprocess.run(['cp', kept, audio], check=True)

def release(job, jid, out, cover):
    if subprocess.run(['gh', 'release', 'view', jid], capture_output=True).returncode == 0:
        subprocess.run(['gh', 'release', 'upload', jid, out, cover, '--clobber'], check=True)  # re-render (rev bump)
    else:
        subprocess.run(['gh', 'release', 'create', jid, out, cover, '--title', jid, '--notes', job.get('caption', '')], check=True)

def publish(job, jid, out, cover):
    release(job, jid, out, cover); base = f'https://github.com/{REPO}/releases/download/{jid}'
    json.dump({'id': jid, 'ok': True, 'stage': 'film', 'video_url': f'{base}/{jid}.mp4', 'cover_url': f'{base}/{jid}.jpg', 'caption': job.get('caption', ''), 'elevenlabs_credits_left': credits_left(), 'published': False}, open(f'status/{jid}.json', 'w'), indent=1)

def main():
    os.makedirs('status', exist_ok=True); os.makedirs('work', exist_ok=True)
    def done(p):
        st = 'status/' + os.path.basename(p)
        if not os.path.exists(st): return False
        s = json.load(open(st))
        return s.get('ok') and not (s.get('stage') == 'voice' and json.load(open(p)).get('stage') != 'voice')
    todo = [p for p in sorted(glob.glob('jobs/*.json')) if not done(p)]
    if not todo:
        print('nothing to render'); return
    for path in todo:
        job = json.load(open(path)); jid = job.get('id') or os.path.basename(path)[:-5]
        print('==>', jid, flush=True)
        audio = f'work/{jid}.mp3'
        try:
            if job.get('stage') == 'film':  # hand-animated stick film: motion/videos/<id>/scene.js, voice already in voices/
                out, cover = f'work/{jid}.mp4', f'work/{jid}.jpg'
                subprocess.run([sys.executable, 'motion/build.py', jid, out, cover], check=True); publish(job, jid, out, cover); continue
            voice_for(job, jid, audio)
            m = job.get('music')
            if m and not os.path.exists(m):
                if not job.get('music_url'):
                    raise RuntimeError(f'music file {m} missing and no music_url')
                os.makedirs(os.path.dirname(m), exist_ok=True)
                urllib.request.urlretrieve(job['music_url'], m)
            words = transcribe(audio, job.get('language', 'en'))
            json.dump(words, open(f'work/{jid}.words.json', 'w'))
            if job.get('stage') == 'voice':  # only the voice and its word timings, the film is animated afterwards
                os.makedirs('voices', exist_ok=True); json.dump(words, open(f'voices/{jid}.words.json', 'w'))
                json.dump({'id': jid, 'ok': True, 'stage': 'voice', 'elevenlabs_credits_left': credits_left()}, open(f'status/{jid}.json', 'w'), indent=1)
                continue
            out, cover = f'work/{jid}.mp4', f'work/{jid}.jpg'
            subprocess.run([sys.executable, 'engine/run.py', path, '--audio', audio, '--words', f'work/{jid}.words.json',
                            '--out', out, '--cover', cover], check=True)
            release(job, jid, out, cover)
            base = f'https://github.com/{REPO}/releases/download/{jid}'
            status = {'id': jid, 'ok': True, 'video_url': f'{base}/{jid}.mp4', 'cover_url': f'{base}/{jid}.jpg',
                      'caption': job.get('caption', ''), 'publish_at': job.get('publish_at'), 'published': False}
            if job.get('tts') and not job.get('audio_url'):
                status['elevenlabs_credits_left'] = credits_left()
        except Exception as e:
            status = {'id': jid, 'ok': False, 'error': repr(e)[:500]}
            print('FAILED', jid, e, flush=True)
        json.dump(status, open(f'status/{jid}.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
