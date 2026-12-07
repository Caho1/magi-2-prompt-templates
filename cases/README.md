# Community & Official MAGI 2 Cases

57 real MAGI 2 prompts, each quoted verbatim from a public source with the author, link and (where known) generation settings. Use them as worked examples next to the author-written [templates](../templates/).

Collected 2026-12-07. Machine-readable copy: [`data/cases.json`](../data/cases.json). Browse from the CLI:

```bash
python3 scripts/build_prompt.py --list-cases
python3 scripts/build_prompt.py --list-cases --category audio-dialogue
python3 scripts/build_prompt.py --show-case x-2125373412910747712
python3 scripts/build_prompt.py --validate-cases
```

## Index

| # | Category | Cases | What you will find |
|---|---|---|---|
| 01 | [Action, Chase & Single-Take](./01-action-single-take.md) | 4 | One-take FPV chases, racing, hard physical constraints |
| 02 | [Anime, 2D & Stylized Animation](./02-anime-animation.md) | 6 | Hand-drawn, 3D-animated, mixed-media, felt and watercolor looks |
| 03 | [Fantasy & Surreal Worlds](./03-fantasy-surreal.md) | 5 | Style-switching takes, depth-map camera control, magic realism |
| 04 | [Comedy & Skits](./04-comedy-skits.md) | 6 | Physical comedy, bodycam parody, the official convenience-store example |
| 05 | [Short Film, Drama & Thriller](./05-short-film-drama.md) | 5 | Dialogue drama, horror, multi-shot narrative |
| 06 | [Commercial, UGC & Social Ads](./06-commercial-ugc.md) | 7 | Food, vehicle and product ads, vlogs, UGC unboxing |
| 07 | [Music Video & Performance](./07-music-video.md) | 2 | Music-video timing in English and Chinese |
| 08 | [Audio, Dialogue & Lip-Sync](./08-audio-dialogue.md) | 11 | Quoted lines with speaker and timing, foley-only, Spanish |
| 09 | [Image-to-Video & Keyframes](./09-image-to-video.md) | 5 | Start frame, start/end frames, style-locked continuation |
| 10 | [Reference-Driven (Omni)](./10-reference-driven.md) | 6 | Image/video/audio references with assigned roles |

## Where the prompts come from

| Source type | Cases | Notes |
|---|---|---|
| Public X posts | 30 | Each prompt was compared against the full text of the post (or reply) that carries it. Engagement was read from the X API on 2026-12-07. |
| Higgsfield prompt guide | 10 | <https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work> |
| Runware documentation | 9 | <https://runware.ai/docs/models/sandai-magi-2/guides/prompting> and sibling guide pages |
| Chinese community article (woshipm) | 7 | <https://www.woshipm.com/ai/6500961.html>. Image placeholders such as `{{Mixed 1}}` / `{{Node ...}}` in the original mark where the article attached reference images. |
| Sand.ai official guide | 1 | <https://sand.ai/resource/magi-2-prompt-guide> |

Related: [Sourced prompt-writing tips](../guides/official-prompt-guide-digest.md).

## Rights and takedown

- The repository's MIT license covers the repository's own code and documentation. **The prompts in `cases/` and `data/cases.json` remain the property of their authors**; none of the sources states a reusable license.
- They are reproduced unmodified for study and reference, with attribution and a link to the original. They are not endorsed by, or affiliated with, the authors or companies named.
- If an author wants an entry changed or removed, open an issue with the case `id` and it will be removed.
- Prompts that name real brands, celebrities or other companies' products were left out of this set.

## Adding a case

See [CONTRIBUTING.md](../CONTRIBUTING.md#add-a-community-case). A case needs the verbatim prompt, a public source link that shows it, and the author handle.
