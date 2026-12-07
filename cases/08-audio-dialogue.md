# 08 · Audio, Dialogue & Lip-Sync

Quoted lines with speaker and timing, foley-only clips, multilingual speech.

> Cases in this section: **11** &middot; Prompts are quoted verbatim from the linked sources; copyright stays with the original authors (see [cases/README.md](./README.md)).

---

## 1. A Character Speaks a Line in a Real Location (`higgsfield-guide-01`)

- **Mode:** `text-to-video` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
SCENE CONTEXT: one continuous handheld shot, a cold grey afternoon on a rocky black-sand North Sea beach. An old man sits by a small campfire that burns with blue flames and, chatting casually with a friend sitting off-screen, pulls a bag of marshmallows out of his backpack and suggests going to get some branches. Real, unpolished, warm and a little funny, like a quiet moment from an indie film.
CAMERA AND LENS: shot on a professional digital cinema camera with a wide anamorphic lens (about 80-degree field of view) wide open at T1.5, handheld on the operator's shoulder with no gimbal and no stabilizer. Anamorphic look: oval bokeh, the background falls into soft focus, slight curvature and softness toward the frame edges, a faint horizontal streak flare off the brightest flame, fine natural sensor grain, rich true-to-life color. The operator stands about 1.5 meters from him at seated eye level, slightly to the left of his line of sight; constant natural handheld motion: breathing sway, small drifts, a slight roll, small reframing corrections; one slow, uneven push-in from a medium shot to a medium close-up by 10.0s; no zoom, no cuts.
CHARACTER: an East Asian man of 68 with a kind face: deep wrinkles, high cheekbones, a neat grey moustache, long straight grey-white hair falling to his shoulders, thin metal-rimmed glasses. A brown knit sweater with a white shirt collar showing at the neck, an open dark navy parka, worn faded blue jeans, brown leather lace-up boots. He moves like an old man: slowly, a little stiffly, with small pauses before each movement.
LOCATION MAP: black volcanic sand with dark pebbles; the surf line runs diagonally from the left middle ground into the distance; a grey-green sea with white foam rolling in; tall dark sea rocks and cliffs in the far background on the right; a small rock outcrop at the very far left edge of the frame; a low, even grey overcast sky.
FIRST FRAME AND SPATIAL BLOCKING: medium shot. The campfire is in the right foreground (x 65% to 90%, lower third), a ring of stones around burning driftwood. The old man sits on a dark green folding camp chair in the middle ground (x 35% to 55%), body angled toward the fire, both hands resting on his knees. A second identical folding chair stands within 1 meter to his right (screen-left, x 15% to 30%) with a worn olive hiking backpack on its seat, main compartment zipped closed, its top zipper facing him. A second backpack lies on the sand beside the chairs. The friend he talks to sits just out of frame on the right, beyond the fire: his face and eyes are turned slightly to screen-right of the lens, toward that friend; he never looks into the lens.
FIRE: pale blue and cyan flames, clearly blue even in daylight, with a faint heat shimmer above them; logs crackle and a few small sparks drift away with the wind.
ACTION TIMING (every movement slow and unhurried):
0.0s to 3.6s: hands resting on his knees, he looks at his friend off-screen right, eyebrows raised, and says slowly with long pauses, with precise lip sync: "Ooooh... I have somethin'... in my backpack."
3.6s to 7.2s: he slowly turns to the backpack on the chair beside him, takes the zipper pull of the main compartment and unzips it in one long slow pull, reaches inside and slowly pulls out a crinkly clear plastic bag of white marshmallows, plain, no label.
7.2s to 10.0s: he turns back toward his friend off-screen right, holds the bag up at chest height, gives it two small shakes so the plastic crinkles, and says with a playful grin and one raised eyebrow, with precise lip sync: "Let's get some branches... huh?"
His lips stay still outside the two lines.
VOICE AND DELIVERY: an old man's low, raspy voice, slow, with long pauses; casual and private, like an old man teasing his buddy, a soft chuckle inside the long "Ooooh"; the "huh?" rises as a playful nudge. Conversational and offhand, never like a presenter or an advert.
PHYSICS: the parka and his long hair stir in the sea wind; the fire leans with the gusts; the chair fabric dips and creaks as he shifts his weight; the backpack sags open after the zipper is pulled; the marshmallow bag is light and soft, it crinkles and the marshmallows shift inside when he shakes it.
LIGHTING: natural daylight only, no added lights: the soft light of the overcast sky comes from screen-left and above; his face has gentle natural shading and the side away from the sky falls into soft shadow; the blue fire adds only a faint cyan flicker on his hands and the fire-facing side of his face; natural color, slightly underexposed, not over-graded; the grey sky stays bright but keeps its cloud detail.
AUDIO: from 0.0s. The loudest ambience layer is the surf close by: waves rushing up the black sand and pebbles with a full roar and hiss, then the rattling backwash dragging the pebbles back, one wave every 4 to 5 seconds, clearly audible through the whole shot. Under it: steady sea wind with gusts buffeting the microphone a little, the fire crackling and popping. Foley synced to every movement: rustle of the parka and the sweater, the folding chair creaking when he turns, the long slow zipper of the backpack, fabric rummaging inside, the crinkle of the plastic bag when he pulls it out and shakes it. Only the two quoted English lines. No music.
POSITIVE LOCKS: the fire always stays in the right foreground and the man always sits left of the fire, never mirrored; he never looks into the lens; the same man, glasses, clothes, chairs and backpack for the whole shot; the flames stay blue; the marshmallow bag appears only when he pulls it out of the backpack.
```

**Why it works:**  Guide says: Each spoken line is quoted and given its own time range, so lip-sync has a clear start and end. Every sound is named and tied to a movement, with “no music” stated outright.

## 2. Foley-Only Close-Up (`higgsfield-guide-02`)

- **Mode:** `text-to-video` &middot; **Duration:** `6s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
SCENE CONTEXT: a 6-second foley-only macro shot at a dark bar counter: a bartender's hands crack a clear ice block, drop the ice into a crystal glass, pour whisky and stir. Every sound comes from a visible contact.
LOOK: real close-up footage from a professional digital cinema camera, real textures, fine grain, slightly underexposed, not over-graded; no on-screen text, no labels, no logos.
LOCATION MAP: a black marble bar counter with thin white veins; on it, left to right: a small block of crystal-clear ice on a folded white linen towel (x 20% to 40%), a heavy cut-crystal rocks glass (x 48% to 62%), a plain dark-glass bottle with no label, its top cut off by the frame (x 70% to 80%); dark wooden shelves far behind, fully out of focus.
HANDS: only a bartender's hands: rolled-up white shirt cuffs, a thin silver ring on the right middle finger, short clean nails; a steel ice pick in the right hand.
CAMERA AND LENS: locked tripod at counter height about 60 cm away, 29-degree macro-capable lens at T2.8, shallow depth of field; the frame holds only the hands, the ice, the glass and the bottle neck; no movement, no zoom, no cuts.
ACTION TIMING:
0.0s to 1.6s: the ice pick taps the ice block three times; on the third tap a clear chunk splits off with a clean crack and tiny ice chips skitter onto the towel.
1.6s to 2.8s: the left hand drops the clear chunk into the crystal glass; it lands with a heavy clunk and spins once.
2.8s to 4.3s: the right hand tilts the bottle and pours a thin stream of amber whisky over the ice; the ice crackles and pops as the liquid hits it.
4.3s to 6.0s: a long silver bar spoon slides into the glass and stirs three slow circles; the ice turns and rattles softly against the crystal; one drop of condensation runs down the outside of the glass.
PHYSICS: the ice is heavy and perfectly clear; chips land only on the towel; the whisky leaves only from the bottle mouth in one continuous stream into the glass and never splashes outside it; the liquid swirls with the spoon and settles.
LIGHTING: one warm pendant lamp above and slightly behind on screen-left, never in frame: it backlights the ice so it glows and makes the whisky shine amber; a thin highlight line along the crystal edges; deep shadows everywhere else.
AUDIO: foley only, close and crisp, perfectly synced to every contact, loudest first: the three sharp taps and the crack of the ice; the heavy clunk of the ice in the crystal glass; the glug of the pour and the fizzing crackle of the ice; the delicate rattle of ice and spoon against crystal; a soft tap of the bottle set down on marble. Under it, a very quiet room tone. No speech, no music.
POSITIVE LOCKS: only hands in frame, never a face; the same glass, bottle and ice for the whole shot; no text, no labels.
```

**Why it works:**  Guide says: Each sound is tied to a visible contact with its own time range, and “no speech, no music” keeps the track to foley alone.

## 3. Ambient-Only Scene (`higgsfield-guide-03`)

- **Mode:** `text-to-video` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
SCENE CONTEXT: a 10-second ambient-only shot: an empty roadside motel pool in the desert at night; nothing happens except the place breathing.
LOOK: realistic footage on 35 mm color film: deep teal night, glowing turquoise water, soft grain, gentle halation around the lights, slightly underexposed, not over-graded; no on-screen text.
LOCATION MAP: a small kidney-shaped pool lit from underwater glows turquoise in the middle ground; white plastic lounge chairs stand in a row along its far edge, one of them tipped over; on the low stucco wall of the motel behind (screen-right) a pink neon tube shaped like a palm tree, with no letters; a row of closed room doors with small yellow porch lights; one tall palm tree black against a deep-blue starry sky on screen-left; a chain-link fence and an empty highway far beyond. No people.
CAMERA AND LENS: professional cinema camera, 40-degree lens at T2, on a slider at about 1 meter height, 8 meters from the pool; one slow, constant lateral dolly from left to right for the full 10 seconds, about 1.5 meters, revealing the tipped chair and the neon palm; no zoom, no cuts.
MOTION (the environment only): caustic light ripples dance on the pool walls and the stucco; the water surface trembles in a light breeze; the palm fronds sway; a moth circles one porch light; the neon flickers once at about 6.0s; at 8.0s the headlights of a distant truck slide along the far highway.
LIGHTING: the underwater pool light, the pink neon and the yellow porch lights only; a moonless starry sky; soft reflections on the damp concrete deck.
AUDIO: ambience of the place only, distant and layered, loudest first: a dense chorus of crickets; the electric buzz of the neon tube, crackling once with the flicker; the gentle gurgle of the pool filter; dry wind in the palm fronds; at 8.0s a far-off truck passing on the highway with a long fading rumble; a faint wind chime somewhere near the rooms. No speech, no music, no foley close to the camera.
POSITIVE LOCKS: no people; no text or letters anywhere; the pool stays turquoise; one continuous take.
```

**Why it works:**  Guide says: Timed sounds match timed visuals, like the neon crackling as it flickers, and “no foley close to the camera” keeps the whole track at a distance.

## 4. Timed Scene With Three Shots (`higgsfield-guide-09`)

- **Mode:** `text-to-video` &middot; **Duration:** `24s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
SCENE CONTEXT: a 24-second scene in three shots with hard cuts: 2 a.m. in a small late-night counter diner in a big city; a young woman who missed the last train sits at the counter, and the tired young guy at the register gives her coffee and the last slice of cheesecake. Quiet, awkward, a little funny; ordinary tired people, nothing staged, like a real moment caught on film.
FORMAT: three shots with hard cuts at exactly 8.3s and 16.3s: SHOT 1 wide (0.0s to 8.3s), SHOT 2 two-shot (8.3s to 16.3s), SHOT 3 close-up (16.3s to 24.0s). The same characters, clothes, props, positions and light in all three shots. No on-screen text, no subtitles.
LOOK: shot on 35 mm color film: warm tungsten colors, slightly faded blacks, soft natural film grain, gentle halation glow around the lamps, a little softness; natural and slightly underexposed, never glossy or over-graded.
CHARACTERS (identical in every shot):
CLERK, always on the LEFT side of the frame, behind the counter next to the cash register: a young man of about 25 with a shaggy brown mullet and a long fringe, a white sun visor, a white T-shirt over a black-and-white striped long-sleeve shirt, a plain green apron with no print or logo, baggy light-grey washed jeans; sleepy, low-energy, slouching.
CUSTOMER, always on the RIGHT side of the frame, on a stool at the counter: an East Asian woman of about 28 with a short black bob with blunt bangs pulled back loosely, thick black-rimmed glasses, a black turtleneck, an oversized light-red leather jacket, wide pleated light-red trousers, black loafers, a big slouchy black crescent shoulder bag with no logo on the stool beside her; quiet and tired, a little shy.
LOCATION MAP: a small old counter diner: a long pale laminate counter with a steel edge runs across the middle of the frame from left to right; round red vinyl stools along it; behind the counter a steel kitchen pass with a coffee machine, a small glass cake case with exactly one slice of cheesecake, stacked white cups, and an old cash register at the left end; white square-tiled walls with a few paper menu strips too blurry to read; a red vinyl booth in the near foreground on screen-right; through the glass door on the far right a dark wet street with blurred city lights. Nobody else in the diner.
LIGHTING (same in every shot): practical light only: warm tungsten downlights over the counter, a cooler fluorescent tube in the kitchen pass, the glow of the cake case; faces readable with small catchlights, soft shadows.
SHOT 1 (0.0s to 8.3s), WIDE: professional cinema camera, 40-degree lens at T2, on a tripod at seated eye level 5 meters back behind the empty red stools and the booth (out-of-focus red stool tops along the bottom edge of the frame), slowly pushing in about half a meter; clerk at x 25% to 38%, customer at x 58% to 70%.
0.0s to 3.5s: the clerk pours coffee from a glass pot into her white cup, eyes on the cup, and mumbles: "Long night, huh?"
3.5s to 8.0s: she wraps her hands around the cup, glances at him for a second, then down at her phone on the counter: "Mm, yeah... missed the last train, so."
SHOT 2 (8.3s to 16.3s), HARD CUT, TWO-SHOT: same camera, 40-degree lens at T2, 2 meters away at counter height, side-on to the counter; both from the waist up across it, clerk on the left, customer on the right; a slow handheld drift.
8.5s to 12.0s: he takes the last slice of cheesecake out of the case and pushes the plate toward her without really looking at her: "Uh, last one. It's, like... on the house, I guess."
12.0s to 16.0s: she looks at the plate, then away, unsure: "Oh. Wait, you sure? I mean... okay. Thanks."
SHOT 3 (16.3s to 24.0s), HARD CUT, CLOSE-UP on the clerk: same camera, 29-degree lens at T2, 1.5 meters away just past her right shoulder (her blurred light-red leather shoulder at the right edge of the frame); his face at x 35% to 55% under the visor, eyes down on the register; warm bokeh of the kitchen lights behind him.
16.5s to 21.0s: he presses a register key, half-smiles at the register rather than at her, and mumbles: "It's only for people who say thanks, so... yeah."
21.0s to 23.5s: she, off-screen, quietly: "...Thanks." He nods once without looking up and wipes the counter.
VOICE AND DELIVERY: ordinary tired people at 2 a.m., not actors: they speak low and a little fast, mumble, half-swallow words and trail off, with fillers like "uh", "mm", "like", "I mean"; short natural gaps, not long theatrical pauses; they rarely look each other in the eye, only brief glances, mostly looking at the cup, the plate, the phone and the register; almost no hand gestures, their hands stay busy with objects; quiet, slightly unsure, never confident, never like presenters or an advert; lip sync matches the mumbled words; lips still outside their own lines; only these five English lines.
PHYSICS: the coffee pours in a steady stream and steam rises; the cup clinks on the saucer; the plate slides with a little friction and stops in front of her; the register drawer pops open with a small bounce.
AUDIO, all layers at once from 0.0s: 1) dialogue, close and natural but soft, mumbled; 2) foley synced to every action: the coffee pouring, the glass pot back on the warmer, the cup on the saucer, the cake case door, the plate sliding on the counter, the register key and the drawer ching, the cloth wiping; 3) ambience: the hum of the fridge and the fluorescent tube, rain on the street outside, a car passing; 4) music, clearly audible as a full layer, not faint: a 1980s-style city pop song with electric piano, slap bass, soft drums and a warm synth lead playing from a small radio in the kitchen, about 92 BPM, a little room echo, only lightly lowered under the voices and continuous across the cuts.
POSITIVE LOCKS: the clerk is always on the left behind the counter and the customer always on the right; the camera never crosses the line between them; the same faces, hair, glasses, visor, clothes, cup, cheesecake and light in all three shots; the cuts land at 8.3s and 16.3s; no readable text and no logos anywhere.
```

**Why it works:**  Guide says: Exact cut times, dialogue placed inside each shot, and characters locked to one side of the frame keep the scene consistent across cuts.

## 5. A shop owner speaking to camera (`runware-dialogue-00`)

- **Mode:** `text-to-video` &middot; **Duration:** `8s` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound](https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound) &middot; **Author:** Runware (docs)

```text
A vertical testimonial clip for a small business. The owner of a neighborhood bike repair shop, a man in his fifties with a short gray beard, rolled shirt sleeves and a canvas work apron, stands at his workbench with a bicycle on the repair stand behind him. He looks into the camera and says in a warm, unhurried American voice: "Most bikes that come in here just need an hour of love. Bring yours by, we'll get it rolling again." He smiles and pats the saddle. Locked-off camera at chest height, warm workshop light. Audio: his voice close and clear, a faint radio in the back room, no music, no subtitles.
```

**Why it works:** Runware guide: single speaker to camera; the voice is described ('warm, unhurried American voice') and the Audio line says 'no music, no subtitles'.

## 6. Three lines from two speakers, each in its own time slot (`runware-dialogue-01`)

- **Mode:** `text-to-video` &middot; **Duration:** `12s` &middot; **Aspect Ratio:** `not stated` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound](https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound) &middot; **Author:** Runware (docs)

```text
A short scene for an eyewear store's social ad. 0–4 s: medium shot of a woman in her thirties with a dark bob trying on round tortoiseshell glasses in front of a mirror in a bright optician's shop. She turns to the sales associate beside her and asks: "Be honest, are these too big for my face?" 4–8 s: cut to the associate, a young man in a navy sweater, who smiles and answers: "Not at all. They make your eyes the first thing you notice." 8–12 s: cut back to the woman as she looks in the mirror again and laughs: "Okay, sold." Only one person speaks at a time, and each has a distinct voice. Soft daylight, clean retail interior. Audio: their voices, quiet shop ambience, no music, no subtitles.
```

**Why it works:** Runware guide: three lines from two speakers, each in its own 4-second slot, with 'only one person speaks at a time'.

## 7. Effects only, synced to the zipper and her steps (`runware-dialogue-02`)

- **Mode:** `text-to-video` &middot; **Duration:** `not stated` &middot; **Aspect Ratio:** `not stated` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound](https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound) &middot; **Author:** Runware (docs)

```text
A woman in a red fleece unzips the door of a green dome tent at dawn on a mountain campsite, steps out onto the gravel and looks out over a misty valley. Medium-wide shot from beside the tent, steady camera. Audio: only live sound cut to the picture, the long rasp of the tent zipper, the nylon door flapping open, gravel crunching under her boots, birdsong and a distant stream. No music, no voices, no subtitles.
```

**Why it works:** Runware guide: effects-only audio synced to a zipper and footsteps, no speech.

## 8. Spanish (`runware-dialogue-04`)

- **Mode:** `text-to-video` &middot; **Duration:** `not stated` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound](https://runware.ai/docs/models/sandai-magi-2/guides/dialogue-and-sound) &middot; **Author:** Runware (docs)

```text
A vertical travel clip. A tour guide in her late twenties with a straw sun hat and a small clip-on microphone stands on a sunny rooftop terrace with the old town behind her and greets the group in front of her with a big smile. Medium shot at eye level, handheld. She says in natural, cheerful Spanish: "¡Bienvenidos! Desde aquí se ve toda la ciudad vieja." Audio: her voice clear, light wind, distant city sounds, no music, no subtitles.
```

**Why it works:** Runware guide: the same dialogue pattern in Spanish.

## 9. Two chess players and a familiar trap (`x-2125722448368951719`)

- **Mode:** `text-to-video` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `en`
- **Source:** [https://x.com/HelmyPad/status/2125722448368951719](https://x.com/HelmyPad/status/2125722448368951719) &middot; **Author:** @HelmyPad &middot; **Posted:** 2026-11-26
- **Engagement (checked 2026-12-07):** 16 likes, 0 bookmarks, 326 impressions
- **Prompt posted at:** https://x.com/HelmyPad/status/2125792389109551344

```text
Two elderly friends play chess on a stone table in a sunny park. One moves a knight with a confident tap. The other looks up and says, "You always do that." The first smiles and replies, "And you always fall for it." Leaves move in the background. Natural afternoon light, 50mm. Audio: the piece tapping wood, birds, distant kids playing, the two lines of dialogue.
```

**Why it works:** The smallest dialogue example (365 characters): two quoted lines, one Audio line, a lens hint.

## 10. Actor monologue comparison in a therapist office (`x-2126620061158834414`)

- **Mode:** `text-to-video` &middot; **Duration:** `4s` &middot; **Aspect Ratio:** `not stated` &middot; **Language:** `en`
- **Source:** [https://x.com/gillesguerraz/status/2126620061158834414](https://x.com/gillesguerraz/status/2126620061158834414) &middot; **Author:** @gillesguerraz &middot; **Posted:** 2026-11-28
- **Engagement (checked 2026-12-07):** 48 likes, 22 bookmarks, 2,442 impressions

```text
Static close-up, locked-off camera, shallow depth of field. Quiet therapist's office, soft window light. One continuous take, no cuts.

0–4s: He stares at the floor, exhausted, long breath out. Quiet, flat, worn out: "I can't do this anymore."
4–7s: Silence. He swallows, eyes slowly drift up toward someone off-screen.
7–12s: Faint nostalgic half-smile, soft and slow: "Back then... one gift. One child. That was it."
12–14s: The smile fades. Pause.
14–19s: Jaw tightens, bitter, voice rising slightly: "Now? Fifty. Sixty. For one kid. They don't even have time to open them all."
19–22s: He looks away, eyes glistening, lips trembling, trying to hold it together.
22–26s: Voice cracking, barely a whisper: "Some go straight in the bin. Unopened."
26–30s: Long pause. Then, breaking: "My gifts... in the bin." He presses his lips together, holding back tears, eyes closed.

Audio: only his voice, intimate and close-miked, shaky breathing, a sniff near the end, room tone, distant clock ticking. No music.
Performance: understated and restrained, tiredness turning into bitterness, then quietly breaking. Subtle micro-expressions, tears welling but not falling, no exaggerated gestures.
```

**Why it works:** One continuous static take split into 0-4 s, 4-7 s, 7-12 s beats with five quoted lines; acting direction (flat, worn-out, silence) sits next to each line.

## 11. 父亲接到噩耗的电话（15s，英语对白，35mm 胶片） (`woshipm-father-phone-call-15s`)

- **Mode:** `text-to-video` &middot; **Duration:** `15s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `zh`
- **Source:** [https://www.woshipm.com/ai/6500961.html](https://www.woshipm.com/ai/6500961.html) &middot; **Author:** 阿真Irene (人人都是产品经理) &middot; **Posted:** 2026-11-27

```text
15.0秒，16:9横画幅，英语对白。午后，一位父亲在家中接到儿子战友的电话。开场时他心情轻松，以为儿子终于有消息了。观众先从背后看到他等电话时的小动作，再从正面亲眼看见他的神情怎样被一句话改变。
【影像风格】
写实真人剧情片，带有35毫米彩色胶片的细颗粒。厨房窗外是明亮的日光，从人物左后方照进来，在他花白的发丝、耳廓和浅蓝色棉布外套的肩线上勾出一道接近奶白色的亮边。转到正面后，脸比窗外暗一层，额头和鼻梁有暖光，眼窝保留柔和的深色阴影，虹膜里有很小的反光。肤色自然偏暖，能看清眼下的细纹、微红的眼睑和略干的嘴唇。背景用褪色的米白、灰褐和暗橄榄色，近景里仍能辨出厨房的门框。随着消息传来，取景从宽松的背面中景收紧到几乎被脸占满的正面特写。悲伤发生在同一束日光下，曝光与色温保持稳定。
【人物与空间】
父亲约六十岁，短灰发，浅蓝色外套敞开，里面是米白色翻领衫。他坐在木桌前，黑色座机摆在左前方，左手伸出一掌便能够到听筒。桌子右侧留有支肘的空间。接电话全程使用左手和左耳。右手开场轻敲桌面，铃响后停下，直到结尾才抬起捂头。
【镜头与时间】
[00.0–03.0秒｜背面中景，连续绕到正面]
从父亲正后方开场，画面下方能看见他的右手食指和中指轮流轻敲木桌。他靠着椅背，肩膀松弛，嘴里轻轻哼着两三个音。摄影机随这个节拍从他右侧平顺绕行，经过右侧脸，再到正面略偏右的位置。经过侧脸时，第一次看见他嘴角带笑。第2.5秒，摄影机抵达正面，此时听筒仍完整扣在座机上。第2.6秒，电话铃响。他的右手立刻停在桌面，哼声也停了，眼睛先看向左前方的电话，上身随即坐直。
[03.0–05.4秒｜切正面中近景，看完整个接听动作]
父亲左手伸向座机，手指握稳听筒中段，提起听筒，电话铃随摘机停止。左手沿身体左侧把听筒送到左耳，螺旋线跟着提起，右手仍贴着桌面。第4.1秒，听筒贴稳，他略微前倾，眼睛亮起来，吸气比平时快一点，带着藏不住的期待问：“Is Tom there?” “Tom”说得稍快，“there”轻轻上扬。问完抿住嘴唇，笑意还在，等着对方把电话交给儿子。
[05.4–09.0秒｜切正面面部特写，完整保留听到噩耗的反应]
左耳旁的黑色听筒留在画面右缘，双眼和嘴角清晰可见。第5.4秒，一个年轻男人的声音从听筒里传来：“Mr. Miller…” 父亲听见自己的姓，眉毛微微抬起，仍带着刚才的笑。对方停半拍，第6.7秒说出“Tom was”，第7.2秒在“killed”这个词上落下重音，接着说完“in action yesterday.” 父亲的表情从“killed”响起时才开始变化。原本上扬的嘴角停住，下唇慢慢松开，眼睛还望着原处。听到“yesterday”时，他下巴略微往回收，左手把听筒贴紧了一点。镜头一直留在他脸上，让观众看见他听懂这句话的过程。
[09.0–12.4秒｜同一特写停留，接住他的追问]
短短一口呼吸后，第9.5秒，父亲压低声音问：“Were you with him?” 开头的“Were you”还有气息，到“with him”明显放轻，音调向下。目光从门口落到桌沿，左手始终握着听筒。第11.4秒，战友轻声回答：“Yes, sir.” 约第12.1秒说完。父亲听完整句，嘴唇抿紧，肩膀这才塌下来。
[12.4–15.0秒｜切回正面略偏右的近景，完整看见捂头]
切回时，父亲的双手仍承接上一刻的位置。构图从头顶收到桌沿，右前臂清楚入画。右肘在桌面找到支点，右手离开桌面，随着他低头迎向掌心，第13.5秒，右掌根第一次抵住右侧额头，手指顺势覆上发际。他把额头的重量交给右掌，闭上眼睛，呼出一口发颤的气。左腕随低头的幅度轻轻转动，听筒始终贴在左耳。最后停在他一手握着仍然接通的电话、一手撑着额头的姿势。
【声音】
开场的指尖敲桌、轻哼和突然切入的铃声构成节奏。父亲的英语近而清楚，战友的英语带有电话听筒略窄的频响。战友只在电话里出声。噩耗之后保留厨房低微的环境声，结尾能听见外套袖口擦过头发和父亲那口发颤的呼吸。无配乐、旁白、字幕或战场插镜。
```

**Why it works:** Chinese prompt with English dialogue: a style block (35mm grain, light direction and colour temperature held constant), a people-and-space block, and a framing that tightens from a back view to a face close-up as the news lands.

---

Back to [Cases index](./README.md) · [English README](../README.md) · [简体中文 README](../README.zh-CN.md)
