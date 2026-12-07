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
