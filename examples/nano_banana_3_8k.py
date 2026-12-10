#!/usr/bin/env python3
"""Nano Banana 3 (1K-8K) synchronous generation via Brioi native Gemini generateContent.

Demonstrates:
1. Two-stage budget control (iterate at 1K, render final at 2K/4K/8K).
2. 8K reference image rule (must use inlineData base64, never fileData URL).
3. Three-step response image extraction (inlineData -> fileData -> Markdown URL) with dedupe.
4. Timeout safety (180s+ timeout, log X-Oneapi-Request-Id instead of blind retries).

Live tier rates & specs: https://brioi.com/en/articles/nano-banana-3-api/?from=github
"""

import base64
import os
import re
import sys
from pathlib import Path
import requests

API_KEY = os.environ.get("BRIOI_API_KEY", "").strip()
ENDPOINT = "https://vip.brioi.com/v1beta/models/nano-banana-3:generateContent"


def generate_nano_banana_3(
    prompt: str,
    image_size: str = "2K",
    aspect_ratio: str = "3:4",
    ref_image_path: str | None = None,
    out_prefix: str = "nano_banana_3_out",
) -> list[str]:
    if not API_KEY:
        raise SystemExit("Set BRIOI_API_KEY first (get one at https://vip.brioi.com/sign-up?aff=TgfQ)")

    size_upper = image_size.upper()
    if size_upper not in {"1K", "2K", "4K", "8K"}:
        raise ValueError("image_size must be one of 1K, 2K, 4K, 8K (uppercase K required)")

    parts: list[dict] = [{"text": prompt}]
    if ref_image_path:
        raw_bytes = Path(ref_image_path).read_bytes()
        # 8K only accepts inlineData base64 (without data:image/...;base64, prefix)
        mime = "image/png" if ref_image_path.lower().endswith(".png") else "image/jpeg"
        parts.append({
            "inlineData": {
                "mimeType": mime,
                "data": base64.b64encode(raw_bytes).decode("ascii"),
            }
        })

    payload = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"imageSize": size_upper, "aspectRatio": aspect_ratio},
        },
    }

    resp = requests.post(
        ENDPOINT,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json=payload,
        timeout=240,  # 4K/8K sync renders need >=180s timeout; do NOT blindly auto-retry timeouts
    )
    req_id = resp.headers.get("X-Oneapi-Request-Id", "")
    if not resp.ok:
        raise RuntimeError(f"HTTP {resp.status_code} (req_id={req_id}): {resp.text[:400]}")

    data = resp.json()
    saved: list[str] = []
    seen_urls: set[str] = set()
    idx = 0

    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            if "inlineData" in part and part["inlineData"].get("data"):
                ext = "png" if "png" in part["inlineData"].get("mimeType", "png") else "jpg"
                out_file = f"{out_prefix}_{size_upper}_{idx}.{ext}"
                Path(out_file).write_bytes(base64.b64decode(part["inlineData"]["data"]))
                saved.append(out_file)
                idx += 1
            elif "fileData" in part and part["fileData"].get("fileUri"):
                url = part["fileData"]["fileUri"]
                if url not in seen_urls:
                    seen_urls.add(url)
                    out_file = f"{out_prefix}_{size_upper}_{idx}.png"
                    Path(out_file).write_bytes(requests.get(url, timeout=60).content)
                    saved.append(out_file)
                    idx += 1
            elif "text" in part:
                for url in re.findall(r"!\[[^\]]*\]\((https?://[^)]+)\)", part["text"]):
                    if url not in seen_urls:
                        seen_urls.add(url)
                        out_file = f"{out_prefix}_{size_upper}_{idx}.png"
                        Path(out_file).write_bytes(requests.get(url, timeout=60).content)
                        saved.append(out_file)
                        idx += 1

    print(f"[req_id={req_id}] Saved {len(saved)} image(s): {saved}")
    return saved


if __name__ == "__main__":
    tier = sys.argv[1] if len(sys.argv) > 1 else "1K"
    generate_nano_banana_3(
        prompt="Matte amber glass perfume bottle on honed white travertine stone, soft natural daylight, editorial studio photography, no text",
        image_size=tier,
        aspect_ratio="3:4",
    )
