#!/usr/bin/env python3
"""Seed Audio 1.5 async audio generation, 6-track stem separation & video dubbing via Brioi.

Dedicated endpoint: POST https://vip.brioi.com/v1/audios/generations (NOT /v1/audio/speech).
Live per-second rates & guide: https://brioi.com/en/articles/seed-audio-1-5-api/?from=github
"""

import os
import time
import requests

API_KEY = os.environ.get("BRIOI_API_KEY", "").strip()
BASE = "https://vip.brioi.com/v1/audios/generations"


def submit_and_poll(payload: dict) -> list[str]:
    if not API_KEY:
        raise SystemExit("Set BRIOI_API_KEY first (get one at https://vip.brioi.com/sign-up?aff=TgfQ)")

    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    res = requests.post(BASE, headers=headers, json=payload, timeout=60)
    res.raise_for_status()
    task_id = res.json().get("id") or res.json().get("task_id")
    print(f"Submitted seed-audio-1.5 task_id={task_id}")

    while True:
        time.sleep(5)
        poll = requests.get(f"{BASE}/{task_id}", headers={"Authorization": f"Bearer {API_KEY}"}, timeout=30)
        poll.raise_for_status()
        data = poll.json()
        status = data.get("status")
        print(f"  status={status}")
        if status == "completed":
            urls = [a["url"] for a in (data.get("result") or {}).get("audios", []) if a.get("url")]
            print("Completed audio URLs:", urls)
            return urls
        if status == "failed":
            raise RuntimeError(f"Audio task failed (refunded): {data}")


def text_to_audio(script: str, output_format: str = "mp3") -> list[str]:
    """Text-to-Audio tier: expressive voice, dialogue, SFX & ambience."""
    return submit_and_poll({
        "model": "seed-audio-1.5",
        "content": [{"type": "text", "text": script}],
        "output_format": output_format,
    })


def separate_stems(audio_https_url: str, instruction: str = "Separate vocals, drums, bass, and background music") -> list[str]:
    """Stem Separation tier (lowest per-second rate): separates up to 6 tracks."""
    return submit_and_poll({
        "model": "seed-audio-1.5",
        "mode": "separate_audio",
        "content": [
            {"type": "text", "text": instruction},
            {"type": "audio_url", "audio_url": {"url": audio_https_url}, "role": "separate_audio"},
        ],
        "output_format": "wav",
    })


def dub_video(video_https_url: str, target_language: str = "en") -> list[str]:
    """Video Dubbing tier: translates and re-voices spoken tracks aligned to video timing."""
    return submit_and_poll({
        "model": "seed-audio-1.5",
        "mode": "dubbing_video",
        "content": [
            {"type": "video_url", "video_url": {"url": video_https_url}, "role": "dubbing_video"},
        ],
        "dubbing_config": {"target_language": target_language},
        "output_format": "mp3",
    })


if __name__ == "__main__":
    text_to_audio('Calm narrator voice over soft cafe rain ambience: "Your flight is confirmed for 6 AM."')
