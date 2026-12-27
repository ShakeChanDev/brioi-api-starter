#!/usr/bin/env python3
"""
Meta Muse Video 2.0 (muse-video-2.0) & Muse Image 2.0 (muse-image-2.0) on Brioi (brioi.com).

Two public pay-as-you-go service groups on one shared multi-model balance (no monthly seat fee):
- Muse (Economy): bills requested output seconds only (0 input-second charge for reference images,
  reference videos, previous_video, or reference audio); supports 4-30s, 21:9 generation, 5-ratio
  editing, and director controls (C2PA signature retention not guaranteed).
- Muse | Official (Official Stable): bills output seconds + reference-video input seconds
  (including previous_video and edit source clips; pre-reserves up to 30 input seconds and
  auto-refunds unused reservation on completion); preserves Meta's official C2PA signature on
  standard generation and supports 21:9 video editing (~2-3 min render).
- Shared across both groups: reference images and reference audio add 0 input seconds, and failed
  async jobs or 400 validation rejections are unbilled / automatically refunded in full.
- muse-image-2.0 bills per native 2K image with up to 10 free reference images, no visible
  watermark, and both sync (/v1/images/generations) and async endpoints.

Live public pricing JSON (no API key required): https://brioi.com/pricing/data.json
API docs: https://brioi.com/en/docs/muse-video-2/?from=github
Interactive Playgrounds:
  - https://brioi.com/en/models/muse-video-2/?from=github#playground
  - https://brioi.com/en/models/muse-image-2/?from=github#playground
"""

import argparse
import os
import sys
import time
import requests

BASE_URL = os.environ.get("BRIOI_BASE_URL", "https://vip.brioi.com")
API_KEY = os.environ.get("BRIOI_API_KEY", "")


def require_key():
    if not API_KEY:
        sys.exit("Set BRIOI_API_KEY first (get a key at https://vip.brioi.com/sign-up?aff=TgfQ)")
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def generate_muse_image_2(prompt: str, aspect_ratio: str = "16:9", ref_images: list[str] | None = None):
    """Submit an async native-2K Muse Image 2.0 generation or multi-reference edit (up to 10 refs)."""
    headers = require_key()
    payload = {
        "model": "muse-image-2.0",
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "n": 1,
    }
    if ref_images:
        payload["images"] = ref_images[:10]

    r = requests.post(f"{BASE_URL}/v1/images/async/generations", headers=headers, json=payload, timeout=30)
    r.raise_for_status()
    task_id = r.json()["id"]
    print(f"[muse-image-2.0] submitted task_id={task_id}")

    while True:
        time.sleep(3)
        poll = requests.get(f"{BASE_URL}/v1/images/async/generations/{task_id}", headers=headers, timeout=30)
        poll.raise_for_status()
        data = poll.json()
        status = data.get("status")
        print(f"  status={status}")
        if status == "completed":
            url = (data.get("data") or [{}])[0].get("url") or (data.get("metadata") or {}).get("url")
            print(f"[muse-image-2.0] done -> {url}")
            return url
        if status == "failed":
            raise RuntimeError(f"muse-image-2.0 failed (auto-refunded in full): {data.get('error')}")


def generate_muse_video_2(
    prompt: str,
    duration: int = 5,
    aspect_ratio: str = "21:9",
    ref_images: list[str] | None = None,
    ref_videos: list[str] | None = None,
    ref_audio: list[str] | None = None,
    previous_video: str | None = None,
    edit_mode: bool = False,
    mute_voice: bool = False,
):
    """Submit a Muse Video 2.0 async audiovisual job (4-30s, generation/edit/continuation)."""
    headers = require_key()
    refs = []
    for url in (ref_images or [])[:20]:
        refs.append({"type": "image", "url": url})
    for url in (ref_videos or [])[:5]:
        refs.append({"type": "video", "url": url})
    if previous_video and not edit_mode:
        refs.append({"type": "video", "role": "previous_video", "url": previous_video})
    for url in (ref_audio or [])[:5]:
        refs.append({"type": "audio", "url": url})

    payload = {
        "model": "muse-video-2.0",
        "prompt": prompt,
        "duration": max(4, min(30, int(duration))),
        "aspect_ratio": aspect_ratio,
    }
    if edit_mode:
        payload["reference_task_type"] = "edit"
    if refs:
        payload["ref"] = refs
    if mute_voice and not edit_mode:
        payload["mute_voice"] = True

    r = requests.post(f"{BASE_URL}/v1/videos", headers=headers, json=payload, timeout=30)
    r.raise_for_status()
    task_id = r.json()["id"]
    print(f"[muse-video-2.0] submitted task_id={task_id} (duration={payload['duration']}s, ratio={aspect_ratio}, edit={edit_mode})")

    while True:
        time.sleep(5)
        poll = requests.get(f"{BASE_URL}/v1/videos/{task_id}", headers=headers, timeout=30)
        poll.raise_for_status()
        data = poll.json()
        status = data.get("status")
        print(f"  status={status} progress={data.get('progress')}")
        if status == "completed":
            url = data.get("result_url") or (data.get("metadata") or {}).get("url")
            print(f"[muse-video-2.0] done -> {url}")
            return url
        if status == "failed":
            raise RuntimeError(f"muse-video-2.0 failed (auto-refunded in full): {data.get('error')}")


def main():
    parser = argparse.ArgumentParser(description="Run Meta Muse Video 2.0 or Muse Image 2.0 via Brioi API")
    parser.add_argument("--mode", choices=["video", "image"], default="video")
    parser.add_argument("--prompt", default="Rain-soaked Shibuya crossing at night, 21:9 anamorphic push-in, gentle rain and city ambience")
    parser.add_argument("--duration", type=int, default=5, help="4-30 seconds for muse-video-2.0")
    parser.add_argument("--aspect-ratio", default="21:9")
    parser.add_argument("--ref-image", action="append", default=[])
    parser.add_argument("--ref-video", action="append", default=[])
    parser.add_argument("--ref-audio", action="append", default=[])
    parser.add_argument("--previous-video", default=None, help="Preceding clip URL for seamless continuation")
    parser.add_argument("--edit", action="store_true", help="Enable reference_task_type=edit (first --ref-video is source clip)")
    parser.add_argument("--mute-voice", action="store_true", help="Muse Economy only: mute speech while keeping SFX/ambience")
    args = parser.parse_args()

    if args.mode == "image":
        generate_muse_image_2(args.prompt, aspect_ratio=args.aspect_ratio, ref_images=args.ref_image)
    else:
        generate_muse_video_2(
            args.prompt,
            duration=args.duration,
            aspect_ratio=args.aspect_ratio,
            ref_images=args.ref_image,
            ref_videos=args.ref_video,
            ref_audio=args.ref_audio,
            previous_video=args.previous_video,
            edit_mode=args.edit,
            mute_voice=args.mute_voice,
        )


if __name__ == "__main__":
    main()
