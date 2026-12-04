#!/usr/bin/env python3
"""Remplace les anciens détourages par les visuels officiels Chery/GWM."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
IMG = "/src/assets/images/rimco"
WA = "https://wa.me/22654622174?text=Bonjour%20Rimco%20Motors%2C%20"

# Visuels showroom fournis par Rimco (dossier voiture/), fond studio clair homogène.
CARS = [
    ("showroom-arrizo5.webp", "Arrizo 5", "chery", "berline", "Rouge", "Berline Chery élégante et économique : confort et efficacité.", "Berline"),
    ("showroom-tiggo2pro.webp", "Tiggo 2 Pro", "chery", "suv", "Gris", "SUV urbain compact, conçu pour une clientèle jeune et dynamique.", "SUV Compact"),
    ("showroom-tiggo4pro.webp", "Tiggo 4 Pro", "chery", "suv", "Gris", "SUV polyvalent, pensé pour la famille comme pour la ville.", "SUV"),
    ("showroom-tiggo7pro.webp", "Tiggo 7 Pro", "chery", "suv", "Rouge", "SUV familial alliant confort, connectivité et sécurité.", "SUV Familial"),
    ("showroom-tiggo8pro.webp", "Tiggo 8 Pro", "chery", "suv", "Violet", "Grand SUV haut de gamme, espace et technologies avancées.", "Grand SUV"),
    ("showroom-tank500.webp", "Tank 500", "gwm", "4x4", "Blanc", "4x4 GWM robuste pour les trajets exigeants et les longues distances.", "4x4"),
    ("showroom-himla.webp", "HIMLA", "chery", "4x4", "Vert olive", "Pick-up 4x4 Chery, robuste et polyvalent — prêt pour le travail comme pour l’aventure.", "Pick-up 4x4"),
]
PILLS = ["Berline", "SUV Compact", "SUV", "SUV Familial", "Grand SUV", "4x4 GWM", "Pick-up 4x4"]


def sub_once(text, pattern, replacement, label, flags=re.S):
    new, n = re.subn(pattern, lambda _: replacement, text, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"BLOC INTROUVABLE : {label}")
    return new


def write(rel, text):
    (ROOT / rel).write_text(text, encoding="utf-8")
    print("Mis à jour :", rel)


# ------------------------------------------------------------------ index.html
p = ROOT / "index.html"
t = p.read_text(encoding="utf-8")
t = t.replace("/src/assets/images/hero-tiggo2.webp", "/src/assets/images/rimco/officiel-hero-tiggo7.webp")
t = t.replace('alt="Chery Tiggo 2 Pro, vue trois-quarts avant"', 'alt="Chery Tiggo 7, vue latérale — visuel officiel Chery"')
t = t.replace('width="1676"\n              height="706"', 'width="1862"\n              height="719"')

pills = "\n".join(
    f'''              <button class="kl-cats__pill{' is-active' if i == 0 else ''}" type="button" role="tab" aria-selected="{'true' if i == 0 else 'false'}" data-cat-idx="{i}">{cat}</button>'''
    for i, cat in enumerate(PILLS))
thumbs = "\n".join(
    f'''            <button class="kl-cats__thumb{' is-active' if i == 0 else ''}" type="button" data-cat-idx="{i}" aria-label="{cat} — {name}">
              <img src="{IMG}/{file}" alt="" width="100" height="55" />
            </button>'''
    for i, ((file, name, _, _, _, _, cat), cat) in enumerate(zip(CARS, PILLS)))
carousel = f'''<div class="kl-cats__pills" role="tablist" aria-label="Catégories de véhicules">
{pills}
            </div>'''
t = sub_once(t, r'<div class="kl-cats__pills" role="tablist".*?</div>', carousel, "pills catégories")
t = sub_once(t, r'<div class="kl-cats__thumbs" role="group".*?</div>',
             '<div class="kl-cats__thumbs" role="group" aria-label="Aperçu rapide des catégories">\n' + thumbs + '\n          </div>', "thumbs catégories")
t = t.replace(f'{IMG}/pickup-chery.webp" alt="Pick-up Chery" width="1000"', f'{IMG}/officiel-gwm-tank500.webp" alt="GWM Tank 500" width="1000"')
t = t.replace('data-cat-prev-label>Pick-up<', 'data-cat-prev-label>4x4 GWM<')
t = t.replace(f'{IMG}/tiggo2.webp" alt="Chery Tiggo 2 Pro" width="1000"', f'{IMG}/officiel-tiggo2pro.webp" alt="Chery Tiggo 2 Pro" width="1000"')

cards = "\n".join(
    f'''            <article class="kl-card" data-kl-card data-cat="{cat}" data-brand="{brand}" data-color="{color.lower()}" data-search="{brand} {name.lower()} {cat} ouaga 2000">
              <div class="kl-card__media">
                <img src="{IMG}/{file}" alt="{brand.upper()} {name}, {body}, {color}" width="1200" height="760" loading="lazy" decoding="async" />
                <span class="kl-card__tag">{body}</span>
              </div>
              <div class="kl-card__body">
                <h3 class="kl-card__title"><a href="catalogue.html">{brand.upper()} {name}</a></h3>
                <p class="kl-card__meta">{brand.upper()} · Showroom Ouaga 2000</p>
                <p class="kl-card__desc">{desc}</p>
                <div class="kl-card__foot">
                  <span class="kl-card__price">Prix sur demande</span>
                  <a class="kl-card__cta" href="{WA}je%20souhaite%20des%20informations%20sur%20le%20{name.replace(' ', '%20')}." target="_blank" rel="noopener noreferrer">Demander <span aria-hidden="true">→</span></a>
                </div>
              </div>
            </article>'''
    for file, name, brand, cat, color, desc, body in CARS)
t = sub_once(t, r'<div class="kl-grid" data-kl-grid>.*?</div>\s*<p class="kl-empty"',
             '<div class="kl-grid" data-kl-grid>\n' + cards + '\n          </div>\n\n          <p class="kl-empty"', "cartes accueil")
t = t.replace('data-kl-filter="all" aria-pressed="true">Tous <i>5</i>', 'data-kl-filter="all" aria-pressed="true">Tous <i>6</i>')
t = t.replace('data-kl-filter="suv" aria-pressed="false">SUV <i>3</i>', 'data-kl-filter="suv" aria-pressed="false">SUV <i>4</i>')
t = t.replace('data-kl-filter="4x4" aria-pressed="false">4x4 &amp; Pick-up <i>1</i>', 'data-kl-filter="4x4" aria-pressed="false">4x4 <i>1</i>')
t = t.replace('data-kl-count>5 véhicules affichés sur 5<', 'data-kl-count>6 véhicules affichés sur 6<')
t = t.replace("Découvrez les modèles Chery et les véhicules utilitaires disponibles au showroom Rimco Motors.",
              "Découvrez les modèles Chery et GWM disponibles au showroom Rimco Motors.")
write("index.html", t)

# -------------------------------------------------------------- catalogue.html
p = ROOT / "catalogue.html"
t = p.read_text(encoding="utf-8")
cat_cards = "\n".join(
    f'''          <button class="sy-card" type="button" data-cat="{cat}" data-vehicle="{brand.upper()} {name}" data-body="{body}" data-color="{color}" data-angle="Vue officielle constructeur" data-desc="{desc}">
            <img class="sy-card-img" src="{IMG}/{file}" alt="{brand.upper()} {name}, {body}, {color}" width="1200" height="760" />
            <span class="sy-card-body">
              <span class="sy-card-title">{brand.upper()} {name}</span>
              <span class="sy-card-text">{body} · {color}</span>
              <span class="sy-card-status sy-badge">Prix sur demande</span>
              <span class="sy-card-cta">Voir la fiche <span aria-hidden="true">→</span></span>
            </span>
          </button>'''
    for file, name, brand, cat, color, desc, body in CARS)
t = sub_once(t, r'<div class="sy-grid sy-grid--cols-3 gap-6">.*?</div>',
             '<div class="sy-grid sy-grid--cols-3 gap-6">\n' + cat_cards + '\n        </div>', "cartes catalogue")
t = t.replace("Modèles Chery et véhicules utilitaires à Ouagadougou.", "Modèles Chery et GWM à Ouagadougou.")
write("catalogue.html", t)

# ------------------------------------------------------------------- home.js
p = ROOT / "src/home.js"
t = p.read_text(encoding="utf-8")
items = '''  const items = [
''' + "\n".join(
    f"    {{ cat: '{cat}', model: '{name}' }}," for (_, name, _, _, _, _, cat) in CARS
) + '''
  ].map((item, idx) => ({'''
t = sub_once(t, r"  const items = \[.*?\]\.map\(\(item, idx\) => \(\{", items, "items carrousel")
write("src/home.js", t)

# ------------------------------------------------------- showroom.html / main.ts
images = {
    "rimco/tiggo2.webp": "rimco/officiel-tiggo2pro.webp",
    "rimco/tiggo7.webp": "rimco/officiel-tiggo7pro.webp",
    "rimco/tiggo8.webp": "rimco/officiel-tiggo8pro.webp",
    "rimco/pickup-chery.webp": "rimco/officiel-gwm-tank500.webp",
    "rimco/tiggo7-launch.webp": "rimco/officiel-tiggo4pro.webp",
    "hero-tiggo2.webp": "rimco/officiel-hero-tiggo7.webp",
}
names = {
    "Pick-up Chery": "GWM Tank 500",
    "Tiggo 7 Pro Sport": "Tiggo 4 Pro",
}
for rel in ["index.html", "showroom.html", "src/main.ts"]:
    t = (ROOT / rel).read_text(encoding="utf-8")
    for old, new in images.items():
        t = t.replace(old, new)
    for old, new in names.items():
        t = t.replace(old, new)
    t = t.replace("SUV Chery, gris — une autre vue du Tiggo 7 Pro.", "SUV Chery Tiggo 4 Pro, gris — officiel Chery.")
    t = t.replace("Pick-up Chery, blanc — robustesse et fiabilité.", "GWM Tank 500 — 4x4 robuste et fiable.")
    write(rel, t)
