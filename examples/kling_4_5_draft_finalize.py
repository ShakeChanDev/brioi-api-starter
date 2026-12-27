#!/usr/bin/env python3
"""
Kuaishou Kling 4.5 Preview (kling-4.5-preview) 480p Draft -> 1080p Finalize & Multi-Image Reference on Brioi.

- Supports 3-45s native-audio shots (4-45s recommended for Kling frame mode) and multi-image
  references (1-9 distinct JPG/PNG across all ratios with no surcharge in Kling | Official;
  1-10 images in Kling, with 7-10 images in 16:9).
- In Kling | Official, completed text/keyframe 480p drafts return metadata.draft.finalizable = true
  and can be upscaled once via POST /v1/videos/{task_id}/finalize within 24 hours (for 1080p
  multi-image outputs, submit resolution="1080p" directly).
- Shared pay-as-you-go multi-model balance; failed async tasks and 400 rejections auto-refund in full.
- Live rates & calculator: https://brioi.com/en/models/kling-4-5-preview/?from=github#playground
- API docs: https://brioi.com/en/docs/kling-4-5-preview-video-generation/?from=github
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
            raise RuntimeError(f"Video task failed (auto-refunded in full): {data.get('error')}")


def main():
    parser = argparse.ArgumentParser(description="Kling 4.5 Preview 480p draft, 1080p finalize, or multi-image reference")
    parser.add_argument("--prompt", default="Morning mist over an ancient stone bridge, slow dolly-in as a traveler walks across with a lantern, soft rain and footsteps")
    parser.add_argument("--duration", type=int, default=5, help="3-45s (4-45s recommended for Kling frame mode)")
    parser.add_argument("--resolution", choices=["480p", "1080p"], default="480p")
    parser.add_argument("--aspect-ratio", default="16:9")
    parser.add_argument("--ref-image", action="append", default=[], help="Multi-image reference URL (1-9 in Kling | Official; 1-10 in Kling)")
    parser.add_argument("--finalize-1080p", action="store_true", help="Upscale a finalizable text/keyframe 480p draft (Kling | Official)")
    args = parser.parse_args()

    payload = {
        "model": "kling-4.5-preview",
        "prompt": args.prompt,
        "resolution": args.resolution,
        "duration": args.duration,
        "aspect_ratio": args.aspect_ratio,
    }
    if args.ref_image:
        payload["ref"] = [{"type": "image", "role": "reference_image", "url": u} for u in args.ref_image[:10]]

    r = requests.post(f"{BASE_URL}/v1/videos", headers=headers(), json=payload, timeout=30)
    r.raise_for_status()
    task_id = r.json()["id"]
    print(f"[kling-4.5-preview] submitted {args.resolution} task_id={task_id} (ref_images={len(args.ref_image)})")
    result = poll_video(task_id)
    video_url = result.get("result_url") or (result.get("metadata") or {}).get("url")
    print(f"[kling-4.5-preview] {args.resolution} ready -> {video_url}")

    draft_meta = (result.get("metadata") or {}).get("draft") or {}
    if args.finalize_1080p and not args.ref_image and args.resolution == "480p" and draft_meta.get("finalizable"):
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
