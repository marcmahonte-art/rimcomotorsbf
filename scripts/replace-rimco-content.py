#!/usr/bin/env python3
"""Remplace les blocs véhicules/marques par les modèles et services Rimco Motors."""
from pathlib import Path
import re

ROOT = Path("C:/Users/Lenovo/Desktop/Projet/rimco/ps motor/ps-motor-site")
IMG = "/src/assets/images/rimco"
WA = "https://wa.me/22654622174?text=Bonjour%20Rimco%20Motors%2C%20"

CARS = [
    ("arrizo5.webp", "Arrizo 5", "berline", "Rouge", "Berline Chery élégante et économique, confort et efficacité réunis.", "Berline", "Rouge"),
    ("tiggo2.webp", "Tiggo 2 Pro", "suv", "Gris", "SUV urbain compact, conçu pour une clientèle jeune et dynamique.", "SUV Compact", "Gris"),
    ("tiggo7.webp", "Tiggo 7 Pro", "suv", "Gris", "SUV familial alliant confort, connectivité et sécurité.", "SUV", "Gris"),
    ("tiggo8.webp", "Tiggo 8 Pro", "suv", "Violet", "Grand SUV haut de gamme, espace et technologies avancées.", "Grand SUV", "Violet"),
    ("pickup-chery.webp", "Pick-up Chery", "4x4", "Blanc", "Pick-up Chery robuste pour le travail comme pour les loisirs.", "Pick-up", "Blanc"),
]


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    path.write_text(text, encoding="utf-8")
    print(f"Mis à jour : {path.relative_to(ROOT)}")


def sub_once(text, pattern, replacement, label, flags=re.S):
    new, n = re.subn(pattern, lambda _: replacement, text, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"BLOC INTROUVABLE : {label}")
    return new


# --------------------------------------------------------------- index.html
p = ROOT / "index.html"
t = read(p)
t = t.replace('placeholder="Changan, Lexus, SUV…"', 'placeholder="Tiggo, Arrizo, pick-up…"')
t = sub_once(t, r'<select id="kl-brand" name="brand">.*?</select>', '''<select id="kl-brand" name="brand">
                  <option value="">Toutes</option>
                  <option value="chery">Chery</option>
                  <option value="gwm">GWM / Great Wall</option>
                </select>''', "filtre marques")

# Carrousel « Véhicules par Catégorie »
pills = ["Berline", "SUV Compact", "SUV", "Grand SUV", "Pick-up"]
thumbs = "\n".join(
    f'''            <button class="kl-cats__thumb{' is-active' if i == 0 else ''}" type="button" data-cat-idx="{i}" aria-label="{cat} — {name}">
              <img src="{IMG}/{file}" alt="" width="100" height="55" />
            </button>''' for i, ((file, name, _, _, _, cat, _), cat) in enumerate(zip(CARS, pills))
)
cats_html = f'''<section class="kl-cats" aria-labelledby="cats-title" data-kl-cat-carousel>
        <div class="kl-wrap">
          <div class="kl-cats__head">
            <span class="kl-cats__eyebrow">Choisir par type</span>
            <h2 class="kl-h2" id="cats-title">Véhicules par Catégorie</h2>
            <p class="kl-lead">Découvrez les modèles Chery disponibles au showroom de Ouaga 2000.</p>
          </div>

          <div class="kl-cats__pills-wrap">
            <div class="kl-cats__pills" role="tablist" aria-label="Catégories de véhicules">
''' + "\n".join(
    f'''              <button class="kl-cats__pill{' is-active' if i == 0 else ''}" type="button" role="tab" aria-selected="{'true' if i == 0 else 'false'}" data-cat-idx="{i}">{cat}</button>'''
    for i, cat in enumerate(pills)
) + '''
            </div>
          </div>

          <div class="kl-cats__stage">
            <button class="kl-cats__arrow kl-cats__arrow--prev" type="button" data-cat-prev aria-label="Catégorie précédente">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6" /></svg>
            </button>

            <button class="kl-cats__slot kl-cats__slot--prev" type="button" data-cat-prev aria-label="Voir la catégorie précédente">
              <img src="/src/assets/images/rimco/pickup-chery.webp" alt="Pick-up Chery" width="1000" height="545" data-cat-prev-img />
              <span class="kl-cats__badge" data-cat-prev-label>Pick-up</span>
            </button>

            <a class="kl-cats__slot kl-cats__slot--active" href="catalogue.html" data-cat-active-link>
              <img src="/src/assets/images/rimco/arrizo5.webp" alt="Chery Arrizo 5" width="1000" height="545" data-cat-active-img />
              <span class="kl-cats__model" data-cat-active-model>Arrizo 5</span>
              <span class="kl-cats__badge kl-cats__badge--active" data-cat-active-label>Berline · Disponible</span>
            </a>

            <button class="kl-cats__slot kl-cats__slot--next" type="button" data-cat-next aria-label="Voir la catégorie suivante">
              <img src="/src/assets/images/rimco/tiggo2.webp" alt="Chery Tiggo 2 Pro" width="1000" height="545" data-cat-next-img />
              <span class="kl-cats__badge" data-cat-next-label>SUV Compact</span>
            </button>

            <button class="kl-cats__arrow kl-cats__arrow--next" type="button" data-cat-next aria-label="Catégorie suivante">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6" /></svg>
            </button>
          </div>

          <div class="kl-cats__thumbs" role="group" aria-label="Aperçu rapide des catégories">
{thumbs}
          </div>
        </div>
      </section>'''
t = sub_once(t, r'<section class="kl-cats".*?</section>', cats_html, "carrousel catégories")

# Cartes « arrivages »
cards = "\n".join(
    f'''            <article class="kl-card" data-kl-card data-cat="{cat}" data-brand="chery" data-color="{color.lower()}" data-search="chery {name.lower()} {cat} ouaga 2000">
              <div class="kl-card__media">
                <img src="{IMG}/{file}" alt="Chery {name}, {cat}, {color}" width="1200" height="760" loading="lazy" decoding="async" />
                <span class="kl-card__tag">{cat}</span>
              </div>
              <div class="kl-card__body">
                <h3 class="kl-card__title"><a href="catalogue.html">{name}</a></h3>
                <p class="kl-card__meta">Chery · Showroom Ouaga 2000</p>
                <p class="kl-card__desc">{desc}</p>
                <div class="kl-card__foot">
                  <span class="kl-card__price">Prix sur demande</span>
                  <a class="kl-card__cta" href="{WA}je%20souhaite%20des%20informations%20sur%20la%20Chery%20{name.replace(' ', '%20')}." target="_blank" rel="noopener noreferrer">Demander <span aria-hidden="true">→</span></a>
                </div>
              </div>
            </article>'''
    for file, name, cat, color, desc, _, _ in CARS
)
arrivees = f'''<section class="kl-section" id="arrivees" aria-labelledby="arrivees-title">
        <div class="kl-wrap">
          <div class="kl-head">
            <div>
              <span class="kl-eyebrow">Parcourir la collection</span>
              <h2 class="kl-h2" id="arrivees-title">Véhicules en showroom,<br />prêts à rouler.</h2>
            </div>
            <p class="kl-lead">Découvrez les modèles Chery et les véhicules utilitaires disponibles au showroom Rimco Motors.</p>
          </div>

          <div class="kl-tabs" role="group" aria-label="Filtrer les véhicules">
            <button class="kl-tab" type="button" data-kl-filter="all" aria-pressed="true">Tous <i>5</i></button>
            <button class="kl-tab" type="button" data-kl-filter="suv" aria-pressed="false">SUV <i>3</i></button>
            <button class="kl-tab" type="button" data-kl-filter="berline" aria-pressed="false">Berlines <i>1</i></button>
            <button class="kl-tab" type="button" data-kl-filter="4x4" aria-pressed="false">4x4 &amp; Pick-up <i>1</i></button>
          </div>

          <div class="kl-grid" data-kl-grid>
{cards}
          </div>

          <p class="kl-empty" data-kl-empty hidden>Aucun véhicule ne correspond à cette recherche. <a class="sy-link" href="{WA}je%20recherche%20un%20v%C3%A9hicule%20pr%C3%A9cis." target="_blank" rel="noopener noreferrer">Dites-nous ce que vous cherchez</a> : nous vous orientons immédiatement.</p>

          <div class="kl-listings__foot">
            <p class="kl-listings__count" data-kl-count>5 véhicules affichés sur 5</p>
            <a class="sy-btn sy-btn--ghost" href="catalogue.html">Voir tout le catalogue</a>
          </div>
        </div>
      </section>'''
t = sub_once(t, r'<section class="kl-section" id="arrivees".*?</section>', arrivees, "section arrivages")

# Marques : Chery + GWM uniquement
group = '''                <img src="/src/assets/images/brands/chery-logo-officiel.webp" alt="Chery" width="140" height="40" />
                <img src="/src/assets/images/brands/gwm-logo-officiel.webp" alt="Great Wall Motors (GWM)" width="140" height="40" />
                <img src="/src/assets/images/brands/chery-logo-officiel.webp" alt="Chery" width="140" height="40" />
                <img src="/src/assets/images/brands/gwm-logo-officiel.webp" alt="Great Wall Motors (GWM)" width="140" height="40" />'''
group_hidden = group.replace('alt="Chery"', 'alt=""').replace('alt="Great Wall Motors (GWM)"', 'alt=""')
t = sub_once(t, r'<div class="sy-marquee__group">.*?</div>', '<div class="sy-marquee__group">\n' + group + '\n              </div>', "marque group")
t = sub_once(t, r'<div class="sy-marquee__group" aria-hidden="true">.*?</div>', '<div class="sy-marquee__group" aria-hidden="true">\n' + group_hidden + '\n              </div>', "marque group hidden")

# Textes éditoriaux de l'accueil
t = t.replace("Parcourez notre catalogue (SUV, pick-up, luxe, électrique) et choisissez votre modèle.",
              "Parcourez les modèles Chery et GWM et choisissez celui qui correspond à votre usage.")
t = t.replace("Vous cherchez un SUV, un pick-up ou un véhicule électrique précis ?",
              "Vous cherchez une Chery, un pick-up ou un véhicule utilitaire précis ?")
t = t.replace("Votre partenaire de confiance à Ouaga 2000 pour l’achat de véhicules chinois neufs, SUV, pick-up, luxe et électriques.",
              "Rimco Motors, concessionnaire multi-marques à Ouagadougou : Chery, GWM, véhicules légers et lourds, pièces et maintenance.")
t = t.replace("Chaque véhicule neuf, contrôlé est rigoureusement sélectionné et contrôlé avant mise en showroom.",
              "Chaque véhicule est contrôlé avant sa mise en showroom.")
t = t.replace("Des tarifs justes et transparents sur les marques chinoises, SUV, pick-up et modèles de luxe.",
              "Des tarifs justes et transparents sur les gammes Chery et GWM, du SUV au pick-up.")
t = t.replace("Joignable sur WhatsApp au +226 54 62 21 74 et au +226 54 62 21 74, même le week-end.",
              "Joignable au +226 54 62 21 74, du lundi au samedi, et sur notre page Facebook.")
t = t.replace("Concessionnaire spécialiste de véhicules chinois neufs, SUV, pick-up, voitures de luxe et électriques à Ouaga 2000. Pièces, entretien &amp; service après-vente.",
              "Concessionnaire multi-marques à Ouagadougou : Chery, distributeur exclusif GWM, véhicules légers et lourds, pièces, accessoires et maintenance.")
t = t.replace("Parcourez les voitures", "Parcouvrir le catalogue")
write(p, t)

# ------------------------------------------------------------- catalogue.html
p = ROOT / "catalogue.html"
t = read(p)
cat_cards = "\n".join(
    f'''          <button class="sy-card" type="button" data-cat="{cat}" data-vehicle="Chery {name}" data-body="{body}" data-color="{color}" data-angle="Vue trois-quarts" data-desc="{desc}">
            <img class="sy-card-img" src="{IMG}/{file}" alt="Chery {name}, {body}, {color}" width="1200" height="760" />
            <span class="sy-card-body">
              <span class="sy-card-title">Chery {name}</span>
              <span class="sy-card-text">{body} · {color}</span>
              <span class="sy-card-status sy-badge">Prix sur demande</span>
              <span class="sy-card-cta">Voir la fiche <span aria-hidden="true">→</span></span>
            </span>
          </button>'''
    for file, name, cat, color, desc, body, _ in CARS
)
t = sub_once(t, r'<div class="sy-grid sy-grid--cols-3 gap-6">.*?</div>',
             '<div class="sy-grid sy-grid--cols-3 gap-6">\n' + cat_cards + '\n        </div>', "cartes catalogue")
t = t.replace('<button class="sy-filter" type="button" data-filter="citadine" aria-pressed="false">Citadines</button>\n          ', "")
t = t.replace("Concessionnaire spécialiste de véhicules neufs, pièces &amp; accessoires à Ouaga 2000 : SUV, pick-up, berlines, utilitaires, camions et engins. Pièces, entretien &amp; service après-vente.",
              "Concessionnaire multi-marques à Ouagadougou : Chery, distributeur exclusif GWM, véhicules légers et lourds, pièces, accessoires et maintenance.")
t = t.replace("Les caractéristiques proviennent du catalogue visuel Rimco Motors.", "Les caractéristiques proviennent du catalogue Rimco Motors.")
write(p, t)

# -------------------------------------------------------------- services.html
p = ROOT / "services.html"
t = read(p)
services = '''        <div class="sy-grid sy-grid--2">
        <article class="sy-card">
          <span class="sy-card-index">01</span>
          <h3>Vente de véhicules neufs</h3>
          <p>Voitures, SUV, pick-up et utilitaires Chery, ainsi que les véhicules légers et lourds de Great Wall Motors (GWM).</p>
        </article>
        <article class="sy-card">
          <span class="sy-card-index">02</span>
          <h3>Distribution Chery &amp; GWM</h3>
          <p>Gamme Chery : Tiggo 2 Pro, Tiggo 4 Pro, Tiggo 7 Pro, Tiggo 8 Pro, Arrizo 5 et HIMLA. Rimco Motors est le distributeur exclusif GWM au Burkina Faso.</p>
        </article>
        <article class="sy-card">
          <span class="sy-card-index">03</span>
          <h3>Flottes, camions &amp; bus</h3>
          <p>Véhicules industriels, autobus, chariots élévateurs et solutions de mobilité pour les professionnels et les collectivités.</p>
        </article>
        <article class="sy-card">
          <span class="sy-card-index">04</span>
          <h3>Pièces, accessoires &amp; maintenance</h3>
          <p>Consommables, pièces de rechange, accessoires et entretien assurés par notre service après-vente à Ouagadougou.</p>
        </article>
        </div>'''
t = sub_once(t, r'<div class="sy-grid sy-grid--2">.*?</div>\s*<div class="sy-actions">', services + '\n        <div class="sy-actions">', "cartes services")
t = t.replace("Des solutions automobiles adaptées à vos besoins.", "Une offre complète, de l’achat à l’entretien, au même endroit.")
t = t.replace("Concessionnaire spécialiste de véhicules neufs, pièces &amp; accessoires à Ouaga 2000 : SUV, pick-up, berlines, utilitaires, camions et engins. Pièces, entretien &amp; service après-vente.",
              "Concessionnaire multi-marques à Ouagadougou : Chery, distributeur exclusif GWM, véhicules légers et lourds, pièces, accessoires et maintenance.")
write(p, t)

# --------------------------------------------------------------- a-propos.html
p = ROOT / "a-propos.html"
t = read(p)
t = t.replace("Spécialisée dans la vente et l’exportation de véhicules neufs, pièces &amp; accessoires à Ouagadougou : voitures, pick-up, 4x4, utilitaires, camions, engins BTP et agricoles.",
              "Concessionnaire multi-marques à Ouagadougou depuis 2024 : Chery, distributeur exclusif GWM, véhicules légers et lourds, pièces, accessoires et maintenance.")
t = t.replace("<h2 class=\"sy-h2\" id=\"equipe-title\">Le concessionnaire qu’il vous faut au Burkina</h2>",
              "<h2 class=\"sy-h2\" id=\"equipe-title\">Un acteur majeur de l’automobile au Burkina Faso</h2>")
t = t.replace("<h3 style=\"margin-top:24px\">Showroom Ouaga 2000</h3>", "<h3 style=\"margin-top:24px\">Showroom rénové · Ouaga 2000</h3>")
t = t.replace("""<h3>Commande simple et rapide</h3>
            <p>Faites votre choix parmi nos véhicules soigneusement sélectionnés, versez une avance de 50 %, et nous lançons votre commande.</p>
            <ol class="sy-steps">
              <li><span>1</span><p>Vous choisissez votre véhicule au showroom de Ouaga 2000 ou dans le catalogue en ligne.</p></li>
              <li><span>2</span><p>Vous versez une avance de 50 % : la commande est immédiatement lancée.</p></li>
              <li><span>3</span><p>En 55 jours, votre véhicule est prêt, contrôles qualité effectués.</p></li>
            </ol>""",
              """<h3>Un accompagnement complet</h3>
            <p>De la découverte du véhicule à son entretien, notre équipe vous accompagne à chaque étape.</p>
            <ol class="sy-steps">
              <li><span>1</span><p>Vous choisissez votre modèle au showroom rénové de Ouaga 2000 ou sur le catalogue en ligne.</p></li>
              <li><span>2</span><p>Nous vous accompagnons dans le choix des financements et des options.</p></li>
              <li><span>3</span><p>Vous roulez sereinement grâce à notre service après-vente et à nos pièces d’origine.</p></li>
            </ol>""")
t = t.replace("<h3>Toutes marques &amp; engins</h3><p>Voitures, pick-up, 4x4, utilitaires, camions, engins BTP et agricoles.</p>",
              "<h3>Chery &amp; GWM</h3><p>Véhicules particuliers, utilitaires, camions, bus et chariots élévateurs.</p>")
t = t.replace("<h3>50 % d’avance · 55 jours</h3><p>Commande lancée dès l’avance de 50 % et contrôles qualité complets.</p>",
              "<h3>Showroom rénové en 2026</h3><p>Un espace modernisé pour découvrir les gammes Chery et GWM.</p>")
t = t.replace("<h3>Contact direct</h3><p>WhatsApp au +226 54 62 21 74 et lignes directes au +226 54 62 21 74.</p>",
              "<h3>Contact direct</h3><p>Téléphone et WhatsApp au +226 54 62 21 74, du lundi au samedi.</p>")
t = t.replace("Indiquez votre nom et votre téléphone&nbsp;: votre demande est préparée dans WhatsApp, puis envoyée depuis votre messagerie.",
              "Indiquez votre nom et votre téléphone&nbsp;: votre demande est préparée dans WhatsApp, puis envoyée depuis votre messagerie.")
t = t.replace("Concessionnaire spécialiste de véhicules neufs, pièces &amp; accessoires à Ouaga 2000 : SUV, pick-up, berlines, utilitaires, camions et engins. Pièces, entretien &amp; service après-vente.",
              "Concessionnaire multi-marques à Ouagadougou : Chery, distributeur exclusif GWM, véhicules légers et lourds, pièces, accessoires et maintenance.")
write(p, t)

# --------------------------------------------------------- showroom / main.ts
mapping = {
    "Toyota Camry SE Hybrid": "Arrizo 5",
    "Skynomad SUV": "Tiggo 2 Pro",
    "Changan UNI-V": "Tiggo 7 Pro",
    "Landwind X7 2.0T": "Tiggo 8 Pro",
    "Mazda CX-5": "Pick-up Chery",
    "Jetour Traveller T2": "Tiggo 7 Pro Sport",
}
images = {
    "showroom-toyota-camry-se-hybrid.webp": "rimco/arrizo5.webp",
    "showroom-skynomad-suv.webp": "rimco/tiggo2.webp",
    "showroom-changan-uni-v.webp": "rimco/tiggo7.webp",
    "showroom-landwind-x7-2-0t.webp": "rimco/tiggo8.webp",
    "showroom-mazda-cx-5.webp": "rimco/pickup-chery.webp",
    "showroom-jetour-traveller-t2.webp": "rimco/tiggo7-launch.webp",
}
descs = {
    "Berline, blanc nacré — finition SE hybride.": "Berline Chery, rouge — élégante et économique.",
    "Grand SUV, gris anthracite.": "SUV urbain Chery, gris — compact et connecté.",
    "Berline fastback, gris foncé.": "SUV familial Chery, gris — confort et connectivité.",
    "SUV compact, or / bronze métallisé.": "Grand SUV Chery, violet — espace et technologies.",
    "SUV, noir profond.": "Pick-up Chery, blanc — robustesse et fiabilité.",
    "4x4 tout-terrain, blanc & noir.": "SUV Chery, gris — une autre vue du Tiggo 7 Pro.",
}
for rel in ["index.html", "showroom.html", "src/main.ts"]:
    p = ROOT / rel
    t = read(p)
    for old, new in mapping.items():
        t = t.replace(old, new)
    for old, new in images.items():
        t = t.replace(old, new)
    for old, new in descs.items():
        t = t.replace(old, new)
    t = t.replace("Berline, Blanc nacré, vue trois-quarts avant", "Berline Chery, Rouge, vue trois-quarts avant")
    t = t.replace("Grand SUV, Gris anthracite, vue trois-quarts avant", "SUV Chery, Gris, vue trois-quarts avant")
    t = t.replace("Berline Fastback, Gris foncé, vue trois-quarts avant", "SUV Chery, Gris, vue trois-quarts avant")
    t = t.replace("SUV Compact, Or / Bronze métallisé, vue trois-quarts avant", "Grand SUV Chery, Violet, vue trois-quarts avant")
    t = t.replace("SUV, Noir profond, vue trois-quarts avant", "Pick-up Chery, Blanc, vue trois-quarts avant")
    t = t.replace("4x4 Tout-Terrain, Blanc &amp; Noir, vue trois-quarts avant", "SUV Chery, Gris, vue trois-quarts avant")
    write(p, t)

# ------------------------------------------------------------------ home.js
p = ROOT / "src/home.js"
t = read(p)
items = '''  const items = [
    { cat: 'Berline', model: 'Arrizo 5' },
    { cat: 'SUV Compact', model: 'Tiggo 2 Pro' },
    { cat: 'SUV', model: 'Tiggo 7 Pro' },
    { cat: 'Grand SUV', model: 'Tiggo 8 Pro' },
    { cat: 'Pick-up', model: 'Pick-up Chery' },
  ].map((item, idx) => ({'''
t = sub_once(t, r"  const items = \[.*?\]\.map\(\(item, idx\) => \(\{", items, "items carrousel home.js")
t = t.replace("/* Rimco Motors — interactions de la page d'accueil.\n   Filtres de la grille « Arrivées récentes » + recherche du hero.",
              "/* Rimco Motors — interactions de la page d'accueil.\n   Filtres de la grille « Arrivées » + recherche du hero.")
write(p, t)
