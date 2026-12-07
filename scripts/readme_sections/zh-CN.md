<!-- Static README sections. scripts/build_readme.py inserts each block by name; {{N_CASES}}-style placeholders are filled from data/*.json. -->

<!-- @section about -->
## 为什么做这个仓库？

Sand.ai 发布的 **MAGI 2**（480B MoE，每 token 约 28B 激活参数）与传统静音、单镜头 AI 视频模型有三大核心差异：

1. **支持脚本级长提示词**（Sand.ai 文档为最高 20,000 字符，部分服务商限制更低，如 Runware 为 15,000）：可直接按分镜编号写硬切（`Shot 1:` → `Hard cut to Shot 2:`）。
2. **单次生成原生同步音频**：画面、拟音（foley）、环境底噪、配乐与人物对口型对话一次生成。
3. **Omni-Reference 多模态参考**：支持首尾帧锁定，以及最多 20 个参考素材（10 图 + 5 视频 + 5 音频）保持角色与风格一致。

传统的堆词写法（如 *"cinematic 8k masterpiece"*）不仅浪费了这些能力，还经常导致运镜乱飘或视频无声。本仓库沉淀了 **26 套分类实测提示词模板**、**{{N_CASES}} 条带出处的真实案例**（提示词原文 + 作者 + 链接）、**5 篇工程与排错指南**、**结构化 `prompts.json` 数据集** 和 **零依赖 Python CLI 提示词体检工具**，方便创作者和开发者直接复用。

> **不想折腾本地显卡或绑定月付订阅，想立刻试跑这些模板？**
> 可直接访问 **[trymagi2.com](https://trymagi2.com/)** 在线生成 5 秒 1080p 原生带声音视频（一次性积分包按量付费，无自动续费）。

<!-- @section cli -->
## 快速开始（CLI 命令行 & JSON 数据集）

仅依赖 Python 3.8+ 标准库，无需 `pip install` 任何第三方包：

```bash
git clone https://github.com/Caho1/magi-2-prompt-templates.git
cd magi-2-prompt-templates

# 查看全部 26 套模板列表
python3 scripts/build_prompt.py --list

# 按分类筛选（multi-shot / audio-dialogue / commercial / image-to-video / stylized）
python3 scripts/build_prompt.py --category audio-dialogue

# 按 ID 输出可直接复制的 Prompt
python3 scripts/build_prompt.py --show multi-shot-night-market

# 浏览 {{N_CASES}} 条真实案例并输出其中一条
python3 scripts/build_prompt.py --list-cases --category audio-dialogue
python3 scripts/build_prompt.py --show-case x-2125373412910747712

# 在消耗积分生成前，先体检你的自定义 Prompt
python3 scripts/build_prompt.py --lint "Medium close-up of a barista pouring latte art. Gentle push-in. Audio: steam hiss, ceramic clink, quiet cafe chatter, no background music."
```

`--lint` 会自动检查：
- **景别与运镜是否明确**（避免只写模糊的 `cinematic` 导致镜头乱飘）
- **是否包含声音层描述**（降低生成静音片段的概率）
- **人物对话字数节奏**（每 5 秒台词建议控制在 8–12 个英文单词以内，避免口型抢拍）
- **画风是否冲突**（检测 2D 动漫与写实电影镜头术语混写）
- **字符预算校验**（对照 MAGI 2 的 20,000 字符上限）

<!-- @section anatomy -->
## 高出片率 MAGI 2 提示词四段式结构

MAGI 2 对英文结构化提示词理解最稳，推荐固定按这 4 段组织：

```text
[景别与运镜]  明确景别（wide / medium close-up / macro）+ 具体运镜（locked tripod / slow dolly）
[主体与变化]  聚焦 5 秒内 1–2 个清晰动作变化，不要塞入过多剧情反转
[光影与一致性] 跨镜头保持色温、光源方向和质感词一致
[分层音频与约束] 前景人声/拟音 + 环境底噪 + 简洁内联排除项（如 no background music, no text）
```

### 示例：雨夜大排档双镜头硬切（画面 + 原生拟音）

```text
Shot 1: wide shot of a tiny noodle stall in a rainy night market, steam rising from boiling pots under a glowing red neon sign.
Hard cut to Shot 2: tight close-up of the cook tossing noodles in a flaming wok, sparks lifting into the air.
Audio: steady rain on awning, loud wok sizzle, lively night-market chatter, no background music.
Constraints: no on-screen text, no watermarks, consistent wet neon reflections across both shots.
```

<!-- @section guides -->
## 工程指南与排错手册

- **[官方提示词要点汇编](./guides/official-prompt-guide-digest.md)** — 来自 Sand.ai、Higgsfield、Runware 的 27 条带出处的写法建议，另附案例中观察到的写法（英文）。
- **[提示词语法速查表](./guides/prompt-syntax-cheat-sheet.md)** — 景别、运镜、时间轴与长提示词写法。
- **[Negative Prompt 内联反向约束](./guides/negative-prompts.md)** — 无需单独负向框，如何写干净的画面与人声排除词。
- **[音频与无声故障排查](./guides/audio-troubleshooting.md)** — 遇到「MAGI-2 没声音」或音频发糊时的 5 步检查清单。
- **[本地显存与 ComfyUI 指南](./guides/local-hardware-comfyui.md)** — 区分 MAGI-1、114B Preview 与 480B 旗舰版，避免下错权重。

<!-- @section releases -->
## MAGI 系列版本速查（别下错权重）

| 版本 | 参数量 | 单段时长 | 原生音频 | 开源协议 | 运行方式 / 硬件门槛 |
|---|---|---|---|---|---|
| **MAGI 2 旗舰版** | 480B MoE（约 28B 激活） | 4–30 秒 @ 1080p 25fps | 支持 | 已宣布计划开源（暂未放出） | 云端 API（约 $0.08/秒）或在线托管平台 |
| **MAGI 2 Preview** | 114B MoE（约 6B 激活） | 仅 10 秒 | 支持 | Apache 2.0（`sand-ai/MAGI-2-preview`） | 官方推理代码要求 8 张 NVIDIA Hopper GPU，权重约 307 GB；单卡 / ComfyUI 方案为社区说法，未能核实 |
| **MAGI-1** | 4.5B / 24B | 短片段 | **不支持** | Apache 2.0 | 消费级/工作站显卡 |

<!-- @section sources -->
## 官方来源

- **Sand.ai 提示词指南：** <https://sand.ai/resource/magi-2-prompt-guide> · **Skill：** <https://github.com/SandAI-org/magi-skills>
- **Higgsfield：** [10 个有效提示词与设置](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) · [如何使用 MAGI-2](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-magi-2)
- **Runware：** <https://runware.ai/docs/models/sandai-magi-2/guides/prompting>
- **Preview 权重与代码：** <https://huggingface.co/sand-ai/MAGI-2-preview>

## 配套站点与在线指南

- **在线生成器与参数站**：[Try MAGI-2 (`trymagi2.com`)](https://trymagi2.com/)
- **完整 Prompt 指南**：[MAGI 2 Prompt Guide](https://trymagi2.com/prompt-guide)
- **精选视频示例拆解**：[MAGI 2 Video Examples](https://trymagi2.com/examples)
- **图生视频与首尾帧**：[MAGI 2 Image to Video Guide](https://trymagi2.com/image-to-video)
- **原生音画与静音排错**：[MAGI 2 With Audio & No-Sound Fix](https://trymagi2.com/audio)
- **费用与硬件对比**：[Higgsfield 订阅 vs 按量付费](https://trymagi2.com/higgsfield) · [API 定价](https://trymagi2.com/api-pricing) · [显存与系统要求](https://trymagi2.com/system-requirements)
