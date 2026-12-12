"""GitHub Actions entry point: render every job in jobs/ that has no video yet.

For each jobs/<id>.json without status/<id>.json:
  download the voice (audio_url), transcribe it with word timings, render the video and the cover,
  attach both to a GitHub release named <id>, and write status/<id>.json with the public links.
"""
import json, os, subprocess, sys, urllib.request, glob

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

def main():
    os.makedirs('status', exist_ok=True); os.makedirs('work', exist_ok=True)
    def done(p):
        st = 'status/' + os.path.basename(p)
        return os.path.exists(st) and json.load(open(st)).get('ok')
    todo = [p for p in sorted(glob.glob('jobs/*.json')) if not done(p)]
    if not todo:
        print('nothing to render'); return
    for path in todo:
        job = json.load(open(path)); jid = job.get('id') or os.path.basename(path)[:-5]
        print('==>', jid, flush=True)
        audio = f'work/{jid}.mp3'
        try:
            urllib.request.urlretrieve(job['audio_url'], audio)
            m = job.get('music')
            if m and not os.path.exists(m):
                if not job.get('music_url'):
                    raise RuntimeError(f'music file {m} missing and no music_url')
                os.makedirs(os.path.dirname(m), exist_ok=True)
                urllib.request.urlretrieve(job['music_url'], m)
            words = transcribe(audio, job.get('language', 'en'))
            json.dump(words, open(f'work/{jid}.words.json', 'w'))
            out, cover = f'work/{jid}.mp4', f'work/{jid}.jpg'
            subprocess.run([sys.executable, 'engine/run.py', path, '--audio', audio, '--words', f'work/{jid}.words.json',
                            '--out', out, '--cover', cover], check=True)
            if subprocess.run(['gh', 'release', 'view', jid], capture_output=True).returncode == 0:
                subprocess.run(['gh', 'release', 'upload', jid, out, cover, '--clobber'], check=True)  # re-render (rev bump)
            else:
                subprocess.run(['gh', 'release', 'create', jid, out, cover, '--title', jid, '--notes', job.get('caption', '')], check=True)
            base = f'https://github.com/{REPO}/releases/download/{jid}'
            status = {'id': jid, 'ok': True, 'video_url': f'{base}/{jid}.mp4', 'cover_url': f'{base}/{jid}.jpg',
                      'caption': job.get('caption', ''), 'publish_at': job.get('publish_at'), 'published': False}
        except Exception as e:
            status = {'id': jid, 'ok': False, 'error': repr(e)[:500]}
            print('FAILED', jid, e, flush=True)
        json.dump(status, open(f'status/{jid}.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
