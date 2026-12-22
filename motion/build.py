"""Build one stick film: tighten the voice, make the sounds, render the frames, mix, cover.
usage: python motion/build.py <id> <out.mp4> <cover.jpg> [parallel parts]
Needs voices/<id>.mp3 + voices/<id>.words.json and motion/videos/<id>/{scene.js, sfx.py, film.json}
film.json: {"gap": .24, "keep": {"39": .85}, "tail": 1.1, "cover_at": 4.6}"""
import json, os, subprocess, sys, tempfile
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(R)
def run(*c, **k): subprocess.run([str(x) for x in c], check=True, **k)
def main():
    vid, out, cover = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else os.cpu_count() or 2; D = f'{R}/videos/{vid}'; F = json.load(open(f'{D}/film.json')); T = tempfile.mkdtemp(); out, cover = os.path.abspath(out), os.path.abspath(cover)
    run(sys.executable, f'{R}/tighten.py', f'{ROOT}/voices/{vid}.mp3', f'{ROOT}/voices/{vid}.words.json', f'{D}/voice.wav', f'{D}/words.json', F.get('gap', .24), *([','.join(f'{a}:{b}' for a, b in F['keep'].items())] if F.get('keep') else []))
    vo = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{D}/voice.wav'], capture_output=True, text=True, check=True).stdout); tot = round(vo + F.get('tail', 1.1), 3); frames = round(tot * 30)
    run(sys.executable, f'{D}/sfx.py', f'{T}/sfx.wav', tot)
    cuts = [round(frames * i / n) for i in range(n + 1)]; ps = [subprocess.Popen(['node', f'{R}/render.mjs', vid, '--from', str(a / 30), '--to', str(b / 30), '--out', f'{T}/p{i}.mp4']) for i, (a, b) in enumerate(zip(cuts, cuts[1:]))]
    if any([p.wait() for p in ps]): raise SystemExit('render failed')
    open(f'{T}/l.txt', 'w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(n)))
    fc = (f'[1:a]aformat=channel_layouts=stereo,apad=whole_dur={tot},loudnorm=I=-16:TP=-2:LRA=11,aresample=44100,asplit=2[v1][v2];[2:a]aresample=44100,aformat=channel_layouts=stereo,atrim=duration={tot},asetpts=PTS-STARTPTS,loudnorm=I=-25:TP=-6:LRA=11,aresample=44100,afade=t=in:d=0.3,afade=t=out:st={tot-1.5}:d=1.5[m0];'
          '[m0][v1]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=300[m];[3:a]volume=.5[f];[v2][m][f]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]')
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', f'{T}/l.txt', '-i', f'{D}/voice.wav', '-stream_loop', -1, '-ss', 10, '-i', f'{ROOT}/assets/music/track.mp3', '-i', f'{T}/sfx.wav', '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 20, '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', tot, out)
    run('ffmpeg', '-v', 'error', '-y', '-ss', F.get('cover_at', 1.5), '-i', out, '-frames:v', 1, '-q:v', 2, cover); print('done', out, tot)
main()
