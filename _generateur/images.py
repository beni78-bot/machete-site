# -*- coding: utf-8 -*-
"""Convertit les captures de l'application (données fictives) en WebP optimisé pour le site.
Usage : py -I _generateur/images.py C:/Users/benja/Desktop/captures_site_vitrine
Lit seulement les PNG listés ci-dessous dans fr/, en/, es/ ; écrit assets/captures/<langue>/<nom>-<largeur>.webp.
L'écran « Aujourd'hui » de l'application téléphone n'est volontairement PAS repris (pas encore ouvert aux clients)."""
import sys
from pathlib import Path
from PIL import Image

SOURCE = Path(sys.argv[1])
SITE = Path(__file__).resolve().parent.parent
ORDI = ["tableau_de_bord", "suivi_ventes_aujourdhui", "suivi_ventes_mois", "analyses", "smart_planning_aujourdhui",
        "smart_planning_semaine", "stocks", "smart_pricing", "objectifs", "performance", "publicite", "tva_europe",
        "catalogue_noms_photos", "catalogue_modifier"]
TEL = ["tableau_de_bord", "suivi_ventes_aujourdhui", "smart_planning_aujourdhui", "smart_planning_semaine", "stocks",
       "smart_pricing", "objectifs", "performance", "publicite", "tva_europe", "catalogue_noms_photos",
       "app_ventes", "app_stocks"]
LARGEURS = {"ordinateur": (960, 1600), "telephone": (390, 780)}

total = 0
for langue in ("fr", "en", "es"):
    dest = SITE / "assets" / "captures" / langue
    dest.mkdir(parents=True, exist_ok=True)
    for appareil, noms in (("ordinateur", ORDI), ("telephone", TEL)):
        for nom in noms:
            im = Image.open(SOURCE / langue / f"{nom}_{appareil}.png").convert("RGB")
            for l in LARGEURS[appareil]:
                h = round(im.height * l / im.width)
                f = dest / f"{nom}_{appareil}-{l}.webp"
                im.resize((l, h), Image.LANCZOS).save(f, "WEBP", quality=80, method=6)
                total += f.stat().st_size
print(f"{total/1e6:.1f} Mo")
