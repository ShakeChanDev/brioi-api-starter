"""
Async AI Video Generation with Safe Polling (Seedance 2.5 / MAGI-2 / Sora / Wan 3.0)
Avoids HTTP 504 timeouts by submitting the job first and polling until completion.

Model specs: https://brioi.com/en/models/seedance-2-5/
Timeout troubleshooting: https://brioi.com/en/errors/seedance-video-timeout/
"""

import os
import time
import requests

BASE_URL = os.environ.get("BRIOI_BASE_URL", "https://vip.brioi.com/v1").rstrip("/")
API_KEY = os.environ["BRIOI_API_KEY"]
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


def generate_video(prompt: str, model: str = "seedance-2-5-flash", duration: int = 5) -> dict:
    # 1. Submit async job (returns in ~1-3s)
    submit = requests.post(
        f"{BASE_URL}/video/generations",
        headers=HEADERS,
        json={"model": model, "prompt": prompt, "duration": duration},
        timeout=30,
    )
    submit.raise_for_status()
    job = submit.json()
    task_id = job.get("id") or job.get("task_id")
    if not task_id:
        return job

    print(f"Submitted {model} task: {task_id}")

    # 2. Poll every 8s until terminal status
    for attempt in range(1, 46):
        time.sleep(8)
        poll = requests.get(f"{BASE_URL}/video/generations/{task_id}", headers=HEADERS, timeout=20)
        poll.raise_for_status()
        data = poll.json()
        status = str(data.get("status", "")).lower()
        print(f"  poll #{attempt}: {status}")
        if status in {"succeeded", "completed", "success"}:
            return data
        if status in {"failed", "error", "canceled"}:
            raise RuntimeError(f"Video task failed: {data}")

    raise TimeoutError(f"Task {task_id} did not finish within polling window")


if __name__ == "__main__":
    result = generate_video(
        prompt="Slow cinematic tracking shot across a sunlit stone courtyard at golden hour, soft wind in olive trees",
        model="seedance-2-5-flash",
        duration=5,
    )
    print("Result:", result)
