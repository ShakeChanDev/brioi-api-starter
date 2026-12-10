# Brioi AI API Starter Kit (LLMs, Video, Image, Audio & Coding Tools)

Production-ready scripts, tiered cost-routing examples, and importable **n8n** workflows for accessing **Nano Banana 3 (1K–8K)**, **HappyWan / Prime (45s)**, **Grok Imagine Video 1.5**, **Seedance 2.5 / Flash**, **Kling 4.0**, **Seed Audio 1.5**, **Claude 5.5**, **GPT-6.2**, **Gemini 4**, **Qwen 4 Max (1M)**, **MiniMax M4 (1M)**, and **DeepSeek V4** through one unified API key.

- **Live Model Pricing Ledger**: [brioi.com/en/pricing/](https://brioi.com/en/pricing/?from=github) ([中文价格表](https://brioi.com/pricing/?from=github)) · [Cheapest AI API Leaderboard](https://brioi.com/en/pricing/cheapest/?from=github)
- **AI Video API Cost Calculator (Seedance 2.5 / HappyWan / Grok 1.5 / Kling 4.0)**: [brioi.com/en/tools/ai-video-api-cost-calculator/](https://brioi.com/en/tools/ai-video-api-cost-calculator/?from=github)
- **AI Image API Pricing Comparison (Nano Banana 3 1K–8K / GPT Image 2 / Seedream 5.5)**: [brioi.com/en/tools/ai-image-api-pricing/](https://brioi.com/en/tools/ai-image-api-pricing/?from=github)
- **Claude Pro / Max vs API Break-Even Calculator**: [brioi.com/en/tools/claude-max-vs-api/](https://brioi.com/en/tools/claude-max-vs-api/?from=github)
- **Interactive Tool Config Generators (Claude Code / Cursor / Codex / n8n / LiteLLM / Open WebUI)**: [brioi.com/en/integrations/](https://brioi.com/en/integrations/?from=github)
- **API Error Clinic (429 / 403 / Cache Miss / 504)**: [brioi.com/en/errors/](https://brioi.com/en/errors/?from=github)
- **Live Dataset — Claude Account Survival Telemetry (1,706+ Tracked Accounts)**: [brioi.com/en/articles/claude-ban-stats/](https://brioi.com/en/articles/claude-ban-stats/?from=github)
- **Machine-Readable Specs for AI Agents**: [llms-full.txt (EN)](https://brioi.com/en/llms-full.txt) · [llms-full.txt (ZH)](https://brioi.com/llms-full.txt) · [Live Pricing JSON](https://brioi.com/en/pricing/data.json)

## About Brioi

[Brioi](https://brioi.com/en/?from=github) is an enterprise unified multi-modal AI API gateway (an [OpenRouter alternative](https://brioi.com/en/vs/openrouter/?from=github) supporting frontier LLMs, video, 8K image, and audio models from one pay-as-you-go balance). It exposes OpenAI-compatible (`/v1`), native Anthropic (`/v1/messages`), native Google Gemini (`/v1beta`), async video (`/v1/videos`), async image (`/v1/images/async/generations`), and async audio (`/v1/audios/generations`) endpoints with 0% top-up fees, per-key spend caps, commercial invoices/NDAs, and refundable unused balances.

---

## What's Included

| File | What It Does | Docs / Model Specs |
| --- | --- | --- |
| `examples/nano_banana_3_8k.py` | Synchronous **Nano Banana 3** (1K draft → 8K final) via native Gemini `generateContent` with 3-step image extraction & 8K `inlineData` base64 handling | [Nano Banana 3 Guide](https://brioi.com/en/articles/nano-banana-3-api/?from=github) · [Nano Banana 3 vs GPT Image 2](https://brioi.com/en/vs/nano-banana-3-vs-gpt-image-2-vs-seedream-5-5/?from=github) |
| `examples/new_video_models.py` | Unified async `/v1/videos` runner switching cleanly across **HappyWan / Prime** (45s), **Grok Imagine Video 1.5** (1080p audio), **Seedance 2.5 Flash**, and **Kling 4.0** | [HappyWan vs Seedance 2.5](https://brioi.com/en/vs/happywan-vs-seedance-2-5-vs-wan-3-0/?from=github) · [Grok 1.5 vs Seedance 2.5](https://brioi.com/en/vs/grok-imagine-1-5-vs-seedance-2-5-vs-kling-4-0/?from=github) |
| `examples/seed_audio_1_5.py` | Async `/v1/audios/generations` examples for **Seed Audio 1.5**: voice/SFX synthesis, 6-track stem separation, and video dubbing | [Seed Audio 1.5 Guide](https://brioi.com/en/articles/seed-audio-1-5-api/?from=github) · [Model Specs](https://brioi.com/en/models/seed-audio-1-5/?from=github) |
| `examples/claude_code_setup.sh` | Configures **Claude Code CLI** (`~/.claude/settings.json`) or **OpenAI Codex CLI** (`~/.codex/config.toml`) in one command | [Claude Code Guide](https://brioi.com/en/integrations/claude-code/?from=github) · [Codex Guide](https://brioi.com/en/integrations/codex/?from=github) |
| `examples/tiered_llm_router.py` | Routes across `claude-sonnet-5-5`, `gpt-6.2-sol`, `qwen4-max` (1M), `minimax-m4` (1M), and `deepseek-v4-pro` | [Qwen 4 Max Guide](https://brioi.com/en/articles/qwen-4-max-api/?from=github) · [MiniMax M4 Guide](https://brioi.com/en/articles/minimax-m4-api/?from=github) |
| `examples/seedance_video.py` | Proper async submit + status polling for **Seedance 2.5**, **MAGI-2**, **Sora**, and **Wan 3.0** (avoids HTTP 504 timeouts) | [Seedance 2.5 Specs](https://brioi.com/en/models/seedance-2-5/?from=github) · [Video Timeout Fix](https://brioi.com/en/errors/seedance-video-timeout/?from=github) |
| `examples/bulk_image_ab.mjs` | Runs the same prompt across **GPT Image 2**, **Nano Banana Pro**, and **Seedream 5.5** in parallel | [Image Pricing Calculator](https://brioi.com/en/tools/ai-image-api-pricing/?from=github) |
| `workflows/n8n-ai-short-drama.json` | Importable **n8n** workflow chaining script JSON → keyframe image → async video + polling | [n8n Integration Guide](https://brioi.com/en/integrations/n8n/?from=github) |

---

## Quick Start

1. Copy `.env.example` to `.env` and add your API key from [vip.brioi.com](https://vip.brioi.com/sign-up?aff=TgfQ):
   ```bash
   cp .env.example .env
   ```
2. Run any example:
   ```bash
   pip install requests openai

   # Nano Banana 3 synchronous 1K -> 8K generation (native Gemini generateContent)
   python3 examples/nano_banana_3_8k.py

   # Unified async video runner (HappyWan / Grok Imagine 1.5 / Seedance 2.5 Flash)
   python3 examples/new_video_models.py --model grok-imagine-video-1.5 --resolution 1080p --duration 6

   # Seed Audio 1.5 async speech / 6-stem separation / video dubbing
   python3 examples/seed_audio_1_5.py
   ```

## Protocol Endpoints

- **OpenAI-compatible (Chat / Responses / Images / Video)**: `https://vip.brioi.com/v1`
- **Native Anthropic (`/v1/messages`, preserves Prompt Caching — supports Claude 5.5, Qwen 4 Max & MiniMax M4)**: `https://vip.brioi.com`
- **Native Google Gemini (`/v1beta` — supports Gemini 4 & Nano Banana 3 1K–8K sync)**: `https://vip.brioi.com`
- **Async Audio Generation (Seed Audio 1.5)**: `https://vip.brioi.com/v1/audios/generations`
- **Free Direct Media Upload (50 MiB image/audio, 200 MiB video, 20h HTTPS link)**: `https://vip.brioi.com/v1/media/upload`
- **Full API Docs**: [docs.brioi.com/english/](https://docs.brioi.com/english/)

## License

MIT
