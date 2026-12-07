# MAGI 2 Local Hardware, VRAM & ComfyUI Matrix

Most confusion around "MAGI 2 system requirements" comes from mixing up Sand.ai's three separate model releases. Check this table before downloading checkpoints or renting cloud GPUs.

| Model | Parameters (Total / Active) | Open Weights | Max Clip | Native Audio | Practical Hardware |
|---|---|---|---|---|---|
| **MAGI-1** | 4.5B / 24B | Apache 2.0 (GitHub / HF) | Short clips | No | Consumer / workstation GPUs (24GB–48GB VRAM) |
| **MAGI 2 Preview** | 114B / ~6B active MoE | Apache 2.0 (`sand-ai/MAGI-2-preview`) | 10s only | Yes | **8x NVIDIA Hopper GPUs** per the official inference repo (checkpoints ~307 GB). Single-GPU / ComfyUI quantized setups are community claims, not verified here |
| **MAGI 2 Flagship** | 480B / ~28B active MoE | Announced (not released yet) | 4–30s @ 1080p | Yes | Cloud API (~¥0.5/s or ~$0.08/s) or hosted web platforms |

Source for the Preview row: the model card and inference README at <https://huggingface.co/sand-ai/MAGI-2-preview> (checked 2026-12-07): "Clips are 10 seconds long, which is the only duration the model currently supports", "NVIDIA Hopper GPUs, 8 of them", "roughly 307 GB in total".

## Cloud Cost vs. Renting a GPU

Even for the open-weight **114B Preview**, renting an H100/H200 class GPU typically costs **$2–$4+/hour each** plus storage and setup overhead, and the official setup needs eight of them. If you only generate 5–40 clips per week, hosted cloud endpoints or pay-as-you-go web credits are substantially cheaper than keeping an enterprise GPU warm.

- Full VRAM & disk guide: [MAGI 2 System Requirements](https://trymagi2.com/system-requirements)
- Single-GPU ComfyUI notes: [MAGI 2 in ComfyUI](https://trymagi2.com/comfyui)
- Cloud API per-second rates: [MAGI 2 API Pricing](https://trymagi2.com/api-pricing)
- Subscription vs. pay-as-you-go comparison: [Higgsfield MAGI 2 vs Try MAGI-2](https://trymagi2.com/higgsfield)
