#!/usr/bin/env python3
"""Prépare les visuels officiels Chery/GWM pour le site Rimco Motors.

Sources (consultées le 03/12/2026) :
- https://www.cheryinternational.com/global/models/tiggo/tiggo2pro/index.html
- https://www.cheryinternational.com/global/models/tiggo/tiggo4pro/index.html
- https://www.cheryinternational.com/global/models/tiggo/tiggo7pro/index.html
- https://www.cheryinternational.com/global/models/tiggo/tiggo8/index.html
- https://www.cheryinternational.com/global/models/tiggo/tiggo7/index.html
- https://www.gwm-global.com/innovation/hi4-t.html
- https://www.gwm-global.com/ (visuel Haval)

Les originaux sont conservés dans assets-officielles/ (hors build).
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets-officielles"
OUT = ROOT / "src/assets/images/rimco"
OUT.mkdir(parents=True, exist_ok=True)

TARGET = (1200, 760)


def cover(name: str, out: str, box=None):
    im = Image.open(SRC / name).convert("RGB")
    if box:
        im = im.crop(box)
    tw, th = TARGET
    sw, sh = im.size
    scale = max(tw / sw, th / sh)
    im = im.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
    left = (im.width - tw) // 2
    top = (im.height - th) // 2
    im.crop((left, top, left + tw, top + th)).save(OUT / out, "WEBP", quality=88, method=6)
    print(out, TARGET)


# Rendus officiels — cadrage 3:2, aucun détourage maison
cover("chery-tiggo2pro-officiel.jpg", "officiel-tiggo2pro.webp")
cover("chery-tiggo4pro-officiel.jpg", "officiel-tiggo4pro.webp")
cover("chery-tiggo7pro-officiel.jpg", "officiel-tiggo7pro.webp", (70, 180, 1000, 950))  # Tiggo 7 rouge uniquement
cover("chery-tiggo8pro-officiel.jpg", "officiel-tiggo8pro.webp")
cover("gwm-tank500-officiel.jpg", "officiel-gwm-tank500.webp")
cover("gwm-haval-officiel.jpg", "officiel-gwm-haval.webp")

# Hero : rendu officiel déjà transparent (aucun détourage)
hero = Image.open(SRC / "chery-tiggo7-render-officiel.png").convert("RGBA")
hero.save(OUT / "officiel-hero-tiggo7.webp", "WEBP", quality=92, method=6)
print("officiel-hero-tiggo7.webp", hero.size)
