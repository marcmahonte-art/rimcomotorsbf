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
- https://www.cheryinternational.com/global/models/himla/himlakp11/index.html
  (rendu latéral HIMLA, fichier header/kp11.png)

Les originaux sont conservés dans assets-officielles/ (hors build).
Les visuels du showroom proviennent du dossier `voiture/webp/` fourni par
Rimco et sont copiés dans assets-officielles/voiture-webp/. Les logos de
marque sont copiés dans assets-officielles/logos/.
"""
from pathlib import Path
from PIL import Image, ImageDraw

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

def studio_from_alpha(name: str, out: str, fit=(1120, 500)):
    """Compose un rendu constructeur transparent sur un fond studio clair."""
    im = Image.open(SRC / name).convert("RGBA")
    bbox = im.getchannel("A").getbbox()
    if bbox:
        pad = 12
        im = im.crop((
            max(0, bbox[0] - pad), max(0, bbox[1] - pad),
            min(im.width, bbox[2] + pad), min(im.height, bbox[3] + pad),
        ))
    fw, fh = fit
    scale = min(fw / im.width, fh / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)

    tw, th = TARGET
    bg = Image.new("RGB", TARGET, "#eef1f4")
    draw = ImageDraw.Draw(bg)
    top, bottom = (248, 249, 251), (216, 221, 227)
    for y in range(th):
        t = y / max(1, th - 1)
        color = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line((0, y, tw, y), fill=color)

    canvas = bg.convert("RGBA")
    x = (tw - im.width) // 2
    y = round(th * 0.56) - im.height // 2
    canvas.alpha_composite(im, (x, y))
    canvas.convert("RGB").save(OUT / out, "WEBP", quality=90, method=6)
    print(out, TARGET)


# HIMLA : rendu officiel transparent, posé sur fond studio (aucun détourage)
studio_from_alpha("himla-officiel.png", "officiel-himla.webp")

# Showroom : visuels WebP fournis par Rimco (voiture/webp/), fond studio commun.
# Versions transparentes haute définition, sans détourage maison.
SHOWROOM = [
    ("voiture-webp/voiture-arrizo5.webp", "showroom-arrizo5.webp"),
    ("voiture-webp/voiture-tiggo2pro.webp", "showroom-tiggo2pro.webp"),
    ("voiture-webp/voiture-tiggo4pro.webp", "showroom-tiggo4pro.webp"),
    ("voiture-webp/voiture-tiggo7pro.webp", "showroom-tiggo7pro.webp"),
    ("voiture-webp/voiture-tiggo8pro.webp", "showroom-tiggo8pro.webp"),
    ("voiture-webp/voiture-tank500.webp", "showroom-tank500.webp"),
    ("voiture-webp/voiture-himla.webp", "showroom-himla.webp"),
]
for source, output in SHOWROOM:
    studio_from_alpha(source, output, fit=(1120, 560))

BRAND_OUT = ROOT / "src/assets/images/brands"
BRAND_OUT.mkdir(parents=True, exist_ok=True)


def brand_logo(name: str, out: str, width=600):
    """Rogne et redimensionne un logo officiel transparent."""
    im = Image.open(SRC / "logos" / name).convert("RGBA")
    bbox = im.getchannel("A").getbbox()
    if bbox:
        im = im.crop(bbox)
    scale = width / im.width
    im = im.resize((width, max(1, round(im.height * scale))), Image.LANCZOS)
    im.save(BRAND_OUT / out, "WEBP", quality=92, method=6)
    print(out, im.size)


# Logos de marque fournis dans le dossier racine
brand_logo("chery-logo-officiel.webp", "chery-logo-officiel.webp")
brand_logo("gwm-logo-officiel.png", "gwm-logo-officiel.webp")
brand_logo("himla-logo-officiel.png", "himla-logo-officiel.webp")

# Hero HIMLA fourni par Rimco (voiture/himla222.webp)
hero_himla = Image.open(SRC / "voiture/himla-hero.webp").convert("RGBA")
bbox = hero_himla.getchannel("A").getbbox()
if bbox:
    hero_himla = hero_himla.crop(bbox)
scale = 2000 / hero_himla.width
hero_himla = hero_himla.resize(
    (2000, max(1, round(hero_himla.height * scale))), Image.LANCZOS
)
hero_himla.save(OUT / "hero-himla.webp", "WEBP", quality=92, method=6)
print("hero-himla.webp", hero_himla.size)

# Hero : rendu officiel déjà transparent (aucun détourage)
hero = Image.open(SRC / "chery-tiggo7-render-officiel.png").convert("RGBA")
hero.save(OUT / "officiel-hero-tiggo7.webp", "WEBP", quality=92, method=6)
print("officiel-hero-tiggo7.webp", hero.size)
