#!/usr/bin/env python3
"""Unified async /v1/videos runner for HappyWan, Grok Imagine Video 1.5, Seedance 2.5 Flash & Kling 4.0.

Switch between Alibaba HappyWan (up to 45s), xAI Grok Imagine Video 1.5 (1-15s native audio),
ByteDance Seedance 2.5 / Flash, and Kuaishou Kling 4.0 by changing only --model.

Live per-second calculator: https://brioi.com/en/tools/ai-video-api-cost-calculator/?from=github
"""

import argparse
import os
import time
import requests

API_KEY = os.environ.get("BRIOI_API_KEY", "").strip()
BASE = "https://vip.brioi.com/v1/videos"


def run_video_job(model: str, prompt: str, resolution: str, duration: int, aspect_ratio: str) -> str:
    if not API_KEY:
        raise SystemExit("Set BRIOI_API_KEY first (get one at https://vip.brioi.com/sign-up?aff=TgfQ)")

    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    body = {
        "model": model,
        "prompt": prompt,
        "resolution": resolution,
        "duration": duration,
        "aspect_ratio": aspect_ratio,
    }
    created = requests.post(BASE, headers=headers, json=body, timeout=60)
    created.raise_for_status()
    task = created.json()
    task_id = task.get("id") or task.get("task_id")
    print(f"Submitted model={model} task_id={task_id} ({resolution}, {duration}s)")

    while True:
        time.sleep(10)
        poll = requests.get(f"{BASE}/{task_id}", headers={"Authorization": f"Bearer {API_KEY}"}, timeout=30)
        poll.raise_for_status()
        state = poll.json()
        status = state.get("status")
        print(f"  status={status} progress={state.get('progress')}")
        if status == "completed":
            url = (state.get("metadata") or {}).get("url") or state.get("video_url")
            print(f"Done: {url}")
            return str(url)
        if status == "failed":
            raise RuntimeError(f"Task failed (auto-refunded): {state.get('error')}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="grok-imagine-video-1.5", help="happywan | happywan-prime | grok-imagine-video-1.5 | seedance-2-5-flash | kling-4.0")
    p.add_argument("--prompt", default="Rain-lit neon alley at night, smooth slow dolly forward, soft rain ambience")
    p.add_argument("--resolution", default="1080p")
    p.add_argument("--duration", type=int, default=6)
    p.add_argument("--aspect-ratio", default="16:9")
    args = p.parse_args()
    run_video_job(args.model, args.prompt, args.resolution, args.duration, args.aspect_ratio)
