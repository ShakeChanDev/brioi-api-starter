# Brioi AI API Starter Kit (LLMs, Video, Image & Coding Tools)

Production-ready scripts, tiered cost-routing examples, and importable **n8n** workflows for accessing **Claude 5.5**, **GPT-6.2**, **Gemini 4**, **Seedance 2.5 / 2.0**, **MAGI-2**, **Sora**, **Wan 3.0**, **Nano Banana Pro**, **GPT Image 2**, and **Midjourney** through a single unified API key.

- **Live Model Pricing Ledger**: [brioi.com/en/pricing/](https://brioi.com/en/pricing/?from=github) ([中文价格表](https://brioi.com/pricing/?from=github))
- **Interactive Cost Calculator (Video / Drama / Coding Teams)**: [brioi.com/en/tools/cost-calculator/](https://brioi.com/en/tools/cost-calculator/?from=github)
- **Live Token Counter (12 Flagship LLMs)**: [brioi.com/en/tools/token-counter/](https://brioi.com/en/tools/token-counter/?from=github)
- **Claude Pro / Max vs API Break-Even Calculator**: [brioi.com/en/tools/claude-max-vs-api/](https://brioi.com/en/tools/claude-max-vs-api/?from=github)
- **Interactive Tool Config Generators (Claude Code / Cursor / Codex / n8n / Dify)**: [brioi.com/en/integrations/](https://brioi.com/en/integrations/?from=github)
- **API Error Clinic (429 / 403 / Cache Miss / 504)**: [brioi.com/en/errors/](https://brioi.com/en/errors/?from=github)
- **Live Dataset — Claude Account Survival Telemetry (1,249 Tracked Accounts)**: [brioi.com/en/articles/claude-ban-stats/](https://brioi.com/en/articles/claude-ban-stats/?from=github)
- **Machine-Readable Specs for AI Agents**: [llms-full.txt (EN)](https://brioi.com/en/llms-full.txt) · [llms-full.txt (ZH)](https://brioi.com/articles/llms-full.txt) · [Live Pricing JSON](https://brioi.com/en/pricing/data.json)

## About Brioi

[Brioi](https://brioi.com/en/?from=github) is an enterprise unified multi-modal AI API gateway (an [OpenRouter alternative](https://brioi.com/en/vs/brioi-vs-openrouter/?from=github) supporting video, image, and frontier language models from one pay-as-you-go balance). It exposes OpenAI-compatible (`/v1`), native Anthropic (`/v1/messages`), native Google Gemini (`/v1beta`), and async video/image endpoints with automatic multi-route selection, team key budgets, commercial invoices/NDAs, and refundable unused balances.

---

## What's Included

| File | What It Does | Docs / Model Specs |
| --- | --- | --- |
| `examples/claude_code_setup.sh` | Configures **Claude Code CLI** (`~/.claude/settings.json`) or **OpenAI Codex CLI** (`~/.codex/config.toml`) in one command | [Claude Code Guide](https://brioi.com/en/integrations/claude-code/?from=github) · [Codex Guide](https://brioi.com/en/integrations/codex/?from=github) |
| `examples/tiered_llm_router.py` | Routes simple tasks to `claude-haiku-5-5` / `gpt-6-luna`, daily coding to `claude-sonnet-5-5` / `gpt-6.2-sol`, and hard reasoning to `claude-opus-5-5` / `gpt-6.2-astra` | [Claude vs GPT vs Gemini](https://brioi.com/en/vs/claude-vs-gpt-vs-gemini/?from=github) |
| `examples/seedance_video.py` | Proper async submit + status polling for **Seedance 2.5**, **MAGI-2**, **Sora**, and **Wan 3.0** (avoids HTTP 504 timeouts) | [Seedance 2.5 Specs](https://brioi.com/en/models/seedance-2-5/?from=github) · [Video Timeout Fix](https://brioi.com/en/errors/seedance-video-timeout/?from=github) |
| `examples/bulk_image_ab.mjs` | Runs the same prompt across **GPT Image 2**, **Nano Banana Pro**, and **Seedream 5.5** in parallel to compare visual quality | [Image Model Comparison](https://brioi.com/en/vs/nano-banana-vs-midjourney-vs-seedream/?from=github) |
| `workflows/n8n-ai-short-drama.json` | Importable **n8n** workflow chaining script JSON → keyframe image → async Seedance 2.5 video + polling | [n8n Integration Guide](https://brioi.com/en/integrations/n8n/?from=github) |

---

## Quick Start

1. Copy `.env.example` to `.env` and add your API key from [vip.brioi.com](https://vip.brioi.com/sign-up?aff=TgfQ):
   ```bash
   cp .env.example .env
   ```
2. Run any example:
   ```bash
   # Tiered LLM cost routing (Python)
   pip install openai
   python3 examples/tiered_llm_router.py

   # Async video generation with polling (Seedance 2.5 / MAGI-2 / Wan 3.0)
   pip install requests
   python3 examples/seedance_video.py

   # Multi-model image A/B test (Node 20+)
   node examples/bulk_image_ab.mjs

   # Configure Claude Code or Codex CLI
   bash examples/claude_code_setup.sh
   ```

## Protocol Endpoints

- **OpenAI-compatible (Chat / Responses / Images / Video)**: `https://vip.brioi.com/v1`
- **Native Anthropic (`/v1/messages`, preserves Prompt Caching)**: `https://vip.brioi.com`
- **Native Google Gemini**: `https://vip.brioi.com`
- **Full API Docs**: [docs.brioi.com](https://docs.brioi.com/)

## License

MIT
