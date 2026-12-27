#!/usr/bin/env python3
"""
Recraft V4.1 Vector (recraftv4_1_vector) Native Editable SVG Generation on Brioi.

Zero external dependencies (Python 3 stdlib only).
- Generates clean, editable .svg vector geometry directly from text (no raster-to-SVG tracing).
- Supports 5 aspect ratios: 1:1, 16:9, 9:16, 4:3, 3:4 (omit pixel size; text-to-SVG only; n=1).
- Live rates & playground: https://brioi.com/en/models/recraft-v4-1-vector/?from=github#playground
- API docs: https://brioi.com/en/docs/recraft-v4-1-vector-svg-generation/?from=github
"""

import argparse
import json
import os
import sys
import time
import urllib.request

BASE_URL = os.environ.get("BRIOI_BASE_URL", "https://vip.brioi.com")
API_KEY = os.environ.get("BRIOI_API_KEY", "")


def http_json(method: str, url: str, payload=None):
    if not API_KEY:
        sys.exit("Set BRIOI_API_KEY first (get a key at https://vip.brioi.com/sign-up?aff=TgfQ)")
    hdrs = {"Authorization": f"Bearer {API_KEY}", "User-Agent": "brioi-api-starter/1.0"}
    data = None
    if payload is not None:
        hdrs["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Recraft V4.1 Vector async editable SVG generator")
    parser.add_argument("--prompt", default="A minimalist hummingbird and flower logo. Flat teal and orange shapes on white, no text.")
    parser.add_argument("--aspect-ratio", default="1:1", choices=["1:1", "16:9", "9:16", "4:3", "3:4"])
    parser.add_argument("--dry-run", action="store_true", help="Print endpoint and JSON payload without calling the API")
    args = parser.parse_args()

    payload = {
        "model": "recraftv4_1_vector",
        "prompt": args.prompt,
        "aspect_ratio": args.aspect_ratio,
        "n": 1,
    }
    if args.dry_run:
        print(f"POST {BASE_URL}/v1/images/async/generations")
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    res = http_json("POST", f"{BASE_URL}/v1/images/async/generations", payload=payload)
    task_id = res["task_id"]
    print(f"[recraftv4_1_vector] submitted task_id={task_id}")
    while True:
        time.sleep(5)
        data = http_json("GET", f"{BASE_URL}/v1/images/async/generations/{task_id}")
        print(f"  [{task_id}] status={data.get('status')}")
        if data.get("status") == "SUCCESS":
            for img in data.get("images") or []:
                print(f"  svg[{img.get('index')}]: {img.get('url')}")
            return
        if data.get("status") == "FAILURE":
            raise RuntimeError(f"SVG task failed (auto-refunded): {data.get('fail_reason')}")


if __name__ == "__main__":
    main()
