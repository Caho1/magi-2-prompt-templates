# 02 · Native Audio, Foley & Lip-Sync Dialogue

Sound-first prompts combining clear spoken lines (8-12 words per 5s), tactile foley, and controlled ambient room tone.

> Total templates in this section: **5** &middot; Test live on [Try MAGI-2](https://trymagi2.com/)

---

## 1. Rainy Car Detective Dialogue (Lip Sync) (`audio-detective-car`)

- **Mode:** `text-to-video` &middot; **Duration:** `5s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Lip-sync testing, dramatic talking-head teasers

```text
Medium close-up of a tired detective sitting inside a parked sedan at night, warm amber streetlight refracting across rain-streaked glass. Subtle handheld camera steadiness. He glances sideways toward the lens and says calmly: "We already know who took the key." Audio: clear low male voice, soft rain pattering on the car roof, faint distant city hum, no background music. Constraints: no subtitles, no on-screen text.
```

**Why it works:** 7 spoken words fit comfortably inside 5 seconds with crisp lip synchronization.

## 2. Creator Studio Direct-to-Camera Hook (`audio-podcast-studio`)

- **Mode:** `text-to-video` &middot; **Duration:** `5s` &middot; **Aspect Ratio:** `9:16`
- **Best for:** Social UGC hooks, clean studio voice clarity

```text
Locked medium close-up of a friendly tech founder seated in a dark acoustically treated studio with soft lime rim light and a broadcast microphone just below frame. She leans forward slightly and says clearly: "Three settings make your AI video audio ten times cleaner." Audio: crisp close-mic female studio voice, clean dry room tone, zero echo, no background music. Constraints: no captions, no on-screen graphics.
```

**Why it works:** Locked tripod framing keeps facial landmarks rock-solid for mouth articulation.

## 3. Kyoto Tea House Foley (ASMR) (`audio-ceramic-tea-asmr`)

- **Mode:** `text-to-video` &middot; **Duration:** `5s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Tactile foley showcase, ambient sound design

```text
Static macro close-up on a dark tatami table bathed in soft diffused daylight. A hand lifts a black cast-iron kettle and pours steaming green tea steadily into a handmade stoneware cup, then sets the kettle gently onto a woven coaster. Audio: crisp trickling liquid filling ceramic as pitch rises, soft metallic lid rattle, subtle bamboo rustle outside, no music.
```

**Why it works:** Pure foley prompt; explicitly describing the rising pitch of liquid pouring guides MAGI 2's acoustic tokens.

## 4. Live Street Musician Acoustic Sync (`audio-jazz-trumpet-alley`)

- **Mode:** `text-to-video` &middot; **Duration:** `5-10s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Musical instrument gesture-to-sound alignment

```text
Medium shot with a slow lateral dolly around a street saxophonist playing under a warm brick archway at dusk, golden tungsten streetlamp glowing behind brass reflections. His fingers move deliberately across the keys as he exhales a slow, smoky melodic phrase. Audio: warm resonant solo tenor saxophone echoing softly off brick walls, faint footsteps and distant evening traffic.
```

**Why it works:** Anchoring a single solo instrument yields much cleaner timing than requesting a full orchestra.

## 5. Quiet Library Whisper Exchange (`audio-library-whisper`)

- **Mode:** `text-to-video` &middot; **Duration:** `5s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Subtle vocal dynamics and room-tone realism

```text
Medium close-up of a young researcher seated beside a green banker's lamp in a hushed historic library, gently turning a thick archival page before looking up and whispering: "Look at the margin note on page twelve." Audio: soft intimate whispered female voice, crisp dry paper page turn, faint ticking wall clock in a large quiet hall, no background music.
```

**Why it works:** Specifying vocal delivery ('soft intimate whispered') steers timbre accurately.

---

Back to [English README](../README.md) · [简体中文 README](../README.zh-CN.md) · [Try MAGI-2 Playground](https://trymagi2.com/)
