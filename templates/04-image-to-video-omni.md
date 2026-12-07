# 04 · Image-to-Video, Keyframes & Omni-Reference

Motion-focused prompts written for first-frame animation, start/end keyframe transitions, and multi-asset character consistency.

> Total templates in this section: **5** &middot; Test live on [Try MAGI-2](https://trymagi2.com/)

---

## 1. First-Frame Portrait Turning in Evening Breeze (`i2v-portrait-breeze`)

- **Mode:** `image-to-video` &middot; **Duration:** `5s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Animating character portraits without losing face likeness

```text
Preserve the subject's exact face, outfit, and framing from the starting frame. Gentle 5-degree push-in camera. A soft evening breeze lifts stray strands of hair and the edge of her coat collar as she blinks naturally, turns subtly toward the lens, and gives a calm smile. Warm streetlamp bokeh drifts softly behind her. Audio: gentle evening wind, soft fabric rustle, faint distant city murmur, no music.
```

**Why it works:** Spends zero tokens re-describing static clothing; focuses purely on micro-motion and sound.

## 2. Static Packshot to Living Hero Loop (`i2v-product-hero-animate`)

- **Mode:** `image-to-video` &middot; **Duration:** `5s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Turning e-commerce PNG/JPG hero shots into motion banners

```text
Keep the product silhouette, proportions, and centered placement locked to the reference frame. Ultra-slow 3-degree horizontal parallax glide to the right while a soft studio highlight sweeps across the metallic surface and fine atmospheric dust motes drift gently in the background light beam. Audio: clean minimal quiet studio room tone, subtle airy shimmer.
```

**Why it works:** Micro-parallax avoids hallucinating unseen back faces of the product.

## 3. Start-to-End Keyframe Dusk Transition (`i2v-keyframe-day-to-night`)

- **Mode:** `image-to-video` &middot; **Duration:** `5-10s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Architecture visualizations, real-estate start/end frame transitions

```text
Locked tripod architectural wide shot transitioning smoothly from the golden sunset starting frame to the deep cobalt twilight ending frame. Soft clouds glide steadily overhead while warm interior apartment windows illuminate one by one and streetlamp trails brighten along the avenue below. Audio: gentle evening wind fading into calm night city hum and distant passing cars.
```

**Why it works:** Use with matched start and end keyframes captured from the same camera angle.

## 4. Fantasy Landscape Concept Art Fly-Through (`i2v-concept-art-parallax`)

- **Mode:** `image-to-video` &middot; **Duration:** `5-10s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Game pitches, concept art reels, worldbuilding

```text
Preserve the painterly brushwork and palette of the starting artwork. Slow forward aerial glide toward the cliffside citadel as waterfalls cascade in distant mist, banners ripple in high-altitude wind, and tiny birds wheel across the sunlit valley below. Audio: sweeping mountain wind, distant rushing waterfall roar, faint flapping cloth banners, subtle airy orchestral pad.
```

**Why it works:** Explicitly locking 'painterly brushwork' stops the model from morphing concept art into live-action.

## 5. Omni-Reference Character Walk & Line (`i2v-omni-character-dialogue`)

- **Mode:** `image-to-video` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `16:9`
- **Best for:** Multi-asset Omni-Reference (character sheet + location + voice)

```text
Using the provided character, jacket, and rainy alleyway reference images: medium tracking shot walking backward ahead of the character as he steps out under flickering neon awnings, pauses beside a metal doorway, and says steadily: "Stay close — the roof exit is still open." Audio: footsteps splashing on wet concrete, steady rain, neon sign electrical buzz, clear calm male voice, no background music.
```

**Why it works:** Start with 1-3 clean reference images (front face, side angle, location) rather than overloading all 20 slots.

---

Back to [English README](../README.md) · [简体中文 README](../README.zh-CN.md) · [Try MAGI-2 Playground](https://trymagi2.com/)
