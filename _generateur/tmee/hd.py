# -*- coding: utf-8 -*-
"""Tmee pour le site, depuis l'original HD (copie de SpecialDay-SaaS/docs/cahier des charges/MACHETTE AI/
Tmee_HD_transparent_1254.png, fond transparent). Aucune retouche : simple réduction, en WebP.
Tailles 2× (écrans Retina) : 240 px pour un affichage à 120 px, 520 px pour l'accueil (260 px).
Usage (depuis le dossier site) : py -I _generateur/tmee/hd.py"""
from pathlib import Path
from PIL import Image

ICI = Path(__file__).resolve().parent
SORTIE = ICI.parent.parent / "assets" / "tmee"
TAILLES = (240, 520)

if __name__ == "__main__":
    SORTIE.mkdir(parents=True, exist_ok=True)
    src = Image.open(ICI / "Tmee_HD_transparent_1254.png").convert("RGBA")
    for t in TAILLES:
        f = SORTIE / f"tmee-{t}.webp"
        src.resize((t, t), Image.LANCZOS).save(f, "WEBP", quality=90, alpha_quality=100, method=6)
        print(f.name, f.stat().st_size // 1024, "Ko")
