# MAGI 2 Audio & "No Sound" Troubleshooting

MAGI 2 generates synchronized audio natively in the same forward pass as video frames. When a render comes out muted, muddy, or off-lip-sync, walk through this 5-step checklist.

## 5-Step "MAGI-2 No Sound" Checklist

1. **Check browser autoplay mute first:** Most web players mute `<video>` previews until clicked. Unmute the player or download the MP4 locally and inspect the audio stream (`ffprobe clip.mp4`).
2. **Confirm you are running MAGI 2 (not MAGI-1):** **MAGI-1** (4.5B / 24B open weights) is silent-only and has **no native audio**. Native sound exists only in **MAGI 2 Preview (114B)** and flagship **MAGI 2 (480B)**.
3. **Check API / ComfyUI audio toggle:** Several third-party UIs and ComfyUI graphs default `with_audio` / `audio_enabled` to `false` to save inference compute. Ensure audio is explicitly enabled.
4. **Add an explicit `Audio:` line to your prompt:** Prompts with zero sonic words frequently render near-silent ambient hiss. Always name **one foreground sound** (action foley or quoted speech) + **one background room tone**.
5. **Control speech length for lip sync:** Keep spoken dialogue to **8–12 words per 5 seconds**. Longer monologues rush mouth articulation and clip syllables.

## Three-Layer Audio Formula

```text
Audio: [Foreground dialogue or hero foley] + [Secondary physical movement sounds] + [Ambient room tone, plus "no background music" when clarity matters].
```

## Commercial Audio Note

Native audio is excellent for foley, ambience, social hooks, and timing reference. For broadcast or paid commercial ads, many editors keep the lip-sync timing from MAGI 2 and replace or master the final voice/music stems in post-production.

---

Read the full breakdown on [MAGI 2 With Audio & No-Sound Fix (`trymagi2.com/audio`)](https://trymagi2.com/audio).
