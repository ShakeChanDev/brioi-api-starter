# Brioi AI API Starter Kit (LLMs, Video, Image, Audio & Coding Tools)

Production-ready scripts, tiered cost-routing examples, and importable **n8n** workflows for accessing **Kling Image 4.0 (Native 2K/4K/8K + 10-Ref Series)**, **Recraft V4.1 Vector (Editable SVG)**, **Meta Muse Video 2.0**, **Muse Image 2.0 (2K)**, **Kling 4.5 Preview (45s)**, **PixVerse V7 (60s / 2K)**, **Nano Banana 3 (1K–8K)**, **HappyWan / Prime (45s)**, **Grok Imagine Video 1.5**, **Seedance 2.6 / 2.5 / Flash**, **Kling 4.0**, **Midjourney (all 13 async REST actions)**, **Seed Audio 1.5**, **Claude 5.6 / 5.5**, **GPT-6.3 Astra**, **GPT-6.2**, **Gemini 4**, **Qwen 4 Max (1M)**, **MiniMax M4 (1M)**, and **DeepSeek V4.1** through one unified API key.

- **NEW — Kling Image 4.0 (Native 8K Async + 10-Ref Series) & Recraft V4.1 Editable SVG**: [Kling Image 4.0 Playground & Live Rates](https://brioi.com/en/models/kling-image-4-0/?from=github#playground) · [Kling Image 4.0 Guide](https://brioi.com/en/articles/kling-image-4-0-api/?from=github) · [Recraft V4.1 Vector SVG](https://brioi.com/en/models/recraft-v4-1-vector/?from=github#playground)
- **Live Model Pricing Ledger**: [brioi.com/en/pricing/](https://brioi.com/en/pricing/?from=github) ([中文价格表](https://brioi.com/pricing/?from=github)) · [Cheapest AI API Leaderboard](https://brioi.com/en/pricing/cheapest/?from=github)
- **NEW — Meta Muse Video 2.0 & Image 2.0 Playgrounds**: [Muse Video 2.0 (live per-second rates)](https://brioi.com/en/models/muse-video-2/?from=github#playground) · [Muse Image 2.0 (native 2K, 10 free refs)](https://brioi.com/en/models/muse-image-2/?from=github#playground) · [Muse Video 2.0 vs Seedance 2.5 vs Kling 4.5](https://brioi.com/en/vs/muse-video-2-vs-seedance-2-5/?from=github)
- **NEW — 2026 Codex Pricing & API Breakdown**: [Plus/Pro vs. Codex CLI API Cost (`gpt-6.3-astra` / `gpt-6.2-sol`)](https://brioi.com/en/articles/codex-api-pricing/?from=github)
- **AI Video API Cost Calculator (Muse 2.0 / Kling 4.5 / Seedance 2.5 / HappyWan / Grok 1.5)**: [brioi.com/en/tools/ai-video-api-cost-calculator/](https://brioi.com/en/tools/ai-video-api-cost-calculator/?from=github)
- **AI Image API Pricing Comparison (Muse Image 2.0 / Nano Banana 3 1K–8K / GPT Image 2 / Seedream 5.5)**: [brioi.com/en/tools/ai-image-api-pricing/](https://brioi.com/en/tools/ai-image-api-pricing/?from=github)
- **Claude Pro / Max vs API Break-Even Calculator**: [brioi.com/en/tools/claude-max-vs-api/](https://brioi.com/en/tools/claude-max-vs-api/?from=github)
- **Interactive Tool Config Generators (Claude Code / Cursor / Codex / n8n / LiteLLM / Open WebUI)**: [brioi.com/en/integrations/](https://brioi.com/en/integrations/?from=github)
- **API Error Clinic (429 / 403 / Cache Miss / 504)**: [brioi.com/en/errors/](https://brioi.com/en/errors/?from=github)
- **Live Dataset — Claude Account Survival Telemetry (2,485+ Tracked Accounts)**: [brioi.com/en/articles/claude-ban-stats/](https://brioi.com/en/articles/claude-ban-stats/?from=github)
- **Machine-Readable Specs for AI Agents**: [llms-full.txt (EN)](https://brioi.com/en/llms-full.txt) · [llms-full.txt (ZH)](https://brioi.com/llms-full.txt) · [Live Pricing JSON](https://brioi.com/en/pricing/data.json)

## About Brioi

[Brioi](https://brioi.com/en/?from=github) is an enterprise unified multi-modal AI API gateway (an [OpenRouter alternative](https://brioi.com/en/vs/openrouter/?from=github) supporting frontier LLMs, video, 8K image, and audio models from one pay-as-you-go balance). It exposes OpenAI-compatible (`/v1`), native Anthropic (`/v1/messages`), native Google Gemini (`/v1beta`), async video (`/v1/videos`), async image (`/v1/images/async/generations`), and async audio (`/v1/audios/generations`) endpoints with 0% platform top-up fees on USDT (third-party card gateway fees shown live at checkout), per-key spend caps, commercial invoices/NDAs, and refundable unused balances.

---

## Estimate a workload before you create a key

Run [launch_costs.mjs](examples/launch_costs.mjs) with Node.js 20 or newer. It needs no dependencies or account. Each live run reads the [public Brioi catalog](https://brioi.com/pricing/data.json) once. It never starts a generation.

```sh
node examples/launch_costs.mjs --live
node examples/launch_costs.mjs --live --cny --json
# Repeat a comparison from a saved copy of pricing/data.json
node examples/launch_costs.mjs --file data.json
```

Each row includes a calculator link with the same inputs. Check the catalog timestamp before using an estimate. Saved files preserve a quote, while the linked pages recalculate using the rates they currently display. Your API key group may have a different rate.

| Question | What the example compares |
| --- | --- |
| [GPT-6.3 Astra](https://brioi.com/en/models/gpt-6-3-astra/?from=starter#token-cost-272001-0-4000) | Compare 272,000 and 272,001 input tokens at 4,000 output tokens. The long-context tier applies to the entire request. Cached tokens count toward input length. |
| [MiniMax H3 Max Turbo](https://brioi.com/en/models/minimax-h3-max-turbo/?from=starter#batch-cost-6-10-4) | Generate ten 6-second clips at 480p and remake two or four at 768p. Only the remade clips reach 768p. Compare this with making all ten directly at 768p. |
| [GPT Image 2.5](https://brioi.com/en/models/gpt-image-2-5/?model=gpt-image-2.5-flare&from=starter#image-cost-100-0-0-3000-1000) and [2.6](https://brioi.com/en/models/gpt-image-2-6/?model=gpt-image-2.6-flare&from=starter#image-cost-100-0-0-3000-1000) | Estimate 1,000 one-image requests at two output sizes in tokens. Each request has 100 uncached text tokens and no image input. Flare and Sunburst use separate catalog entries. GIFs are outside this example. |
| [MAGI-2](https://brioi.com/en/models/magi-2/?from=starter#magi-cost-video-10-1) | Compare a 10-second output with and without a video reference in each of two named Brioi groups. Reference footage changes the rate per output second. |


## Budget a team before you create keys

Run [examples/team_budget.mjs](examples/team_budget.mjs) (Node 20+, zero dependencies) to read Brioi's live public rate feed (`https://brioi.com/en/pricing/data.json`) and estimate per-department or per-studio spend plus recommended per-key caps (default 20% headroom). It never calls a model or requires an account.

```sh
node examples/team_budget.mjs examples/plans/departments.json
node examples/team_budget.mjs examples/plans/video-studio.json --headroom 1.25
```

- Full procurement checklist: [AI API Procurement Checklist](https://brioi.com/en/articles/enterprise-ai-api-procurement-checklist/?from=github)
- Studio episode budgeting: [AI Drama Production Cost](https://brioi.com/en/articles/ai-drama-cost/?from=github)
- Coding plan vs. API comparison: [Best AI Coding Plans (2026)](https://brioi.com/en/articles/best-ai-coding-plans/?from=github)
- Managed gateway vs. proxy comparison: [LiteLLM Alternatives (2026)](https://brioi.com/en/articles/litellm-alternatives/?from=github)

## What's Included

| File | What It Does | Docs / Model Specs |
| --- | --- | --- |
| `examples/kling_image_4_0.py` | **Kling Image 4.0** async native `2k`/`4k`/`8k` generation, up to 10 JPEG/PNG reference images (billed once per request), and coherent `result_type="series"` batches (`--dry-run` reads live Brioi JSON catalog) | [Kling Image 4.0 Docs](https://brioi.com/en/docs/kling-image-4-0-image-generation-editing/?from=github) · [Pricing & Setup Guide](https://brioi.com/en/articles/kling-image-4-0-api/?from=github) |
| `examples/recraft_v4_1_vector.py` | **Recraft V4.1 Vector** async text-to-editable-SVG generator across 5 aspect ratios | [Recraft V4.1 Docs](https://brioi.com/en/docs/recraft-v4-1-vector-svg-generation/?from=github) · [SVG Guide](https://brioi.com/en/articles/recraft-v4-1-vector-api/?from=github) |
| `examples/muse_2_video_and_image.py` | **Meta Muse Video 2.0** (`Muse` Economy output-only vs. `Muse \| Official` C2PA + `21:9` edit, 4–30s, `edit` & `previous_video`, failed-job auto-refund) & **Muse Image 2.0** (native 2K, up to 10 free ref images) | [Muse Video 2.0 Docs](https://brioi.com/en/docs/muse-video-2/?from=github) · [Muse 2 Guide](https://brioi.com/en/articles/muse-2-api/?from=github) · [Muse Video 2.0 vs Seedance 2.5](https://brioi.com/en/vs/muse-video-2-vs-seedance-2-5/?from=github) |
| `examples/kling_4_5_draft_finalize.py` | **Kling 4.5 Preview** 3–45s native-audio `480p` draft + optional 24h `POST /v1/videos/{id}/finalize` `1080p` upscale (`Kling \| Official`) and `1–9`/`1–10` multi-image references | [Kling 4.5 Docs](https://brioi.com/en/docs/kling-4-5-preview-video-generation/?from=github) · [Model & Calculator](https://brioi.com/en/models/kling-4-5-preview/?from=github) |
| `examples/nano_banana_3_8k.py` | Synchronous **Nano Banana 3** (1K draft → 8K final) via native Gemini `generateContent` with 3-step image extraction & 8K `inlineData` base64 handling | [Nano Banana 3 Guide](https://brioi.com/en/articles/nano-banana-3-api/?from=github) · [Nano Banana 3 vs GPT Image 2](https://brioi.com/en/vs/nano-banana-3-vs-gpt-image-2-vs-seedream-5-5/?from=github) |
| `examples/new_video_models.py` | Unified async `/v1/videos` runner switching cleanly across **HappyWan / Prime** (45s), **Grok Imagine Video 1.5** (1080p audio), **Seedance 2.5 Flash**, and **Kling 4.0** | [HappyWan vs Seedance 2.5](https://brioi.com/en/vs/happywan-vs-seedance-2-5-vs-wan-3-0/?from=github) · [Grok 1.5 vs Seedance 2.5](https://brioi.com/en/vs/grok-imagine-1-5-vs-seedance-2-5-vs-kling-4-0/?from=github) |
| `examples/seed_audio_1_5.py` | Async `/v1/audios/generations` examples for **Seed Audio 1.5**: voice/SFX synthesis, 6-track stem separation, and video dubbing | [Seed Audio 1.5 Guide](https://brioi.com/en/articles/seed-audio-1-5-api/?from=github) · [Model Specs](https://brioi.com/en/models/seed-audio-1-5/?from=github) |
| `examples/claude_code_setup.sh` | Configures **Claude Code CLI** (`~/.claude/settings.json`) or **OpenAI Codex CLI** (`~/.codex/config.toml`) in one command | [Claude Code Guide](https://brioi.com/en/integrations/claude-code/?from=github) · [Codex Guide](https://brioi.com/en/integrations/codex/?from=github) |
| `examples/tiered_llm_router.py` | Routes across `claude-sonnet-5-5`, `gpt-6.2-sol`, `qwen4-max` (1M), `minimax-m4` (1M), and `deepseek-v4-pro` | [Qwen 4 Max Guide](https://brioi.com/en/articles/qwen-4-max-api/?from=github) · [MiniMax M4 Guide](https://brioi.com/en/articles/minimax-m4-api/?from=github) |
| `examples/seedance_video.py` | Proper async submit + status polling for **Seedance 2.5**, **MAGI-2**, **Sora**, and **Wan 3.0** (avoids HTTP 504 timeouts) | [Seedance 2.5 Specs](https://brioi.com/en/models/seedance-2-5/?from=github) · [Video Timeout Fix](https://brioi.com/en/errors/seedance-video-timeout/?from=github) |
| `examples/bulk_image_ab.mjs` | Runs the same prompt across **GPT Image 2**, **Nano Banana Pro**, and **Seedream 5.5** in parallel | [Image Pricing Calculator](https://brioi.com/en/tools/ai-image-api-pricing/?from=github) |
| `workflows/n8n-ai-short-drama.json` | Importable **n8n** workflow chaining script JSON → keyframe image → async video + polling | [n8n Integration Guide](https://brioi.com/en/integrations/n8n/?from=github) |

---

## Run examples that call a model

The following examples can incur charges. Check the selected model and how many requests a script makes before running it. Set `BRIOI_API_KEY` in your shell for scripts that read environment variables.

1. Copy `.env.example` to `.env` and add your API key from [vip.brioi.com](https://vip.brioi.com/sign-up?aff=TgfQ):
   ```bash
   cp .env.example .env
   ```
2. Run any example:
   ```bash
   pip install requests openai

   # Kling Image 4.0 native 8K or 4-image coherent series (--dry-run inspects live rates & payload without billing)
   python3 examples/kling_image_4_0.py --resolution 8k --aspect-ratio 16:9 --dry-run
   python3 examples/kling_image_4_0.py --result-type series -n 4 --resolution 2k --ref-image https://example.com/mug.png --dry-run

   # Recraft V4.1 Vector native editable SVG
   python3 examples/recraft_v4_1_vector.py --aspect-ratio 1:1 --dry-run

   # Meta Muse Video 2.0 (21:9 audiovisual; Muse Economy output-only or Muse | Official C2PA) & Muse Image 2.0 (native 2K)
   python3 examples/muse_2_video_and_image.py --mode video --duration 5 --aspect-ratio 21:9
   python3 examples/muse_2_video_and_image.py --mode image --aspect-ratio 16:9

   # Kling 4.5 Preview 480p draft (+ --finalize-1080p in Kling | Official, or --ref-image for multi-image)
   python3 examples/kling_4_5_draft_finalize.py --duration 5 --resolution 480p

   # Nano Banana 3 synchronous 1K -> 8K generation (native Gemini generateContent)
   python3 examples/nano_banana_3_8k.py

   # Unified async video runner (HappyWan / Grok Imagine 1.5 / Seedance 2.5 Flash)
   python3 examples/new_video_models.py --model grok-imagine-video-1.5 --resolution 1080p --duration 6

   # Seed Audio 1.5 async speech / 6-stem separation / video dubbing
   python3 examples/seed_audio_1_5.py
   ```

## Protocol Endpoints

- **OpenAI-compatible (Chat / Responses / Images / Video)**: `https://vip.brioi.com/v1`
- **Native Anthropic (`/v1/messages`, preserves Prompt Caching — supports Claude 5.6 / 5.5, Qwen 4 Max & MiniMax M4)**: `https://vip.brioi.com`
- **Native Google Gemini (`/v1beta` — supports Gemini 4 & Nano Banana 3 1K–8K sync)**: `https://vip.brioi.com`
- **Async Image Generation & Multi-Ref Edits (Kling Image 4.0 2K/4K/8K, Recraft V4.1 SVG, Muse Image 2.0, GPT Image 2/2.6)**: `https://vip.brioi.com/v1/images/async/generations` & `/v1/images/async/edits`
- **Midjourney Async REST (all 13 actions: Imagine 2×2, U1–U4 Upscale, V1–V4 Variation, Blend, Describe, Vary Region Inpaint, Zoom, Pan, Modal)**: `https://vip.brioi.com/mj/submit/{imagine,action,blend,describe,modal}`
- **Async Audio Generation (Seed Audio 1.5)**: `https://vip.brioi.com/v1/audios/generations`
- **Free Direct Media Upload (50 MiB image/audio, 200 MiB video, 20h HTTPS link)**: `https://vip.brioi.com/v1/media/upload`
- **Full API Docs**: [brioi.com/en/docs/](https://brioi.com/en/docs/?from=github)

## License

MIT
