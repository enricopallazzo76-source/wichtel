"""Optimise the photos used on the invitation page (run once, needs Pillow).

    python tools/prepare_assets.py ~/Downloads
"""

import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1] if len(sys.argv) > 1 else "~/Downloads").expanduser()
out = ROOT / "assets" / "img"
out.mkdir(parents=True, exist_ok=True)

im = Image.open(src / "Nuerburgring-Classic-Historic-Championship-6.jpg").convert("RGB")
im.thumbnail((1600, 1600))
im.save(out / "escort-sunset.jpg", quality=78, optimize=True, progressive=True)

im = Image.open(src / "Nuerburgring-Classic-Tourenwagen-8-768x512.jpg").convert("RGB")
im.save(out / "pitlane.jpg", quality=85, optimize=True, progressive=True)

bmw = Image.open(src / "BMW-E39-M3-Mobil-DTM.webp")
print("bmw", bmw.mode, bmw.size, "alpha:", bmw.getchannel("A").getextrema() if "A" in bmw.mode else None)
bmw.save(out / "bmw-m3.webp", quality=85, method=6)

for f in sorted(out.iterdir()):
    print(f.name, f.stat().st_size // 1024, "KB")
