<!-- Static README sections. scripts/build_readme.py inserts each block by name; {{N_CASES}}-style placeholders are filled from data/*.json. -->

<!-- @section about -->
## Why This Repository Exists

Sand.ai's **MAGI 2** (480B MoE, ~28B active parameters) differs sharply from silent, single-shot video generators:

1. **Scriptable long prompts** (Sand.ai documents up to 20,000 characters; some providers cap lower, e.g. Runware at 15,000) that follow numbered shot lists (`Shot 1:` -> `Hard cut to Shot 2:`).
2. **Native synchronized audio** (foley, room tone, score, and lip-synced speech generated in the same pass).
3. **Omni-Reference conditioning** (start/end keyframes plus up to 20 multimodal references: 10 images, 5 videos, 5 audio clips).

Short tag-soup prompts (*"cinematic 8k masterpiece"*) waste these strengths and frequently produce drifting camera motion or silent audio tracks. This repository packages **26 tested prompt templates**, **{{N_CASES}} sourced real-world cases** (verbatim prompts with author and link), **5 practical engineering guides**, a **machine-readable JSON dataset**, and a **Python CLI prompt linter** so creators and developers can ship reliable 1080p renders faster.

> **Want to test prompts immediately without setting up GPUs or monthly subscriptions?**
> Try the hosted 5-second 1080p playground & specs hub at **[trymagi2.com](https://trymagi2.com/)** (pay-as-you-go credit packs, no subscription).

<!-- @section cli -->
## Quick Start (CLI & Dataset)

No external dependencies required (Python 3.8+ standard library only).

```bash
git clone https://github.com/Caho1/magi-2-prompt-templates.git
cd magi-2-prompt-templates

# List all 26 prompt templates by category
python3 scripts/build_prompt.py --list

# Filter by category (multi-shot, audio-dialogue, commercial, image-to-video, stylized)
python3 scripts/build_prompt.py --category audio-dialogue

# Print a copy-ready prompt by ID
python3 scripts/build_prompt.py --show multi-shot-night-market

# Browse the {{N_CASES}} real-world cases and print one
python3 scripts/build_prompt.py --list-cases --category audio-dialogue
python3 scripts/build_prompt.py --show-case x-2125373412910747712

# Lint your own prompt before spending generation credits
python3 scripts/build_prompt.py --lint "Medium close-up of a barista pouring latte art. Gentle push-in. Audio: steam hiss, ceramic clink, quiet cafe chatter, no background music."
```

The linter checks:
- **Camera scale & motion specificity** (flags missing or vague lens/movement verbs)
- **Audio layer coverage** (prevents accidental muted / near-silent outputs)
- **Dialogue pacing** (warns if quoted speech exceeds ~12 words per 5-second beat)
- **Style conflicts** (flags contradictory 2D anime vs. photorealistic lens tags)
- **Length budget** (tracks character count against MAGI 2's 20,000-character limit)

<!-- @section anatomy -->
## Anatomy of a High-Reliability MAGI 2 Prompt

Use this 4-part structure for consistent 1080p results:

```text
[Shot & Camera]  Shot scale + lens feel + explicit camera movement
[Subject & Action] Concrete visual transformation (1–2 clear beats per 5 seconds)
[Lighting & Mood] Consistent color temperature and atmosphere across cuts
[Audio & Exclusions] Foreground foley/dialogue + ambient room tone + inline constraints
```

### Example: Multi-Shot Street Food Sequence

```text
Shot 1: wide shot of a tiny noodle stall in a rainy night market, steam rising from boiling pots under a glowing red neon sign.
Hard cut to Shot 2: tight close-up of the cook tossing noodles in a flaming wok, sparks lifting into the air.
Audio: steady rain on awning, loud wok sizzle, lively night-market chatter, no background music.
Constraints: no on-screen text, no watermarks, consistent wet neon reflections across both shots.
```

<!-- @section guides -->
## Engineering Guides

- **[Prompt Guide Digest](./guides/official-prompt-guide-digest.md)** — 27 sourced tips from Sand.ai, Higgsfield and Runware, plus patterns seen in the cases.
- **[Prompt Syntax Cheat Sheet](./guides/prompt-syntax-cheat-sheet.md)** — Camera verbs, shot scales, timing stamps, and 20k-char budget patterns.
- **[Negative Prompts in MAGI 2](./guides/negative-prompts.md)** — How to replace tag dumps with inline exclusions for clean hands, text, and dialogue.
- **[Audio & No-Sound Troubleshooting](./guides/audio-troubleshooting.md)** — 5-step checklist when clips render silent or dialogue sounds muddy.
- **[Local Hardware & ComfyUI Matrix](./guides/local-hardware-comfyui.md)** — Exact VRAM requirements for MAGI-1, MAGI 2 Preview (114B), and cloud 480B inference.

<!-- @section releases -->
## MAGI Release Comparison (Avoid Downloading the Wrong Checkpoint)

| Release | Parameters | Clip Length | Native Audio | Open Weights | Typical Hardware / Access |
|---|---|---|---|---|---|
| **MAGI 2 (Flagship)** | 480B MoE (~28B active) | 4–30s @ 1080p 25fps | Yes | Announced (not released yet) | Cloud API (~$0.08/s) or hosted web tools |
| **MAGI 2 Preview** | 114B MoE (~6B active) | 10s only | Yes | Apache 2.0 (`sand-ai/MAGI-2-preview`) | Official inference code: 8 NVIDIA Hopper GPUs, ~307 GB checkpoints. Single-GPU / ComfyUI setups are community claims we could not verify |
| **MAGI-1** | 4.5B / 24B | Short clips | **No** | Apache 2.0 | Consumer / workstation GPUs |

<!-- @section sources -->
## Official Sources

- **Sand.ai prompt guide:** <https://sand.ai/resource/magi-2-prompt-guide> · **Skill:** <https://github.com/SandAI-org/magi-skills>
- **Higgsfield:** [10 prompts and settings that work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) · [How do I use MAGI-2?](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-magi-2)
- **Runware:** <https://runware.ai/docs/models/sandai-magi-2/guides/prompting>
- **Preview weights & code:** <https://huggingface.co/sand-ai/MAGI-2-preview>

## Companion Guides & Live Tools

- **Live Web Generator & Specs:** [Try MAGI-2 (`trymagi2.com`)](https://trymagi2.com/)
- **Interactive Prompt Guide:** [MAGI 2 Prompt Guide](https://trymagi2.com/prompt-guide)
- **Video Examples Breakdown:** [MAGI 2 Video Examples](https://trymagi2.com/examples)
- **Image-to-Video & Keyframes:** [MAGI 2 Image to Video Guide](https://trymagi2.com/image-to-video)
- **Native Sound & Lip Sync:** [MAGI 2 With Audio & No-Sound Fix](https://trymagi2.com/audio)
- **Cost Comparisons:** [Higgsfield MAGI 2 vs Pay-As-You-Go](https://trymagi2.com/higgsfield) · [MAGI 2 API Pricing](https://trymagi2.com/api-pricing) · [System Requirements](https://trymagi2.com/system-requirements)
