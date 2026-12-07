# 09 · Image-to-Video & Keyframes

Start-frame and start/end-frame animation, and style-locked continuation.

> Cases in this section: **5** &middot; Prompts are quoted verbatim from the linked sources; copyright stays with the original authors (see [cases/README.md](./README.md)).

---

## 1. Silent Transition Between Two Frames (`higgsfield-guide-07`)

- **Mode:** `image-to-video (start/end frame)` &middot; **Duration:** `8s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
SCENE CONTEXT: one continuous, unhurried shot: the camera glides slowly a few meters forward down a school corridor while the same place slowly turns from a sunny afternoon with three students into an empty night. Calm, quiet, a little nostalgic.
FIRST AND LAST FRAME: the first frame is exactly the start image; the last frame is exactly the end image. Both show the same corridor from almost the same spot: the end image is the same view a few meters further forward, at night. Every locker, honey-colored classroom door, window, radiator and ceiling panel keeps its exact place and shape for the whole shot; nothing in the architecture changes, only the light and the people.
CAMERA AND LENS: professional digital cinema camera, 35 mm lens (about 63-degree field of view), on a dolly at eye level (1.5 meters), perfectly smooth; one slow forward dolly of about 3 meters over the full 8 seconds, with a gentle ease-in and ease-out and a slight turn to the left so the end double door settles near the center of the frame; no zoom, no shake, no cuts.
PEOPLE (calm, real-time walking speed, natural weight, never hurried; each one physically walks out through a real exit, nobody fades out or disappears):
the small red-haired boy in the red windbreaker: he is right next to the honey-colored classroom door on the right wall; 0.0s to 1.0s he steps up to it, 1.0s to 2.5s he pushes the door open with his hand and walks inside, 2.5s to 3.5s the door swings back and closes fully behind him;
the tall boy with the cello case on the left: he keeps walking slowly toward the camera, still reading his sheet of paper; as the camera moves toward him he passes the camera and walks out of frame past the left edge at about 3.5s;
the girl with the bleached buzz cut at the open locker on the right: 0.0s to 1.5s she takes a notebook out, closes the locker door and slips her white headphones on; 1.5s to 4.5s she turns and walks toward the camera along the right side and walks out of frame past the right edge at about 4.5s.
From 4.5s the corridor is empty and stays empty.
LIGHT, OVER THE WHOLE 8 SECONDS: one slow, continuous change of the real light: the sunlight warms and slowly dims, the sun patches on the floor stretch and fade into dusk; at about 5.0s, after the last student has left, the ceiling light panels switch off one after another from the far end toward the camera; 6.0s to 8.0s the cold pale-blue moonlight patches settle on the floor and lockers, the small green emergency light glows above the end door, the windows show a dark navy night sky, and the camera eases into the end frame. No flash, no dissolve, no cut.
PHYSICS: real footsteps and body weight; the locker door and the classroom doors swing on their hinges and close fully; the shadows and floor reflections follow the light change consistently.
POSITIVE LOCKS: the same three students until they leave; each one walks out through a real exit (the classroom door, the left edge, the right edge), nobody fades or vanishes, and nobody new appears; the corridor architecture stays identical from the first frame to the last; the camera only moves forward slowly; no text, signs or logos.
```

**Why it works:** Higgsfield guide: start frame plus end frame, 8 s, audio off. Guide says: The architecture is locked between the two frames, and every person leaves through a real exit, so only the light and people change.

## 2. Animate a Still Image (`higgsfield-guide-08`)

- **Mode:** `image-to-video (start/end frame)` &middot; **Duration:** `6s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) &middot; **Author:** Higgsfield (blog) &middot; **Posted:** 2026-11-26

```text
START FRAME: the start frame is the approved swings still (take 5512; swap in the final colored-swings take if that one is used): two young East Asian women in long satin gowns sit with their backs to the camera on two handmade rope-and-plank swings hanging from one low branch of a glowing white blossom tree; the left one has a glossy black bob and a lavender-to-ivory gown, the right one a brown low bun and a charcoal-to-dusty-pink gown; their faces are in profile toward each other, the left one laughing, the right one smiling with her eyes closed; a mossy cliff, a sandstone staircase down to a dark-green pond, white petals in the air, blue dusk.
WHAT MOVES:
- the swings keep swinging in gentle arcs at slightly different phases: at 0.0s the left swing is forward and high and swings back while the right one swings forward, so they pass each other at about 3.0s; the ropes flex on the branch.
- their skirts trail and billow with each swing and their boots dangle; the dark-haired woman keeps laughing, her shoulders shaking softly; the brown-haired woman stays relaxed with her eyes closed while a loose strand of hair lifts in the breeze.
- white petals keep falling slowly from the glowing canopy, turning in the air; a few land on the still pond and send out tiny rings.
- the glow of the blossoms breathes very slightly; the pine boughs at the top of the frame sway.
WHAT STAYS STILL: the cliff, the staircase, the pond, the tree trunk and the branch stay exactly in place; their faces, hair, gowns, pearls and boots stay identical; no new people or objects appear.
CAMERA: one very slow, smooth push-in toward the two swings over the full 6 seconds, about 5% closer, at a locked height; no cuts.
SOUND: the soft rhythmic creak of the ropes on the branch, the swish of satin with each swing, light laughter from the dark-haired woman, a soft evening breeze in the leaves, a few distant birds, one faint plop of a petal on the pond at 4.0s. No music.
```

**Why it works:** Higgsfield guide: start frame only, 6 s, audio on. Guide says: Separate “what moves” and “what stays still” lists tell the model exactly which parts of the image to animate.

## 3. Runware first-and-last-frame hero example (`runware-first-06`)

- **Mode:** `image-to-video (start/end frame)` &middot; **Duration:** `8s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en`
- **Source:** [https://runware.ai/docs/models/sandai-magi-2/guides/first-and-last-frame](https://runware.ai/docs/models/sandai-magi-2/guides/first-and-last-frame) &middot; **Author:** Runware (docs)

```text
Open on the first frame and end exactly on the last frame. Two hands, the only hands in the shot, build the poke bowl one topping at a time with the chopsticks: the salmon goes on first, then the avocado, the edamame, the cucumber and the carrot, and a pinch of sesame seeds and the nori strips land last. Locked-off top-down camera, single continuous shot, no cuts. Audio: the soft tap of the chopsticks on the dishes, each topping settling on the rice, quiet kitchen room tone, a light lo-fi beat underneath. No voices, no on-screen text.
```

**Why it works:** Runware guide: first- and last-frame mode; the prompt says 'open on the first frame and end exactly on the last frame' and only describes what changes between them.

## 4. 宋代绢本画：孩童击球（首帧图生视频，15s 1:1） (`woshipm-song-painting-ball-i2v`)

- **Mode:** `image-to-video (first frame)` &middot; **Duration:** `15s` &middot; **Aspect Ratio:** `1:1` &middot; **Language:** `zh`
- **Source:** [https://www.woshipm.com/ai/6500961.html](https://www.woshipm.com/ai/6500961.html) &middot; **Author:** 阿真Irene (人人都是产品经理) &middot; **Posted:** 2026-11-27

```text
将 @ {{Mixed 1}} 图片1 作为首帧，生成15秒、1:1正方形的图生视频。全程一镜到底。首帧地上已有两颗小球：一颗在左侧灰绿衣童子的拍头旁，另一颗在右侧红衣童子脚前。左边的球被击出，右边的球始终留在原位。左球最后停在右球左侧，两球之间留出约两颗球宽的空隙。直到结尾，两颗球都清晰可见。
画面风格
保持宋代绢本设色，保留暖褐绢底、灰绿蕉叶、暗朱衣袍和细淡的人物勾线。镜头始终正对画面，以轻缓的平移和推拉改变取景。人物面部保留原画笔触，绢纹、印章和庭院陈设稳定。
0至4秒｜从全景推近左侧孩子
从完整画幅开始，先让观众看清两个孩子各有一颗球。镜头向左下方轻推，以灰绿衣童子的侧脸、手腕和拍旁小球为重心，取景下缘保留右侧的地面和静止的右球。左童一手撑地，低头瞄准自己面前的球，另一只手握着木拍稍稍后收。右童站在自己的球后，望着左童的拍头。
4至8秒｜跟随左球，移向右侧孩子
左童手腕前送，拍沿轻碰左球，响一声“嗒”。镜头等左球离拍后才向右平移。左球从画面左方向右滚，右球一直静止。左球渐渐减速，在右球左侧停稳，两球相隔约两颗球宽。镜头在两颗球上停留半秒，再沿红衣童子俯身指球的手轻轻推近。取景包含他的脸、指尖和脚前并排的两颗球。他看看刚滚来的左球，又看看自己的右球，轻轻“咦？”一声。
8至11.5秒｜顺着目光看桌旁两人
红衣童子抬眼看向桌旁。镜头顺着他的视线上移，同时稍稍拉宽：上半幅看清桌后两位女子，下半幅仍看得到桌前的孩子和两颗球。靠左的女子微微探头，目光落在两球之间的空隙；靠右的女子倚着桌沿，先低头看球，再侧目看向身边的同伴，嘴角微弯。两人的反应错开半拍。
11.5至15秒｜拉回全景，让两颗球留在落点
镜头向左缓缓拉回。左童重新进入画面，抬脸望向玩伴，带笑发出一声短促的“哈！”。右童握稳自己的木拍，从右球外侧把拍头放到它右边的空地上，停住，尚未挥拍。最后一秒稳稳停在全景：刚滚来的球在左，原来静止的球在右，拍头在两球右侧。两颗球之间的空隙清楚，衣摆、鞋尖和木拍都没有遮住球。
声音
全片人声只有红衣童子的“咦？”和灰绿衣童子的“哈！”，各一次，短而清楚。木拍击球声只在左童出手时响一次。底下留轻微的蕉叶声和衣袖摩擦声，无其他人语、配乐、旁白或字幕。
```

**Why it works:** Chinese image-to-video prompt, 15 s, 1:1.

## 5. A silver-haired runner in hand-drawn animation (`x-2126084218660827582`)

- **Mode:** `references(omni)` &middot; **Duration:** `26s` &middot; **Aspect Ratio:** `16:9` &middot; **Language:** `en+zh (mixed)`
- **Source:** [https://x.com/yachimat_manga/status/2126084218660827582](https://x.com/yachimat_manga/status/2126084218660827582) &middot; **Author:** @yachimat_manga &middot; **Posted:** 2026-11-27
- **Engagement (checked 2026-12-07):** 38 likes, 12 bookmarks, 5,191 impressions

```text
Keep the exact art style, line art, colours, muted sepia-and-lavender palette and lighting of the start frame; same character, same outfit, same world. Beautiful anime compositing: soft diffusion bloom on the highlights, thin light rays, drifting dust and tiny sparkles catching the light, shallow depth of field with round bokeh, a slight handheld drift. Flat hand-drawn 2D anime, not 3D, not photoreal. No text, no logo, no watermark, no extra people.。

参考<画像1>は主人公の人物設定。成人女性、銀白色の短いボブ、長い前髪が右目の一部へ自然に重なる。左右とも灰緑色の瞳が前髪の隙間から見え、目元は素肌と銀髪だけで構成する。黒いハイネックのライディングウェア、暗い下衣、黒い脚衣とブーツを全鏡頭で保つ。画像内のベージュ背景、設定画レイアウト、複数の人物像、立ちポーズは映像へ持ち込まない。

参考<画像2>はバイクと舞台の設定。青黒色の重いスポーツバイク、太いタイヤ、一体型カウル、濡れたネオ東京高架高速道路、シアンとマゼンタのネオン、低い後方視点を使用する。バイク形状と色を全鏡頭で保つ。

全体の運動ルール：主人公は同じ東向き高架高速道路を止まらず走り続ける。前の動作の反動と姿勢回復が、そのまま次の動作の準備になる。バイクは横へ瞬間移動しない。スロットル、制動荷重、カウンターステア、リーン、タイヤの接地、サスペンションの沈みと反発を順番に描く。シアンの高層ビルは進行方向の左、マゼンタの縦看板は右、中央高架は正面に保ち、背景と車線を途中でリセットしない。

鏡頭1、約0.0〜2.6秒：路面40センチ、後輪の約2.5メートル後方からの低いFPV追跡。配送バンが前方で左から右へ横滑りする。主人公はスロットルを戻して前ブレーキを徐々にかけ、フォークが沈み、上体が前へ移る。バンの後方に一度だけ生まれた左側の隙間へカウンターステアし、滑らかな一つの円弧で回避する。回避の出口では反対方向へ振り返さず、車体を直立へ戻しながら加速する。カメラは後輪との距離を保って同じ円弧を追う。

鏡頭2、約2.6〜4.6秒：低い左側面の平行追跡。前の回避から車体を戻す途中で、低く折れた標識梁と散らばった小さなコンクリート片へ入る。主人公は肘を曲げ、頭部と上体をタンクに沿わせて低くする。両輪は接地したまま梁の下を通る。瓦礫を踏むたびにタイヤが潰れ、フォークが短く沈み、上体と銀髪が一拍遅れて上下する。カメラは路面と平行に走り、跳躍や浮遊を見せない。

鏡頭3、約4.6〜6.6秒：旋回外側からの斜め後方FPV追跡。ジャックナイフした大型車両の手前で主人公は小さく加速し、後輪サスペンションが沈む。左側の傾斜約20度の保守用道路へ現実的なカウンターステアから中程度のリーンで入り、両輪を斜面へ接地させたまま一つの長い円弧で大型車両を回避する。道路へ戻る際、車体の傾きと水平線が慣性を残して半拍遅れて水平へ戻る。左右へ蛇行しない。

鏡頭4、約6.6〜10.1秒：高い斜め後方の広角FPV追跡から始める。前方左のガラス張り超高層ビルが重力で道路側へ回転し、下端の巨大な鉄骨梁と路面の隙間がバイク三台分から一台分へ連続して狭くなる。カメラは倒壊全体を一瞬だけ見せた後、主人公の後方へ高度を落とし、縮む隙間へ一直線に追随する。主人公は左右へ振らず、両輪を接地させたままスロットルを開け、上体をタンクへ伏せて最小シルエットになる。

間一髪の成功を必ず時間順に描く。前輪、風防、主人公、後輪の順に梁の下を一度だけ通過する。通過中の全フレームで、銀髪・背中・バイク上端と梁の下端の間に、細く途切れないシアンの光の線を明確に残す。人物とバイクの輪郭を梁から完全に分離し、接触、擦過、火花を起こさない。後輪まで抜け切り、バイク全体が梁より前方へ完全に出て、梁との間にバイク二台分の水平距離が生まれる。そこで約0.35秒、明るく開けたネオン道路へ飛び出す姿を見せ、主人公の上体が少し起き、サスペンションが伸び、銀髪が後方へ解放される。観客が「抜けた」と確認した後、四〜六フレーム遅れて梁が主人公の背後の路面へ激突する。火花は梁と路面の衝突点だけから出る。粉塵と圧力波が背後から追い、カメラは衝撃に同期して一度だけ強く上下へ揺れる。粉塵が画面を覆った瞬間にハードカットする。同じ通過を繰り返さない。

鏡頭5、約10.1〜10.8秒：主人公の顔の短い特写。銀白色の前髪が風で後ろへ流れ、左右の灰緑色の瞳が見える。主人公は前方の停止地点を認識し、瞳を絞り、息を止め、顎を締めたあと、左肩越しにカメラへ冷たい視線を返す。カメラは顔との距離を固定し、眼差しだけを主役にする。

鏡頭6、約10.8〜15.0秒：道路中心線上、路面60センチの低い正面カメラ。カメラは主人公より前方にいて、一定速度で後退しながら、バイクが画面奥方向へ進む姿を正面から捉える。主人公が急ブレーキを開始すると、フロントフォークが深く沈み、タイヤが潰れ、上体と銀髪が遅れて前へ流れる。バイクは前進慣性を残したまま90度だけ鋭くヨーし、画面左向きの完全な側面姿勢へ入る。車体上部をカメラ側へ約40度深く傾ける。左脚は膝を伸ばし切って路面へ接地し、左ブーツが削れる。両輪はロックするが、バイクは横向きのまま画面奥へ約1.7秒滑り続ける。二本のタイヤと左ブーツから三本の独立した白煙、水煙、火花の軌跡が画面手前へ伸びる。主人公は左肩越しにカメラを見続ける。

画面中央の中距離で停止する。停止の瞬間は、タイヤ変形、フォークの底付き、車体の前下方への沈み、上体の遅れ、銀髪の遅れ、強い一回の反発、小さな収束の順に見せる。停止後も車体をすぐ直立させず、約0.55秒だけ深い傾きと視線を保持する。白煙が手前へ流れ、火花と破片が遅れて止まり、速度の余韻だけが残る。

画面：現代日本の劇場版フルカラー2Dアクションアニメ。精密な顔、銀白色のボブ、シャープな線画、深い黒、三段階のセル影、硬いシアンのリムライト、濡れた路面の反射。高速ピークだけ一〜二枚の不透明な黒・コバルト色の荒い作画スメアを使い、直後に精密な原画へ戻す。半透明の残像にしない。

音：台詞とBGMなし。電動エンジン、濡れたタイヤ、風切り音、ドローンの空気抵抗、瓦礫の接触、ビル倒壊、長いロックタイヤ音。カメラの揺れは画面内の物理衝撃と同期させる。

制約：参照するのは<画像1>と<画像2>だけ。動画の動き、動画のカメラ、動画の構図を参照しない。左右の灰緑色の瞳と自然な目元を維持し、目元へ装飾品や覆いを追加しない。主人公一人、バイク一台を維持する。バイク形状を変えない。実写、写実、3D、ゲームCG、水彩、紙質にしない。瞬間的な横移動、単調な左右反復、アーケードドリフト、垂直ウォールライド、大ジャンプ、浮遊、空中旋回をしない。背景をリセットしない。ランドマークの左右を交換しない。カメラを瞬間移動させない。ビルを静止したトンネルにしない。梁と人物・バイクを接触させない。成功確認より先に梁を路面へ落とさない。同じ通過を繰り返さない。最後を正面接近、横追跡、旋回、直立停止にしない。人物やバイクの複製、余分な手足や車輪、字幕、文字、ロゴ、水印を生成しない。

ーーー
HiggsFieldのMAGI-2でつくりました
```

**Why it works:** Start-frame continuation: first sentence tells the model to keep the exact art style, palette and lighting of the start frame, then adds only compositing effects.

---

Back to [Cases index](./README.md) · [English README](../README.md) · [简体中文 README](../README.zh-CN.md)
