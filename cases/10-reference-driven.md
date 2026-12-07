# 10 · Reference-Driven (Omni) Prompts

Prompts that assign roles to uploaded images, video and audio.

> Cases in this section: **6** &middot; Prompts are quoted verbatim from the linked sources; copyright stays with the original authors (see [cases/README.md](./README.md)).

---

## 1. Product With Image References (`higgsfield-guide-04`)

- **Mode:** `references(omni)` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
ACTIVE REFERENCES: image 1, image 2 and image 3 show the same product, the SOLARIO perfume, from three angles: image 1 straight front, image 2 front-left three-quarter, image 3 front-right three-quarter. They define the product only; reproduce it exactly: the rectangular clear glass bottle with rounded vertical edges and a thick clear base, pale amber liquid, the matte black cylindrical cap with a thin dark metal collar, the cream paper label with the serif wordmark "SOLARIO", the thin-line sun logo (a small circle with eight short rays) below it and the line "EAU DE PARFUM · 50 ML" at the bottom. The references do not set the background, the pedestal or the light: the travertine pedestal and the beige backdrop are replaced by the set below.
LABEL LOCK: whenever the label is in frame, its text and sun logo stay sharp, correctly spelled, in the same font, size and position as in the references; when it turns away it foreshortens like flat printed paper on glass and never warps, swims or changes.
SCENE CONTEXT: a 10-second gentle perfume film edited like a calm product ad: a slow hero orbit around the bottle, broken by three short macro inserts from other angles, each with one small physical movement that makes a clear sound. Soft, tender, airy mood; elegant, not dramatic. Hard cuts land on the soft pulse of the music.
SET (same in every shot): the bottle stands on a glossy dark navy acrylic surface that mirrors it in a soft, slightly blurred reflection; the surface curves up seamlessly into a backdrop with a smooth linear vertical gradient: deep navy (#0B1630) at the bottom rising to a softer dusty blue (#2C4470) at the top, even, with no banding and no horizon line. Nothing else in frame.
LIGHTING (same in every shot, gentle, not dramatic): soft studio light whose sources are never visible in frame, only their reflections: a large diffused soft light from high on screen-left wraps around the glass and lights the label evenly; a soft backlight shines through the bottle so the amber liquid glows warm and honey-colored against the blue, natural amber, not neon; a long, soft-edged shadow falls diagonally back to the right; a faint cool rim along the cap. Low contrast, soft highlights, no harsh flashes.
SHOT 1 (0.0s to 3.2s), hero orbit: professional digital cinema camera, short telephoto lens (about 30-degree field of view) at T2.8 on a motion-control orbit rig, 1.0 meter from the bottle at label height; the bottle centered, filling about 60% of the frame height, label fully readable. The first frame is the front-left three-quarter view as in image 2; the camera orbits slowly and smoothly to the right at constant radius, about 15 degrees in this shot. Sound: a soft airy whoosh tracking the camera, quiet studio room tone.
SHOT 2 (3.2s to 4.4s), HARD CUT, macro insert at the base: macro lens (about 20-degree field of view), camera at surface level 25 cm from the bottle, looking slightly up at the thick glass base and its reflection. Action: the bottle comes down the last 2 cm from above frame, placed by an unseen hand, and settles onto the glossy surface at 3.6s; its reflection meets its base and the soft shadow lands with it. Camera: a very slow push-in. Sound: one soft, solid "tock" of heavy glass touching acrylic exactly at 3.6s with a faint glassy resonance.
SHOT 3 (4.4s to 5.6s), HARD CUT, macro insert on the glass edge: macro lens (about 15-degree field of view) 10 cm from the rounded side edge of the bottle, the amber liquid filling most of the frame; the camera slides slowly upward along the edge on a slider. Action: a soft band of light glides across the glass from left to right, the edge flares softly and the liquid glows brighter as it passes, a few tiny bubbles drift up. Sound: a delicate crystalline shimmer swish synced to the passing light band, a faint liquid movement.
SHOT 4 (5.6s to 6.8s), HARD CUT, macro insert of the spray: macro lens (about 20-degree field of view), side view of the top of the bottle with the cap off for this shot only, the slim metal atomizer nozzle on screen-right, the navy backdrop behind; camera locked. Action: at 5.9s the nozzle is pressed from out of frame and a fine, soft mist bursts toward screen-left in one short puff, the tiny droplets catching the backlight and drifting slowly apart against the blue. Sound: a short, crisp "psst" of the atomizer at 5.9s with a soft airy hiss tail as the mist spreads.
SHOT 5 (6.8s to 10.0s), HARD CUT, back to the hero orbit: same camera, lens and distance as shot 1, cap back on. The first frame is the straight front view as in image 1; the camera keeps orbiting slowly and smoothly to the right at constant radius and ends on the front-right three-quarter view as in image 3 at 10.0s, with a gentle ease-out at the very end; the label sharp and readable the whole time; the highlights glide slowly across the glass edges. Sound: one long soft whoosh following the orbit, fading out toward 10.0s, and a faint clear glass ring as the light settles at 9.5s.
PHYSICS: the bottle is heavy glass; it never wobbles; its reflection and shadow stay attached to its base and shift correctly with each camera angle; the liquid surface stays level; the mist is light and drifts and thins out, it never falls like rain.
AUDIO (whole film): from 0.0s, a light background score low in the mix under the foley: soft warm electronic pads, sparse delicate electric piano notes and a muted, gentle pulse at 100 BPM; the cuts at 3.2s, 4.4s, 5.6s and 6.8s land on the pulse; calm and tender, no vocals, playing to the last frame. Every foley sound is clear and close, clearly louder than the music at its moment: the whoosh, the glass "tock", the crystal shimmer, the spray "psst", the final whoosh and glass ring. No voice.
POSITIVE LOCKS: the same SOLARIO bottle, glass, liquid level, cap and label in every shot, matching the references; the cap is off only in shot 4; the backdrop is the same smooth navy linear gradient in every shot; exactly five shots with four hard cuts; no other objects and no extra text.
```

**Why it works:** Higgsfield guide: three reference images, each given a role. Guide says: The prompt tells the model what the references control and what they don’t, and pins the orbit’s start and end to the reference angles.

## 2. Consistent Presenter From Person References (`higgsfield-guide-05`)

- **Mode:** `references(omni)` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
ACTIVE REFERENCES: @Image 1, @Image 2, @Image 3 and @Image 4 show the same presenter from different angles. Face and hairstyle: image 1 (front) and image 2 (three-quarter); outfit: image 3; overall look, build and proportions: image 4. The references set her identity only, not the location, light or camera; she stays exactly the same person for the whole clip.
SCENE CONTEXT: a 10-second vertical tip video: in a tiny sunlit kitchen the presenter cracks an egg one-handed onto a bowl of rice, shows the move once more slowly, then says one line.
LOCATION MAP: a small pale-wood kitchen counter in front of her at waist height; on it a white ceramic bowl of steaming white rice in the center (x 45% to 60%), a small open carton of brown eggs (x 70% to 80%) and a pair of wooden chopsticks; behind her a white tiled wall, a window on screen-left with morning sun and a green plant on the sill; no labels or text on anything.
FIRST FRAME AND SPATIAL BLOCKING: vertical medium shot from the chest up; she stands centered behind the counter (x 30% to 70%), shoulders square to the camera, one brown egg already in her right hand.
CAMERA: professional cinema camera, 47-degree lens at T2.8, locked tripod at chest height 1.5 meters away; no movement, no cuts.
ACTION TIMING:
0.0s to 1.5s: she raises the egg slightly so the viewer sees it, with a small knowing look into the lens.
1.5s to 3.5s: one-handed crack: she taps the egg once on the rim of the bowl, pushes her thumb into the crack and opens the shell with one hand; the yolk drops neatly onto the center of the rice; both shell halves stay in her hand.
3.5s to 6.0s: she repeats it slowly with a second egg so the viewer can follow the finger move: tap, thumb in, fingers pull the halves apart; the second yolk lands next to the first.
6.5s to 9.0s: she sets the shells down, looks into the lens and says with a small, confident smile, with precise lip sync: "One hand. Zero mess."
9.0s to 10.0s: she picks up the chopsticks and holds the pose.
VOICE AND DELIVERY: her natural voice, relaxed and friendly, conversational, never like an advert; lips still outside the line.
PHYSICS: the shell cracks cleanly and no fragments fall into the rice; the yolks are round and bright orange, the whites spread a little on the hot rice; steam rises from the bowl.
LIGHTING: soft morning sun through the window from screen-left, a warm rim on her hair and on the steam, the right side of her face in gentle shade; natural color, not over-graded.
AUDIO: her voice for the one line only; foley: the sharp tap of shell on ceramic, the crack, the soft wet drop onto rice, the shells set down on wood, the chopsticks clicking; a quiet room tone with faint birdsong through the window. No music.
POSITIVE LOCKS: the same face, hair, makeup and outfit as in the references for the whole clip; she always faces the camera; no text, no logos.
```

**Why it works:** Higgsfield guide: four reference images in a 9:16 clip. Guide says: Each reference image is given one job, and the references are limited to identity, so the kitchen and light come from the text.

## 3. Copied Camera Move With Uploaded Music (`higgsfield-guide-06`)

- **Mode:** `references(omni)` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
REFERENCES: video 1 is the reference for the camera movement only: copy its camera path, height, speed and timing: 0.0s to 5.0s a fast, low glide straight forward close above the ground; 5.0s to 10.0s a smooth rise upward while tilting down, ending high above, looking down along the path. Do not copy its road, trees, fields, light or colors. Audio 1 is the soundtrack: use the uploaded music as it is from 0.0s to the end; add no other music, no sound effects and no voices.
RHYTHM: the music is 96 BPM, one beat every 0.625 seconds (0.0s, 0.625s, 1.25s, 1.875s, 2.5s ...), with the drop at exactly 5.0s; the passing elements, the lights and the change of movement land on these beats.
NEW SCENE: a bird skimming a fast river in a rocky forest gorge in the morning, then rising above the forest.
LOCATION MAP: on the right, close to the camera and filling the right third of the frame, a steep bank of mossy boulders and overhanging branches; on the left, open and deeper: clear rushing green water with white riffles, the far bank with tall pines in thin mist; far ahead the gorge opens toward mountains.
FLIGHT TIMING:
0.0s to 5.0s: the camera skims fast about 1 meter above the water, hugging the right bank about 1 meter away, the vanishing point at about x 40%; a boulder or a branch rushes past on every beat, droplets sparkling.
5.0s: on the drop, a burst of white spray from the rapids catches a beam of sunlight as the camera swoops upward.
5.0s to 10.0s: it rises above the pine canopy while tilting down, ending high over the gorge: the river winding below in a silver line, a tall waterfall ahead and blue mountains on the horizon.
LIGHT: fresh morning sun breaking through mist in soft beams, deep greens, silver water.
CAMERA AND LENS: professional digital cinema camera look, wide lens (about 84-degree field of view), one continuous take, no cuts, no zoom; asymmetric framing, never centered or mirrored: the camera flies close to one side, the vanishing point sits off-center, and a slight bank of about 6 degrees tilts the horizon like a flying bird.
POSITIVE LOCKS: one continuous take; the path goes straight ahead without turning; nothing is mirrored; no text, no signs with letters, no logos anywhere.
```

**Why it works:** Higgsfield guide: one video reference plus one audio reference. Guide says: The video reference is limited to the camera path, and the music’s beats are written out as times, so the motion lands on the track.

## 4. A travel vlog assembled from three references (`runware-reference-24`)

- **Mode:** `references(omni)` &middot; **Duration:** `10s` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/reference-images](https://runware.ai/docs/models/sandai-magi-2/guides/reference-images) &middot; **Author:** Runware (docs)

```text
The woman in Image 1 wears the backpack in Image 2 and walks through the night market in Image 3. Keep her face, hair and outfit from Image 1, the color, buckles and shape of the backpack from Image 2, and the stalls and lanterns from Image 3. Handheld vlog camera moving backward in front of her at chest height. She looks around at the stalls, then turns to the camera and says in a bright, casual American voice: "Okay, this is where I'm eating tonight." Warm lantern light. Audio: her voice, sizzling grills, busy market chatter, no music, no subtitles.
```

**Why it works:** Runware reference-images example: each of three images gets one job (face and outfit / backpack / night-market location) and a 'keep ...' clause; a quoted line is added on top.

## 5. The routine from the video, a new person, a new place (`runware-video-36`)

- **Mode:** `references(omni)` &middot; **Duration:** `6s` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/video-and-audio-references](https://runware.ai/docs/models/sandai-magi-2/guides/video-and-audio-references) &middot; **Author:** Runware (docs)

```text
Take the routine, its timing and the full-body framing from Video 1. The person is the woman in Image 1, and the place is the rooftop court in Image 2. Keep her face, hair and outfit from Image 1. Static camera, warm sunset light. Audio: her sneakers on the court, her breathing, light wind, no music, no subtitles.
```

**Why it works:** Runware video-reference example: timing, routine and framing come from Video 1, the person from Image 1 and the place from Image 2; a few Audio words and 'no music, no subtitles'.

## 6. 参考视频复刻运镜：香水商业摄影（15s 竖屏） (`woshipm-perfume-camera-move-clone`)

- **Mode:** `references(omni): reference video + product image` &middot; **Duration:** `15s` &middot; **Aspect Ratio:** `9:16` &middot; **Language:** `zh`
- **Source:** [https://www.woshipm.com/ai/6500961.html](https://www.woshipm.com/ai/6500961.html) &middot; **Author:** 阿真Irene (人人都是产品经理) &middot; **Posted:** 2026-11-27

```text
15秒，9:16竖屏，24fps。AZHEN「蓝调幻梦」高端香水商业摄影。以上传的香水原片锁定七镜顺序、观察角度、前景掠过方向和加减速节奏，以产品四视图锁定圆肩扁瓶、靛蓝渐变、墨蓝哑光盖、香槟金颈环、蓝鸢尾印花和正面两行字“AZHEN”“蓝调幻梦”。侧面只显厚度，背面素净。一个瓶身、一枚盖。瓶身的蓝是透明玻璃的颜色，景物各自有自己的颜色。
布景是一座微缩暮色水庭。镜头贴近水面，一条细长水道从前景左下绕过中央湿润的烟灰色板岩，再延向右后方。近处石岸有清楚的片理，水线处一小片银绿细苔贴着石缝。中景一枝蓝鸢尾从石后探出，花瓣透光，细脉纹和哑光花粉可辨。远岸两层错开的石脊颜色渐浅，背后露出窄窄一带灰玫瑰与杏金色暮光。远景柔和，中景通透，近处留下墨色剪影。微风只扰动水道远端，瓶脚附近的水可以照出完整倒影。画面有近岸、主体、水道、远岸的纵深。
布光遵循玻璃的光学性质。画面左外侧一道宽柔光穿透瓶侧，右后方一条窄暖光透过厚底折射成细小、不连续的琥珀光斑，正面两侧黑旗在玻璃肩部留下深色轮廓。透过瓶子看见稍稍错位、弯折的远岸亮线；随摄影机横移，反射滑动，印在瓶面的字与花始终固定。哑光瓶盖只留宽而柔的明暗交界，金属颈环只有一道锐亮线。暗部看得见层次。白字干净，瓶底有重量，水和花各有质地。
0–2.46秒，完整正面低位推进。镜头先擦过近处失焦的岩石边缘，再沿水道看到中央瓶子，右后花枝与左前石岸错开。瓶身轻轻浮起，石面与瓶底之间露出一线暮光，水中倒影略微拉开。近岸移动快，远岸近乎不动。
2.46–3.71秒，硬切原片倾角的瓶底极近景，沿倒角切线横移。一次横移看清外层冷白棱线、玻璃内部偏折的金色水光、背后虚化的石纹。焦点贴住玻璃边缘，杯壁般的厚度清楚。
3.71–4.92秒，低角度仰拍瓶肩与瓶盖。短移中，暗石脊先从肩后滑开，再显出颈环的一线暖光和盖顶哑光面。背景仍能辨认远岸轮廓。
4.92–6.62秒，切完整悬浮斜构图并回正。近处深绿鸢尾叶从下角快速掠过，瓶后花茎缓慢错开，正面品牌和蓝鸢尾完整显露，留出可读时间。
6.62–8.83秒，高位斜侧沿短弧绕向正面。水道与石岸在瓶后产生明显视差；一枚深蓝落瓣缓慢经过远侧，一点暖色水面散景从近侧擦过。侧面先显真实厚度，再展开正面字与花，产品完整。
8.83–11.08秒，切倾斜中近景，上方留出开盖高度。盖子沿瓶颈轴线升起停稳，露出喷孔朝左前的小金属喷头。喷头短促压下，细雾由同一个孔向左前喷出一次。雾在暗石背景前穿过一束窄逆光，近孔细密、远端迅速散开，雾缘只亮一瞬；喷头回弹。
11.08–15秒，切近正面的完整瓶身，沿原片末镜后拉。瓶盖沿轴落回金环，整瓶轻轻落回石面，接触阴影收紧；镜头继续后退，露出前景湿岩、水道和右侧透光鸢尾。最后正面文字清楚，瓶底一线金与水中倒影分开，停留后轻柔淡黑。
声音：低电平原创弦乐泛音与稀疏玻璃音，喷雾瞬间留白，落盖一声轻而实的扣响，水声收尾。无旁白、字幕或额外品牌标识。
```

**Why it works:** Chinese prompt that copies a reference video's camera move onto a perfume product shot.

---

Back to [Cases index](./README.md) · [English README](../README.md) · [简体中文 README](../README.zh-CN.md)
