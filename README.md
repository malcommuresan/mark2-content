# mark2-content

Automated MARK II short videos.

- `jobs/<id>.json`: one video: voice link, script lines, scene presets, captions, post caption, publish time.
- A push to `jobs/` runs the `render` workflow: it downloads the voice, times every word, renders the
  vertical video and its cover with `engine/`, and attaches both to a release named `<id>`.
- `status/<id>.json`: public links of the finished video and cover, read by the publishing task.

Scene presets: see `engine/scenes.py` (`PRESETS`).
