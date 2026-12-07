# MAGI 2 Prompt Templates (Multi-Shot, Native Audio & Image-to-Video)

A curated, practical reference of tested prompt templates for **Sand.ai's MAGI 2 (480B MoE)** video generation model — covering multi-shot cuts, native audio & lip sync, negative-prompt workarounds, and image-to-video motion cues.

- **Web Playground & Specs:** [Try MAGI-2 (trymagi2.com)](https://trymagi2.com/)
- **Full Prompt Guide:** [MAGI 2 Prompt Guide](https://trymagi2.com/prompt-guide)
- **Audio & No-Sound Fixes:** [MAGI 2 With Audio Guide](https://trymagi2.com/audio)
- **Curated Examples:** [MAGI 2 Video Examples](https://trymagi2.com/examples)
- **Local Hardware & ComfyUI:** [MAGI 2 System Requirements](https://trymagi2.com/system-requirements)

---

## Quick Specs (MAGI 2 Flagship vs. Preview)

| Model | Parameters | Max Clip | Native Audio | Open Weights |
|---|---|---|---|---|
| **MAGI 2 (Flagship)** | 480B MoE (~28B active) | 4–30s @ 1080p 25fps | Yes (dialogue, foley, music) | Announced (not yet released) |
| **MAGI 2 Preview** | 114B MoE (~6B active) | Up to 10s | Yes | Apache 2.0 (`sand-ai/MAGI-2-preview`) |
| **MAGI-1** | 4.5B / 24B | Short clips | No | Apache 2.0 |

---

## 1. Multi-Shot Street Sequence (Hard Cuts + Foley)

MAGI 2 accepts prompts up to 20,000 characters and handles explicit shot cuts in a single pass.

```text
Shot 1: wide shot of a tiny noodle stall in a rainy night market, steam rising from boiling pots under a glowing red neon sign.
Hard cut to Shot 2: tight close-up of the cook tossing noodles in a flaming wok, sparks lifting into the air.
Audio: steady rain on awning, loud wok sizzle, lively night-market chatter, no background music.
```

## 2. Commercial Product Macro (Texture + Crisp Sound)

```text
Slow macro dolly shot across a matte black mechanical watch resting on wet dark basalt stone as fine cool mist drifts over the sapphire glass. Soft rim lighting reveals brushed metal edges.
Audio: crisp rhythmic mechanical ticking, subtle ambient studio room tone, no music.
```

## 3. Dialogue & Lip-Sync Close-Up

Keep spoken lines concise (8–12 words per 5 seconds) and explicitly write `no background music` for cleaner speech.

```text
Medium close-up of a tired detective sitting inside a parked car at night, warm streetlight reflecting on rain-streaked glass. He glances sideways at the camera and says calmly: "We already know who took the key."
Audio: clear low male voice, rain tapping softly on the car roof, distant city hum, no background music.
```

## 4. Aerial Tracking Shot

```text
Smooth aerial tracking shot following a red vintage passenger train crossing a tall stone viaduct in misty alpine mountains at golden dawn. Steam trails backward into the valley.
Audio: soft mountain wind, rhythmic steel rail clatter, one distant train whistle echoing off the cliffs.
```

## 5. Image-to-Video Motion Template

When animating a starting keyframe (or using Omni-Reference), describe **what changes** rather than re-describing static elements already in the photo:

```text
Locked medium shot with a gentle 5-degree push-in. Evening breeze lifts the subject's hair and coat hem as they turn slowly toward the lens and smile. Warm streetlamp bokeh shifts softly in the background.
Audio: gentle evening wind, distant city traffic hum, soft footsteps on pavement.
```

See the full [MAGI 2 Image-to-Video & Omni-Reference Guide](https://trymagi2.com/image-to-video) for keyframe anchoring rules.

---

## Negative Prompt & Audio Troubleshooting Tips

- **No separate negative-prompt box needed:** Append concise exclusions at the end of your prompt (e.g., `no on-screen text, no watermarks, no sudden camera shake, no background music`).
- **Silent output (`MAGI-2 no sound`)?** Verify your browser player is unmuted, confirm you are running MAGI 2 (not MAGI-1, which has no native audio), ensure `with_audio` is enabled on your API/ComfyUI node, and always include at least one foreground sound + room tone cue.

---

## License

Prompt templates in this repository are released under MIT. Independent community resource — not affiliated with Sand.ai.
