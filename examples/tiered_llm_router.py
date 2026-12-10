"""
Tiered Multi-Model LLM Router Example
Routes requests by task complexity and context window to reduce monthly token spend 40-60%
while keeping frontier quality where it matters.

Live rates: https://brioi.com/en/pricing/?from=github
Cost calculator: https://brioi.com/en/tools/cost-calculator/?from=github
"""

import os
from openai import OpenAI

TIER_MODELS = {
    "cheap": "claude-haiku-5-5",       # Triage, tagging, bulk extraction (alt: gpt-6-luna)
    "budget_1m": "minimax-m4",         # High-volume 1M-context RAG & batch QA (6% cache reads)
    "long_ctx": "qwen4-max",           # 1M-context multilingual synthesis & structured output (5% cache reads)
    "reasoning": "deepseek-v4-pro",    # High-value reasoning & code review
    "balanced": "claude-sonnet-5-5",   # Daily coding & synthesis (alt: gpt-6.2-sol)
    "flagship": "claude-opus-5-5",     # Complex architecture & refactors (alt: gpt-6.2-astra)
    "multimodal": "gemini-4-neon",     # Native multimodal comprehension
}


def ask(prompt: str, tier: str = "balanced") -> str:
    client = OpenAI(
        base_url=os.environ.get("BRIOI_BASE_URL", "https://vip.brioi.com/v1"),
        api_key=os.environ["BRIOI_API_KEY"],
        max_retries=3,
    )
    model = TIER_MODELS[tier]
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return f"[{model}] {resp.choices[0].message.content}"


if __name__ == "__main__":
    print(ask("Classify sentiment as positive/neutral/negative: 'Latency dropped 35% after routing switch.'", tier="cheap"))
    print(ask("Summarize the key trade-offs of prompt caching in 1M-context RAG pipelines in 3 bullets.", tier="budget_1m"))
    print(ask("Write a concise exponential backoff helper in Python for HTTP 429.", tier="balanced"))
