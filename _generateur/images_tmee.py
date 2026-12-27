# -*- coding: utf-8 -*-
"""Captures de l'appli pour l'accueil de la refonte Tmee (données fictives uniquement), en WebP.
Sources (lecture seule) : les plus récentes de Desktop/captures_2612 et Desktop/captures_validation_2612.
Usage (depuis le dossier site) : py -I _generateur/images_tmee.py"""
from pathlib import Path
from PIL import Image

BUREAU = Path.home() / "Desktop"
SORTIE = Path(__file__).resolve().parent.parent / "assets" / "captures" / "tmee"
# nom sur le site : (fichier source, hauteur gardée depuis le haut)
SOURCES = {
    # Tableau de bord gratuit : PROVISOIRE, la capture avec « Vos chiffres à améliorer » manque (demandée)
    "tableau_de_bord_gratuit": ("captures_validation_2612/3a_tableau_de_bord_chromium.png", 720),
    "connexion_amazon": ("captures_validation_2612/1b_amazon_valide_chromium.png", 720),
    "couts_de_revient": ("captures_validation_2612/2b_couts_10_produits_chromium.png", 720),
    "smart_planning": ("captures_2612/apres3/d95_planning_aujourdhui_chromium.png", 720),
    "smart_pricing": ("captures_2612/apres2/d95_pricing_ensemble_chromium.png", 720),
    "analyses": ("captures_2612/apres2/d95_analyses_ensemble_chromium.png", 720),
    "objectifs": ("captures_2612/apres2/d95_objectifs_ensemble_chromium.png", 720),
    "fiscalite": ("captures_2612/apres2/d95_fiscalite_chromium.png", 720),
}
LARGEURS = (640, 1280)
# Petits écrans : même écran capturé sur iPhone (WebKit), haut de page seulement (1170 × 1560 → 390 × 520 en CSS)
TELEPHONE = {nom: src.replace("_chromium.png", "_webkit-iphone.png") for nom, (src, _) in SOURCES.items()}


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    for nom, (src, h) in SOURCES.items():
        im = Image.open(BUREAU / src).convert("RGB")
        im = im.crop((0, 0, im.width, min(h, im.height)))
        for l in LARGEURS:
            r = im.resize((l, round(im.height * l / im.width)), Image.LANCZOS) if l != im.width else im
            f = SORTIE / f"{nom}-{l}.webp"
            r.save(f, "WEBP", quality=80, method=6)
            print(f.name, r.size, f.stat().st_size // 1024, "Ko")
        im = Image.open(BUREAU / TELEPHONE[nom]).convert("RGB")
        im = im.crop((0, 0, im.width, min(1560, im.height)))
        r = im.resize((780, round(im.height * 780 / im.width)), Image.LANCZOS)
        f = SORTIE / f"{nom}-tel-780.webp"
        r.save(f, "WEBP", quality=78, method=6)
        print(f.name, r.size, f.stat().st_size // 1024, "Ko")


if __name__ == "__main__":
    main()
