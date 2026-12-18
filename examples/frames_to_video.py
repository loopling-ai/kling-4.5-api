"""Kling 4.5 from a first and a last frame. Needs LOOPLING_API_KEY and the requests package.

Both frames are public http(s) images. Kling 4.5 takes no references, so frames are its only image input.
"""
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "kling-4.5",
        "prompt": "The kite in the first frame climbs on the wind until it is the speck in the last",
        "first_frame_url": "https://example.com/first.png",
        "last_frame_url": "https://example.com/last.png",
        "aspect_ratio": "16:9",
        "resolution": "1080p",
        "duration": 10,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("kite.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
