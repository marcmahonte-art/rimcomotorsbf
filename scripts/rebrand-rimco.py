#!/usr/bin/env python3
"""Rebranding PS Motor -> Rimco Motors sur les fichiers source du site."""
from pathlib import Path
import re

ROOT = Path("C:/Users/Lenovo/Desktop/Projet/rimco/ps motor/ps-motor-site")
FILES = [
    ROOT / "index.html",
    ROOT / "catalogue.html",
    ROOT / "services.html",
    ROOT / "a-propos.html",
    ROOT / "showroom.html",
    ROOT / "src/site.js",
    ROOT / "src/home.js",
    ROOT / "src/main.ts",
    ROOT / "src/request-configurator.ts",
    ROOT / "src/home.css",
    ROOT / "src/sections.css",
]

REPLACEMENTS = [
    # ancres & liens
    ("#pourquoi-ps-motor", "#pourquoi-rimco-motors"),
    ("https://web.facebook.com/p/Ps-motor-61593519190953/", "https://web.facebook.com/rimcomotorsbf/"),
    ("PS%20Motor", "Rimco%20Motors"),
    ("Ps%20motor", "Rimco%20Motors"),
    # assets
    ("ps-logo-noir.png", "rimco-logo-rouge.png"),
    ("ps-logo-blanc.png", "rimco-logo-blanc.png"),
    ("/src/assets/images/ps-newsletter-arrivages.webp", "/src/assets/images/rimco/equipe-pickup.webp"),
    ("/src/assets/images/ps-facade-gla.webp", "/src/assets/images/rimco/lancement-tiggo.webp"),
    ("/src/assets/images/ps-hero-changan-univ.webp", "/src/assets/images/hero-tiggo2.webp"),
    # téléphones / WhatsApp
    ("+226 58 65 47 37 / 44 89 30 74", "+226 54 62 21 74"),
    ("+226 58 65 47 37 · 44 89 30 74", "+226 54 62 21 74"),
    ("+22658654737", "+22654622174"),
    ("+226 58 65 47 37", "+226 54 62 21 74"),
    ("+226 56 79 77 77", "+226 54 62 21 74"),
    ("22656797777", "22654622174"),
    ("44 89 30 74", ""),
    # adresse
    ("Parcelle 10, Lot 65, Section 288(A), Avenue Colonel Félix Tientaraboum, près du Zind Naaba Hôtel.",
     "1503, 01 BP, Ouagadougou, à la base de l’échangeur Ouaga 2000."),
    ("Parcelle 10, Lot 65, Section 288(A), Ouaga 2000", "1503, 01 BP, Ouagadougou"),
    ("Avenue Colonel Félix Tientaraboum (près de Zind Naaba Hôtel)",
     "Base de l’échangeur Ouaga 2000 (depuis Sonabel ZAD vers la gare routière)"),
    ("à Parcelle 10, Lot 65, Section 288(A), Ouaga 2000", "au 1503, 01 BP, Ouagadougou"),
    # horaires
    ("Lun–Ven 8h30–18h · Sam–Dim 9h/10h–17h",
     "Lun–Jeu 8h00–12h30 &amp; 14h30–17h30 · Ven 8h00–12h30 &amp; 14h00–17h00 · Sam 9h00–12h00"),
    ("Ouvert 7j/7 · Garantie 1 an.", "Lun–Sam · Entrée et parking accessibles en fauteuil roulant."),
    ("Ouvert 7j/7 à Ouaga 2000", "Ouvert du lundi au samedi à Ouaga 2000"),
    ("(7j/7)", "(du lundi au samedi)"),
    ("7j/7", "Lun–Sam"),
    # garanties / occasion
    ("Neuf, Occasion &amp; Garantie 1 an", "Chery · GWM · Véhicules légers &amp; lourds"),
    ("Garantie 1 an &amp; service après-vente", "Pièces, entretien &amp; service après-vente"),
    ("Garantie 1 an et service après-vente", "Pièces, entretien et service après-vente"),
    ("Garantie constructeur &amp; 1 an", "Distribution officielle Chery &amp; GWM"),
    ("""<p>Roulez en toute sérénité grâce à notre garantie d’un an incluse et au suivi constructeur.</p>""",
     """<p>Roulez en toute sérénité avec des véhicules distribués officiellement et un suivi constructeur.</p>"""),
    ("Véhicules neufs et d’occasion", "Véhicules neufs, pièces &amp; accessoires"),
    ("neufs et d’occasion", "neufs, pièces &amp; accessoires"),
    ("neuf ou d’occasion", "neuf, contrôlé"),
    ("<b>1 an</b><span>Garantie<br />incluse</span>", "<b>2024</b><span>Implantés au<br />Burkina Faso</span>"),
    ("<b>SAV</b><span>Service<br />après-vente</span>", "<b>GWM</b><span>Distributeur<br />exclusif</span>"),
    ("50 % d’avance · 55 jours", "Showroom rénové · 2026"),
    ("La qualité au service<br />de vos ambitions.", "Votre partenaire mobilité<br />au Burkina Faso."),
    ("la qualité au service de vos ambitions.", "votre partenaire mobilité au Burkina Faso."),
    # marques / positionnement
    ("Changan, Jetour, BYD, Hongqi aux côtés de Lexus, Mercedes-Benz, Toyota, Audi et Honda.",
     "Chery et Great Wall Motors (GWM), ainsi qu’une offre multi-marques en véhicules légers et lourds."),
    ("Spécialiste chinois, luxe &amp; électrique", "Multi-marques : Chery &amp; GWM"),
    ("Changan, Jetour, Toyota, Kia, BYD, Geely, Mercedes-Benz…", "Chery et Great Wall Motors (GWM)."),
    # identité (en dernier)
    ("PS MOTOR", "RIMCO MOTORS"),
    ("PS Motor", "Rimco Motors"),
    ("Ps motor", "Rimco Motors"),
    ("ps motor", "rimco motors"),
]

for path in FILES:
    text = path.read_text(encoding="utf-8")
    original = text
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    # Supprimer les lignes contenant l'ancienne adresse e-mail (non fournie dans les nouvelles infos)
    text = re.sub(r"(?m)^.*panzhenbang1983@gmail\.com.*\n?", "", text)
    if text != original:
        path.write_text(text, encoding="utf-8")
        print(f"Mis à jour : {path.relative_to(ROOT)}")
