"""Generate the ignition video from a start image via the OpenRouter video API.

Standard library only. The API key is read from the OPENROUTER_API_KEY
environment variable or from a local, git-ignored .env file in the project root.

Examples:
    python tools/generate_ignition.py --dry-run
    python tools/generate_ignition.py
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://openrouter.ai/api/v1"

DEFAULT_PROMPT = (
    "Locked-off camera, no camera movement. The key is already in the ignition. "
    "A hand reaches in from the lower right, grips the key and turns it clockwise, "
    "to the right. Once the hand has the key, the hand and the key stay in the "
    "ignition, in the same place in the frame, until the last frame. They never "
    "leave the frame and never disappear: at the end the hand is still gripping "
    "the key, which remains in the ignition, turned to the right. "
    "The old engine cranks a couple "
    "of times, catches and settles into a rough, steady idle. The speedometer and "
    "fuel needles flutter, the small amber dash lights glow, and the whole dashboard "
    "vibrates faintly. Chrome reflects the light. Photorealistic, warm vintage tone."
)


def load_key() -> str:
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    env_file = ROOT / ".env"
    if not key and env_file.exists():
        for line in env_file.read_text().splitlines():
            if line.startswith("OPENROUTER_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    return key


def request(method: str, url: str, key: str | None = None, body: dict | None = None):
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        return urllib.request.urlopen(req, timeout=120)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:1500]
        sys.exit(f"HTTP {e.code} from {url}\n{detail}")


def estimate_cost(model: str, duration: int, resolution: str, audio: bool) -> str:
    with request("GET", f"{API}/videos/models") as r:
        models = json.load(r)["data"]
    m = next((x for x in models if x["id"] == model), None)
    if m is None:
        sys.exit(f"Model {model} not found in /videos/models")
    skus = m.get("pricing_skus") or {}
    kind = "with_audio" if audio else "without_audio"
    for name in (f"duration_seconds_{kind}_{resolution}", f"duration_seconds_{kind}", "duration_seconds"):
        if name in skus:
            return f"~${float(skus[name]) * duration:.2f} ({name} = ${skus[name]}/s x {duration}s)"
    return f"unknown, pricing_skus = {skus}"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="google/veo-3.1-lite")
    p.add_argument("--duration", type=int, default=4)
    p.add_argument("--resolution", default="720p")
    p.add_argument("--aspect-ratio", default="16:9")
    p.add_argument("--no-audio", action="store_true")
    p.add_argument("--prompt", default=DEFAULT_PROMPT)
    p.add_argument("--image", default=str(ROOT / "assets/generated/ignition_start.jpg"))
    p.add_argument("--image-url", help="Public image URL, used instead of embedding the file")
    p.add_argument("--out", default=str(ROOT / "assets/generated/ignition_draft.mp4"))
    p.add_argument("--dry-run", action="store_true", help="Print request and cost estimate, submit nothing")
    args = p.parse_args()

    audio = not args.no_audio
    if args.image_url:
        image_url = args.image_url
    else:
        raw = Path(args.image).read_bytes()
        image_url = "data:image/jpeg;base64," + base64.b64encode(raw).decode()

    body = {
        "model": args.model,
        "prompt": args.prompt,
        "duration": args.duration,
        "resolution": args.resolution,
        "aspect_ratio": args.aspect_ratio,
        "generate_audio": audio,
        "frame_images": [
            {"type": "image_url", "image_url": {"url": image_url}, "frame_type": "first_frame"}
        ],
    }

    cost = estimate_cost(args.model, args.duration, args.resolution, audio)
    shown = json.loads(json.dumps(body))
    if image_url.startswith("data:"):
        shown["frame_images"][0]["image_url"]["url"] = f"<data URI, {len(image_url) // 1024} KB>"
    print("Request:", json.dumps(shown, indent=2))
    print("Estimated cost:", cost)
    if args.dry_run:
        print("Dry run: nothing submitted.")
        return

    key = load_key()
    if not key:
        sys.exit("No API key. Put OPENROUTER_API_KEY=... into .env (git-ignored) or export it.")

    with request("POST", f"{API}/videos", key, body) as r:
        job = json.load(r)
    polling_url = job["polling_url"]
    print("Submitted. Job id:", job.get("id"))

    deadline = time.time() + 20 * 60
    while True:
        with request("GET", polling_url, key) as r:
            status = json.load(r)
        print("status:", status.get("status"))
        if status.get("status") == "completed":
            break
        if status.get("status") in ("failed", "cancelled", "expired"):
            sys.exit("Job ended: " + json.dumps(status, indent=2))
        if time.time() > deadline:
            sys.exit(f"Timed out. Poll manually: {polling_url}")
        time.sleep(10)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with request("GET", status["unsigned_urls"][0], key) as r:
        out.write_bytes(r.read())
    out.with_suffix(".json").write_text(json.dumps(status, indent=2))
    print(f"Saved {out} ({out.stat().st_size // 1024} KB)")
    print("Actual cost:", status.get("usage"))


if __name__ == "__main__":
    main()
