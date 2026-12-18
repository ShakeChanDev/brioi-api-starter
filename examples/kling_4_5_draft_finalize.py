#!/usr/bin/env python3
"""
Kuaishou Kling 4.5 Preview (kling-4.5-preview) 480p Draft -> 1080p Finalize workflow on Brioi.

- Supports 4-45s native-audio shots (3-45s in Kling | Official) and up to 22,000-char prompts.
- In the Kling | Official group, completed 480p drafts return metadata.draft.finalizable = true
  and can be upscaled via POST /v1/videos/{task_id}/finalize within 24 hours.
- Live rates & Playground: https://brioi.com/en/models/kling-4-5-preview/?from=github#playground
"""

import argparse
import os
import sys
import time
import requests

BASE_URL = os.environ.get("BRIOI_BASE_URL", "https://vip.brioi.com")
API_KEY = os.environ.get("BRIOI_API_KEY", "")


def headers():
    if not API_KEY:
        sys.exit("Set BRIOI_API_KEY first (get a key at https://vip.brioi.com/sign-up?aff=TgfQ)")
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def poll_video(task_id: str):
    while True:
        time.sleep(5)
        r = requests.get(f"{BASE_URL}/v1/videos/{task_id}", headers=headers(), timeout=30)
        r.raise_for_status()
        data = r.json()
        status = data.get("status")
        print(f"  [{task_id}] status={status} progress={data.get('progress')}")
        if status == "completed":
            return data
        if status == "failed":
            raise RuntimeError(f"Video task failed (auto-refunded): {data.get('error')}")


def main():
    parser = argparse.ArgumentParser(description="Kling 4.5 Preview 480p draft + optional 1080p finalize")
    parser.add_argument("--prompt", default="Morning mist over an ancient stone bridge, slow dolly-in as a traveler walks across with a lantern, soft rain and footsteps")
    parser.add_argument("--duration", type=int, default=5, help="4-45s (3-45s in Kling | Official)")
    parser.add_argument("--resolution", choices=["480p", "1080p"], default="480p")
    parser.add_argument("--aspect-ratio", default="16:9")
    parser.add_argument("--finalize-1080p", action="store_true", help="Upscale a finalizable 480p draft (Kling | Official)")
    args = parser.parse_args()

    r = requests.post(
        f"{BASE_URL}/v1/videos",
        headers=headers(),
        json={
            "model": "kling-4.5-preview",
            "prompt": args.prompt,
            "resolution": args.resolution,
            "duration": args.duration,
            "aspect_ratio": args.aspect_ratio,
        },
        timeout=30,
    )
    r.raise_for_status()
    task_id = r.json()["id"]
    print(f"[kling-4.5-preview] submitted {args.resolution} task_id={task_id}")
    result = poll_video(task_id)
    video_url = result.get("result_url") or (result.get("metadata") or {}).get("url")
    print(f"[kling-4.5-preview] {args.resolution} ready -> {video_url}")

    draft_meta = (result.get("metadata") or {}).get("draft") or {}
    if args.finalize_1080p and args.resolution == "480p" and draft_meta.get("finalizable"):
        fin = requests.post(
            f"{BASE_URL}/v1/videos/{task_id}/finalize",
            headers=headers(),
            json={"resolution": "1080p"},
            timeout=30,
        )
        fin.raise_for_status()
        fin_id = fin.json()["id"]
        print(f"[kling-4.5-preview] submitted 1080p finalize task_id={fin_id}")
        fin_res = poll_video(fin_id)
        fin_url = fin_res.get("result_url") or (fin_res.get("metadata") or {}).get("url")
        print(f"[kling-4.5-preview] 1080p finalized -> {fin_url}")


if __name__ == "__main__":
    main()
