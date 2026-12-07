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

1. Add the template entry to `data/prompts.json` using a unique kebab-case `id`.
2. Add the matching Markdown documentation to the appropriate file inside `templates/`.
3. Run `python3 scripts/build_prompt.py --validate-dataset` and verify zero errors.
4. Open a PR describing what visual/audio behavior your prompt highlights.

## Add a Community Case

`cases/` and `data/cases.json` hold prompts collected from public sources, as opposed to the author-written templates above.

1. Copy the prompt **verbatim** from a public page or post. Do not paraphrase or "improve" it; put your commentary in the `highlight` field.
2. Fill `source_url` (a link that shows the prompt), `author`, `posted`, and the settings you know (`mode`, `duration_seconds`, `aspect_ratio`). Use `null` for what the source does not state; do not guess.
3. Leave out prompts that name real brands, celebrities, or other companies' products, and anything that fails the safety rules above.
4. Add the entry to `data/cases.json`, then run:
   ```bash
   python3 scripts/build_prompt.py --validate-cases
   python3 scripts/build_prompt.py --render-cases   # regenerates cases/*.md
   ```
5. Authors can ask for removal at any time; see [`cases/README.md`](./cases/README.md#rights-and-takedown).
