#!/usr/bin/env python3
"""Prépare les visuels Rimco Motors pour le site (logos + photos + modèles Chery)."""
from pathlib import Path
from PIL import Image
import numpy as np

ROOT = Path("C:/Users/Lenovo/Desktop/Projet/rimco")
SRC = ROOT / "ps motor/ps-motor-site/src/assets/images"
OUT = SRC / "rimco"
OUT.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------ logos
logo = Image.open(ROOT / "logo  rimcoooo.png").convert("RGBA")
a = np.array(logo)
# Fond blanc (ou quasi blanc) -> transparent, rouge conservé
white = (a[:, :, :3].min(axis=2) > 238) & (a[:, :, 3] > 0)
a[white, 3] = 0
# Antialiasing : adoucir les bords selon la luminosité
alpha = a[:, :, 3].astype(float)
lum = a[:, :, :3].mean(axis=2)
soft = (~white) & (lum > 180) & (a[:, :, 3] > 0)
a[soft, 3] = np.clip((255 - lum[soft]) * 3.2, 0, 255).astype(np.uint8)
logo_rouge = Image.fromarray(a)


def trim(img, pad=10):
    box = img.getbbox()
    if not box:
        return img
    l, t, r, b = box
    return img.crop((max(0, l - pad), max(0, t - pad), min(img.width, r + pad), min(img.height, b + pad)))


logo_rouge = trim(logo_rouge)
logo_rouge.save(SRC / "rimco-logo-rouge.png")

white_logo = np.array(logo_rouge.convert("RGBA")).copy()
mask = white_logo[:, :, 3] > 0
white_logo[mask, :3] = (255, 255, 255)
Image.fromarray(white_logo).save(SRC / "rimco-logo-blanc.png")


def webp(name: str, src_name: str, box=None, quality=88):
    im = Image.open(ROOT / src_name).convert("RGB")
    if box:
        im = im.crop(box)
    im.save(OUT / name, "WEBP", quality=quality, method=6)
    print(f"{name}: {im.size}")


# ------------------------------------------------------- photos réelles
webp("showroom-arrizo5.webp", "719224034_122137819017117292_2802100011645949570_n.jpg")
webp("lancement-tiggo.webp", "719940024_122137819311117292_4468594106968801399_n.jpg")
webp("stand-rimco.webp", "813949141_122148815073117292_4365327673962006559_n.jpg")
webp("equipe-pickup.webp", "813966185_122148814983117292_6674972613304565220_n.jpg")
webp("affiche-chery.webp", "687787629_122133786819117292_92405999232005773_n.jpg")

# ------------------------------------------------------ modèles Chery
poster = "687787629_122133786819117292_92405999232005773_n.jpg"
webp("arrizo5.webp", poster, (118, 355, 616, 605))
webp("tiggo8.webp", poster, (628, 352, 1197, 612))
webp("tiggo7.webp", poster, (83, 710, 699, 1005))
webp("tiggo2.webp", poster, (693, 708, 1179, 1008))
webp("tiggo7-launch.webp", "719940024_122137819311117292_4468594106968801399_n.jpg", (1328, 550, 1972, 1043))
webp("pickup-chery.webp", "813467178_122148815031117292_8725992899001774864_n.jpg", (531, 626, 1157, 1081))

# ------------------------------------------- voiture hero détourée (Tiggo 2)
tiggo = np.array(Image.open(OUT / "tiggo2.webp").convert("RGBA"))
rgb = tiggo[:, :, :3].astype(int)
# Fond rouge acrylon : détection saturation / teinte rouge
mx, mn = rgb.max(axis=2), rgb.min(axis=2)
sat = mx - mn
red_bg = (rgb[:, :, 0] > 115) & (sat > 28) & (rgb[:, :, 0] > rgb[:, :, 1] * 1.32) & (rgb[:, :, 0] > rgb[:, :, 2] * 1.32)
tiggo[red_bg, 3] = 0
# Adoucir les pixels de bordure
edge = (sat > 16) & (sat <= 28) & (rgb[:, :, 0] > rgb[:, :, 1] * 1.18)
tiggo[edge, 3] = np.clip((28 - sat[edge]) * 8, 0, 170).astype(np.uint8)
car = Image.fromarray(tiggo)
bbox = car.getbbox()
car = car.crop(bbox)
# Adder des marges transparentes pour obtenir le ratio large du hero (2.37)
target_ratio = 1676 / 706
w, h = car.size
new_w = int(h * target_ratio)
canvas = Image.new("RGBA", (new_w, h), (0, 0, 0, 0))
canvas.paste(car, ((new_w - w) // 2, 0))
canvas.save(SRC / "hero-tiggo2.webp", "WEBP", quality=92, method=6)
print("hero-tiggo2.webp:", canvas.size)

# ------------------------------------------------------------- favicon
favicon = Image.open(SRC / "rimco-logo-rouge.png")
favicon.resize((64, 64), Image.LANCZOS).save(SRC / "favicon-rimco.png")

print("Assets Rimco prêts dans", OUT)
