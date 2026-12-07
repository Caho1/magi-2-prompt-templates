# Contributing to MAGI 2 Prompt Templates

Thanks for contributing tested prompts and workflows for Sand.ai's **MAGI 2** video model!

## Prompt Quality Checklist

Before opening a Pull Request, please verify your template passes these guidelines:

1. **Concrete camera grammar:** Include an explicit shot scale (`wide`, `medium close-up`, `macro`, `aerial`) and movement (`locked tripod`, `slow dolly`, `gentle handheld`).
2. **Explicit audio layer:** Include an `Audio:` line specifying foreground foley/dialogue and ambient room tone (or explicitly specify `silent / room tone only`).
3. **Realistic duration pacing:** Tag whether the template is designed for `5s`, `10s`, or `15-30s`. Keep spoken dialogue under ~12 words per 5-second beat.
4. **Safe & lawful content:** No NSFW/pornographic prompts, CSAM, extreme gore, hate speech, non-consensual likeness/deepfakes, or trademark/copyright infringement.
5. **Run the CLI linter:**
   ```bash
   python3 scripts/build_prompt.py --validate-dataset
   ```

## How to Add a Template

1. Add the template entry to `data/prompts.json` using a unique kebab-case `id`. Set `category` to one of the five template files and `use_case` to one of the ten case categories in `data/cases.json` (for example `commercial-ugc`); the template is then listed at the bottom of that category page.
2. Run `python3 scripts/build_prompt.py --render-markdown` to regenerate `templates/*.md`, then `python3 scripts/build_readme.py` to refresh the READMEs and category pages.
3. Run `python3 scripts/build_prompt.py --validate-dataset` and verify zero errors.
4. Open a PR describing what visual/audio behavior your prompt highlights.

## Add a Community Case

`cases/` and `data/cases.json` hold prompts collected from public sources, as opposed to the author-written templates above. **Everything under `cases/` and both READMEs are generated** from `data/cases.json` and `data/prompts.json` by `scripts/build_readme.py`; do not edit them by hand.

1. Copy the prompt **verbatim** from a public page or post. Do not paraphrase or "improve" it; put your commentary in `highlight` (English) and `highlight_zh` (Chinese).
2. Fill `source_url` (a link that shows the prompt), `author`, `posted`, `title_en`, `title_zh`, and the settings you know (`mode`, `duration_seconds`, `aspect_ratio`). Use `null` for what the source does not state; do not guess. Pages show "来源未写 · not stated" for nulls.
3. Give the case a readable `id`: a lowercase kebab-case slug of 3–5 words from the English title, using only `a-z`, `0-9` and hyphens, at most 50 characters, unique across `data/cases.json` (for example `shrine-festival-swordswoman`; add a distinguishing word, or `-2`, on a clash). It becomes the file names `cases/<id>.md` and `previews/<id>.*`, so it should not change once published. Keep the original post in `source_platform` (`x`, `higgsfield`, `runware`, `woshipm`, `sand.ai`) and `source_post_id` (the tweet ID, or the section ID for guide pages) next to `source_url`. `--validate-cases` enforces the format and uniqueness.
4. Pick one `category` (what the video is for). Source and generation mode are tags, not categories.
5. Leave out prompts that name real brands, celebrities, or other companies' products, and anything that fails the safety rules above.
6. Add the entry to `data/cases.json`, then run:
   ```bash
   python3 scripts/build_prompt.py --validate-cases
   python3 scripts/build_readme.py          # writes README*.md, cases/README.md, cases/NN-*.md, cases/<id>.md
   python3 scripts/build_readme.py --check  # what CI runs: stale pages, preview sizes, broken relative links
   ```
7. Authors can ask for removal at any time; see [`cases/README.md`](./cases/README.md#rights-and-takedown). Remove the entry and its `previews/<id>.*` files together.

## Add a Preview

Only cases with a preview can be featured on the README front page; cases without one still appear on their category page.

1. Use a clip that the source publishes openly (the post's own video, or a video embedded in the guide page). Do not log in, use cookies, or work around access checks to get one. Keep the full video **out of git** and do not hotlink a CDN.
2. Cut a 2–3 second silent animated WebP and a JPG poster frame, named after the case `id`:
   ```bash
   # longest side 480 px, 10 fps, no audio; aim for < 500 KB (hard cap 2 MB)
   ffmpeg -ss 3 -t 3 -i clip.mp4 -an \
     -vf "fps=10,scale='if(gt(iw,ih),480,-2)':'if(gt(iw,ih),-2,480)':flags=lanczos" \
     -c:v libwebp -loop 0 -q:v 55 -compression_level 6 previews/<id>.webp
   ffmpeg -ss 4 -i clip.mp4 -frames:v 1 -an \
     -vf "scale='if(gt(iw,ih),640,-2)':'if(gt(iw,ih),-2,640)'" -q:v 6 previews/<id>.jpg
   ```
   If the WebP is over 500 KB, lower `-q:v` (e.g. 40) or the frame rate (8).
3. Add to the case in `data/cases.json`:
   ```json
   "preview": {"animated": "previews/<id>.webp", "poster": "previews/<id>.jpg", "width": 640, "height": 360, "clip_from": "<public URL of the clip or post>"}
   ```
   `width`/`height` are the poster's pixel size (`ffprobe -v error -show_entries stream=width,height -of csv=p=0 previews/<id>.jpg`); portrait clips are scaled down in card grids. Use `"preview": null` when no public clip exists. To feature a case on the front page, set `"featured": <rank>` (1 = first); featured cases must have a preview.
4. Run `python3 scripts/build_readme.py` and commit the generated files together with the preview. The whole `previews/` folder should stay under 30 MB.
