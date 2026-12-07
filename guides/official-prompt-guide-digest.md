# MAGI 2 Prompt Guide Digest (Sourced Tips)

A condensed, source-linked summary of what Sand.ai and its launch partners publish about writing MAGI 2 prompts. Every tip names where it comes from. Tips taken from the examples in [`cases/`](../cases/README.md) are labelled **observed**, not official.

Last checked: 2026-12-07.

## Primary sources

| Short name | Publisher | Link |
|---|---|---|
| **Sand.ai guide** | Sand.ai (official) | <https://sand.ai/resource/magi-2-prompt-guide> |
| **Sand.ai skill** | Sand.ai (official, open source) | <https://github.com/SandAI-org/magi-skills> (`magi2-prompt-guide-skill`) |
| **Higgsfield blog** | Higgsfield (launch partner) | <https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work> |
| **Higgsfield help** | Higgsfield (launch partner) | <https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-magi-2> |
| **Runware docs** | Runware (API provider) | <https://runware.ai/docs/models/sandai-magi-2/guides/prompting> and sibling guide pages |
| **Shumer thread** | @mattshumer_ on X, labelled a Higgsfield partnership | <https://x.com/mattshumer_/status/2125718798603079866> |

## Structure and timing

1. **Build the prompt in this order: reference notes → overview → sequence of events → visual and sound continuity.** Overview is one or two sentences (subjects, setting, the event that changes the scene, the ending). *Source: Sand.ai guide, "Basic prompts".*
2. **Give every segment a start and end time and make the segments add up to the selected duration.** The guide's pattern is `Shot 1 | 0–3 seconds | title`, then the action. *Source: Sand.ai guide; Sand.ai skill step 5 (no gaps, no overlaps, cover zero to the finish).*
3. **If the prompt's timeline and the duration setting disagree, the content is compressed proportionally.** Match them. Writing a duration in the prompt does not set the API/UI parameter. *Source: Sand.ai guide checklist; Sand.ai skill "Before delivering".*
4. **One main action and one main camera job per shot.** *Source: Sand.ai skill step 3. Higgsfield help says the same for a whole clip: "one or two actions and one camera movement".*
5. **Use "then" and "meanwhile" to separate successive from simultaneous actions, and mark every cut you want.** *Source: Sand.ai guide, "Sequence of events".*
6. **Separate physical speed from playback speed.** Say what is moving fast, give the interval and subject of each slow-motion beat, and say when normal playback resumes. *Source: Sand.ai guide, "Pacing and playback speed"; Sand.ai skill step 5.*
7. **Cue events at exact times** ("Cut at 2.5 seconds", "fireworks go off at 18 seconds"). *Source: Sand.ai guide checklist, "Timing". Shumer gives the same advice ("down to tenths of a second") but that thread is a paid partnership; treat it as community advice.*
8. **For clips over 15 seconds, write a timed shot list.** *Source: Higgsfield blog intro.*

## Camera

9. **Say who or what carries the camera, then its position, speed and stability relative to the subject.** Examples in the guide: FPV drone, stabilizer operator tracking from the side, low-angle follow. *Source: Sand.ai guide, "Filming method"; Sand.ai skill step 4.*
10. **Choose a UGC, film or commercial feel with a concrete device**, such as "a phone camera with a wide-angle lens and natural shake". *Source: Sand.ai guide checklist, "Camera".*
11. **Plan shot sizes so the key body parts and contact points stay visible during the action.** *Source: Sand.ai guide, "Shot sizes".*

## Subjects, references and continuity

12. **For each reference say what it contributes and what may change.** Reference roles the guide lists: appearance, action, setting, composition, camera motion, style, sound. *Source: Sand.ai guide, "Reference notes"; checklist "Reference scope".*
13. **Refer to uploads by their order and label** (`@Image1`, `@Video1` in Sand.ai's playground; "Image 1", "Video 1" in Higgsfield; "Image 1" in Runware). Labels differ per provider, so check yours. *Source: Sand.ai guide tip box; Higgsfield help step 4; Runware reference-images guide.*
14. **Keep one stable name per subject across all shots**, and separate invariants (identity, clothing construction, count) from changing states (pose, location, holding hand). *Source: Sand.ai guide "Reference notes"; Sand.ai skill step 2.*
15. **Describe a returning character in exactly the same words every time, and keep them on the same side of the frame across cuts.** *Source: Higgsfield blog, continuity section.*
16. **References and Frames are separate modes; one generation uses one.** The end frame works only together with a start frame. *Source: Higgsfield help.*
17. **For image-to-video, describe what is already in the frame and the movement you want.** A prompt that describes a different scene can change the image substantially. *Source: Higgsfield help, "How do I get more accurate outputs?".*

## Sound and text

18. **Every prompt gets a sound line, and if you do not want music, say "no music".** Without a sound line the model decides, which can add music or effects. *Source: Higgsfield blog, "Give every MAGI-2 prompt a sound line".*
19. **Plan ambience, action sounds, music and voices separately, and give key cues a source, a time and a prominence.** Rank sounds loudest to quietest and tie each to the action that makes it. *Source: Sand.ai skill step 6; Higgsfield blog sound section.*
20. **Quote dialogue word for word, name the speaker, and place the line inside the shot where it is spoken.** *Source: Sand.ai guide "Format and sound"; Higgsfield blog, "Dialogue".*
21. **Keep spoken lines short: the Higgsfield blog suggests about 8–16 words for a 10–15 second clip.** Runware's own example fits three lines of 9–13 words into three 4-second slots, so treat any single words-per-second figure as a starting point, not a rule. *Source: Higgsfield blog; Runware dialogue-and-sound guide.*
22. **Put the exact wording of on-screen text in quotation marks.** *Source: Sand.ai guide checklist.*
23. **Keep a quote in its own language even if the rest of the prompt is in another.** *Source: Sand.ai skill, "Choose the mode and language". Example in this repo: [Spanish dialogue](../cases/08-audio-dialogue.md) from Runware.*

## Length, enhancement and exclusions

24. **Prompt-length limits are provider-specific.** Sand.ai's own docs say up to 20,000 characters; Runware documents 15,000. Do not present either as a universal rule. *Source: Sand.ai guide "Model parameters"; Runware prompting guide; Sand.ai skill "Before delivering".*
25. **Prompt enhancement is on by default in Sand.ai's API.** The Sand.ai guide lists it as a model parameter; one community prompt in this repo states "prompt enhance off" in its header (observed, [case](../cases/03-fantasy-surreal.md)). *Source: Sand.ai guide; observed.*
26. **Put the visible result first and keep only exclusions that protect a real constraint.** Sand.ai's published parameter list has no negative-prompt field, and the Shumer thread says "there's no negative prompt, so say what you want, not what you don't" (community advice). *Source: Sand.ai skill "Before delivering"; Sand.ai guide "Model parameters".* See also [Negative Prompts in MAGI 2](./negative-prompts.md).
27. **A simple shot can work in 60–120 words; a scene with dialogue and precise timing can need several hundred.** *Source: Higgsfield blog.*

## Patterns seen in community cases (observed, not official)

- **"Lock" paragraphs.** Several high-engagement action prompts add a short block that forbids the most likely physics mistake (for example `GROUND LOCK`, `DOWNHILL LOCK`) and a closing `Global style lock`. Examples: [cheetah chase](../cases/01-action-single-take.md), [mountain chase](../cases/01-action-single-take.md).
- **Header blocks.** `GENRE / DURATION / STYLE` headers, or `Settings: 16:9 / 1080p / 15s / audio on`, before the story. Examples: [racing final](../cases/01-action-single-take.md), [Cerberus](../cases/03-fantasy-surreal.md).
- **Identity-lock sentences** such as "Preserve her exact face, hairstyle, body proportions and clothing". Example: [The Last Train Home](../cases/05-short-film-drama.md).
- **Short prompts that still work** (365–520 characters) when each clause carries a fact: [chess dialogue](../cases/08-audio-dialogue.md), [blind swordsman](../cases/02-anime-animation.md).

## Claims we could not verify

- Shumer's advice to write prompts in Chinese because "the model follows Chinese prompts better". It is not in Sand.ai's guide, and the Sand.ai skill says to follow the user's requested language. Several of the prompts in this repo are in Chinese, but no source compares both languages.
- Any figure for "tested" or "reliable" templates that is not backed by a published comparison.

---

Back to [English README](../README.md) · [简体中文 README](../README.zh-CN.md)
