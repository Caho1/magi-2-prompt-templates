# Negative Prompts & Inline Constraints in MAGI 2

Unlike older image/video diffusion interfaces that require a separate `negative_prompt` field, **MAGI 2** interprets constraints directly inside the main prompt text.

## What Fails vs. What Works

- **Avoid legacy tag dumps:** `ugly, deformed, lowres, worst quality, extra fingers, bad anatomy, blurry` — long negative word lists often confuse multimodal transformers and dilute visual intent.
- **Use concise, concrete inline exclusions** at the end of your prompt:

### Visual Cleanliness
```text
Constraints: no on-screen text, no subtitles, no watermarks, no sudden camera shake, steady natural hand proportions.
```

### Clean Dialogue & Sound Separation
```text
Audio: clear natural female voice, soft rain on window glass, no background music, no voiceover narration.
```

### Style Lock (Preventing Realism/Anime Drift)
Never mix conflicting medium descriptors in the same prompt:
- **Good (2D Anime):** `Hand-drawn 2D cel-shaded anime style, crisp ink linework, flat painted shadows, no 3D CGI shading, no photorealistic skin texture.`
- **Good (Photorealistic):** `Shot on 35mm cinema lens, natural film grain, realistic skin pores, practical warm lighting, no cartoon shading.`

---

More tested templates: [MAGI 2 Prompt Guide](https://trymagi2.com/prompt-guide) · [Video Examples](https://trymagi2.com/examples)
