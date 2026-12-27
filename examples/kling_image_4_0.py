#!/usr/bin/env python3
"""
Kuaishou Kling Image 4.0 (kling-image-4.0) Native 2K/4K/8K & Multi-Reference Series on Brioi.

Zero external dependencies (Python 3 stdlib only).
- Supports native 2k (default), 4k, and 8k async outputs with hosted HTTPS URLs (no base64-only 8K limit).
- Accepts up to 10 JPEG/PNG reference images (>=300x300 px, <=40 MP, <=20 MB; WebP rejected).
- Reference images are billed ONCE per request, NOT multiplied by output count n (1/2/4).
- Supports result_type="single" (n in {1, 2, 4}) and result_type="series" (n in {2, 4}) for consistent brand sets.
- Always poll edits at GET /v1/images/async/edits/{task_id} (polling /generations/{id} returns 404).
- Live rates & browser playground: https://brioi.com/en/models/kling-image-4-0/?from=github#playground
- API docs: https://brioi.com/en/docs/kling-image-4-0-image-generation-editing/?from=github
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.request

BASE_URL = os.environ.get("BRIOI_BASE_URL", "https://vip.brioi.com")
API_KEY = os.environ.get("BRIOI_API_KEY", "")
CATALOG_URL = "https://brioi.com/en/pricing/data.json"
LIVE_API_PRICING_URL = "https://vip.brioi.com/api/pricing"


def http_json(method: str, url: str, payload=None, auth=False):
    hdrs = {"User-Agent": "brioi-api-starter/1.0"}
    if auth:
        if not API_KEY:
            sys.exit("Set BRIOI_API_KEY first (get a key at https://vip.brioi.com/sign-up?aff=TgfQ)")
        hdrs["Authorization"] = f"Bearer {API_KEY}"
    data = None
    if payload is not None:
        hdrs["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_live_estimate(resolution: str, n: int, ref_count: int):
    """Fetch live public rates from Brioi's JSON catalog (no API key required)."""
    try:
        data = http_json("GET", CATALOG_URL)
        row = next((m for m in data.get("models", []) if m.get("id") == "kling-image-4.0"), None)
        if not row:
            return None
        usd_rate = float(data.get("usdExchangeRate") or 6.67)
        tiers_cny = {t["label"].lower(): float(t["priceCny"]) for t in (row.get("perCallTiersCny") or [])}
        tiers_usd = {t["label"].lower(): float(t["priceUsd"]) for t in (row.get("perCallTiersUsd") or [])}
        tier_cny = tiers_cny.get(resolution.lower(), float(row.get("perCallCny") or 0))
        tier_usd = tiers_usd.get(resolution.lower(), round(tier_cny / usd_rate, 4))
        ref_cny = 0.0
        if ref_count > 0:
            try:
                live = http_json("GET", LIVE_API_PRICING_URL)
                m_row = next((m for m in live.get("data", []) if m.get("model_name") == "kling-image-4.0"), None)
                m_ref = re.search(r'u\(\s*"ref_image_count"\s*\)\s*\*\s*([0-9.]+)', (m_row or {}).get("billing_expr") or "")
                if m_ref:
                    ref_cny = float(m_ref.group(1))
            except Exception:
                pass
        ref_usd = round(ref_cny / usd_rate, 4)
        total_cny = tier_cny * n + ref_cny * ref_count
        total_usd = tier_usd * n + (ref_cny / usd_rate) * ref_count
        return {
            "asOf": data.get("asOfDate"),
            "tierUsd": round(tier_usd, 4),
            "refUsd": ref_usd,
            "totalUsd": round(total_usd, 4),
            "totalCny": round(total_cny, 4),
        }
    except Exception:
        return None


def poll_image(endpoint: str, task_id: str):
    while True:
        time.sleep(5)
        data = http_json("GET", f"{BASE_URL}{endpoint}/{task_id}", auth=True)
        status = data.get("status")
        print(f"  [{task_id}] status={status} progress={data.get('progress')}")
        if status == "SUCCESS":
            return data
        if status == "FAILURE":
            raise RuntimeError(f"Image task failed (auto-refunded in full): {data.get('fail_reason')}")


def main():
    parser = argparse.ArgumentParser(description="Kling Image 4.0 async 2K/4K/8K generation & 10-ref coherent series")
    parser.add_argument("--prompt", default="Aerial golden-hour photograph of Florence Ponte Vecchio, crisp rooftop tiles, medium-format natural light")
    parser.add_argument("--resolution", choices=["2k", "4k", "8k"], default="2k")
    parser.add_argument("--aspect-ratio", default="16:9", choices=["auto", "1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3", "21:9"])
    parser.add_argument("--result-type", choices=["single", "series"], default="single")
    parser.add_argument("-n", type=int, default=1, choices=[1, 2, 4])
    parser.add_argument("--ref-image", action="append", default=[], help="Public HTTPS JPEG/PNG reference image URL (up to 10)")
    parser.add_argument("--dry-run", action="store_true", help="Print endpoint, payload, and live catalog estimate without calling the API")
    args = parser.parse_args()

    if args.result_type == "series" and args.n not in (2, 4):
        sys.exit('Validation error: result_type="series" only accepts -n 2 or -n 4')
    refs = args.ref_image[:10]
    endpoint = "/v1/images/async/edits" if refs else "/v1/images/async/generations"

    payload = {
        "model": "kling-image-4.0",
        "prompt": args.prompt,
        "resolution": args.resolution,
        "aspect_ratio": args.aspect_ratio,
        "result_type": args.result_type,
        "n": args.n,
    }
    if refs:
        payload["images"] = refs

    est = fetch_live_estimate(args.resolution, args.n, len(refs))
    if args.dry_run:
        print(f"POST {BASE_URL}{endpoint}")
        print(f"POLL GET {BASE_URL}{endpoint}/{{task_id}}")
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        if est:
            print(f"Live estimate ({est['asOf']}): ~${est['totalUsd']} (¥{est['totalCny']}) "
                  f"[{args.n}x {args.resolution.upper()} @ ${est['tierUsd']} + {len(refs)} refs @ ${est['refUsd']} once]")
        return

    res = http_json("POST", f"{BASE_URL}{endpoint}", payload=payload, auth=True)
    task_id = res["task_id"]
    print(f"[kling-image-4.0] submitted {args.resolution} {args.result_type} n={args.n} refs={len(refs)} task_id={task_id}")
    result = poll_image(endpoint, task_id)
    for img in result.get("images") or []:
        print(f"  image[{img.get('index')}]: {img.get('url')}")


if __name__ == "__main__":
    main()
