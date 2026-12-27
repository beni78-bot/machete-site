# -*- coding: utf-8 -*-
"""Captures de l'appli pour l'accueil de la refonte Tmee (données fictives uniquement), en WebP, par langue.
Sources (lecture seule) : Desktop/captures_2612 (FR : apres2, apres3 ; DE, EN, ES, IT : langues/<code>) et
Desktop/captures_validation_2612. Sortie : assets/captures/tmee/<code>/<nom>-640|1280.webp (ordinateur, 16:9)
et <nom>-tel-780.webp (iPhone, haut de page).
Usage (depuis le dossier site) : py -I _generateur/images_tmee.py"""
from pathlib import Path
from PIL import Image

BUREAU = Path.home() / "Desktop"
C = BUREAU / "captures_2612"
SITE = Path(__file__).resolve().parent.parent
SORTIE = SITE / "assets" / "captures" / "tmee"
NOMS = ["tableau_de_bord_gratuit", "smart_planning", "smart_pricing", "analyses", "objectifs", "fiscalite"]
D95 = {"smart_planning": "d95_planning_aujourdhui", "smart_pricing": "d95_pricing_ensemble", "analyses": "d95_analyses_ensemble",
       "objectifs": "d95_objectifs_ensemble", "fiscalite": "d95_fiscalite"}


def tableau_gratuit_fr():
    """Capture FR du Tableau de bord gratuit préparée par MACHETE ; à défaut, écran provisoire 3a de l'inscription."""
    d = C / "tableau_de_bord_gratuit"
    ordi = sorted(d.glob("*_chromium.png"), key=lambda f: f.stat().st_mtime) if d.is_dir() else []
    tel = sorted(d.glob("*_webkit-iphone.png"), key=lambda f: f.stat().st_mtime) if d.is_dir() else []
    if ordi and tel:
        return ordi[-1], tel[-1]
    v = BUREAU / "captures_validation_2612"
    return v / "3a_tableau_de_bord_chromium.png", v / "3a_tableau_de_bord_webkit-iphone.png"


def sources(code):
    """{nom: (capture ordinateur, capture iPhone)}"""
    if code == "fr":
        s = {"tableau_de_bord_gratuit": tableau_gratuit_fr()}
        # Smart Planning : vue « semaine » ; l'écran « Aujourd'hui » montre l'ancien dessin de Timee, pas le cube Tmee du 23/12
        dossier = {}
        for nom, f in {**D95, "smart_planning": "d95_planning_semaine"}.items():
            r = C / dossier.get(nom, "apres2")
            s[nom] = (r / f"{f}_chromium.png", r / f"{f}_webkit-iphone.png")
        return s
    L = C / "langues" / code
    s = {"tableau_de_bord_gratuit": (L / "jj_tableau_gratuit_chromium.png", L / "jj_tableau_gratuit_webkit-iphone.png")}
    if code == "en":
        # Pas d'écrans d95 en anglais : captures anglaises déjà publiées sur le site (plus anciennes, à remplacer)
        en = SITE / "assets" / "captures" / "en"
        anciens = {"smart_planning": "smart_planning_aujourdhui", "smart_pricing": "smart_pricing", "analyses": "analyses",
                   "objectifs": "objectifs", "fiscalite": "tva_europe"}
        for nom, f in anciens.items():
            tel = en / f"{f}_telephone-780.webp"
            s[nom] = (en / f"{f}_ordinateur-1600.webp", tel if tel.exists() else None)
        return s
    # Smart Planning : vue « semaine », car l'écran « Aujourd'hui » DE/ES/IT du 24/12 montre encore l'ancien robot
    for nom, f in {**D95, "smart_planning": "d95_planning_semaine"}.items():
        s[nom] = (L / f"{f}_chromium.png", L / f"{f}_webkit-iphone.png")
    return s


def seize_neuviemes(im):
    h = round(im.width * 9 / 16)
    return im.crop((0, 0, im.width, min(h, im.height)))


def main():
    for code in ["fr", "en", "es", "de", "it"]:
        out = SORTIE / code
        out.mkdir(parents=True, exist_ok=True)
        for nom, (ordi, tel) in sources(code).items():
            im = seize_neuviemes(Image.open(ordi).convert("RGB"))
            for l in (640, 1280):
                im.resize((l, round(l * 9 / 16)), Image.LANCZOS).save(out / f"{nom}-{l}.webp", "WEBP", quality=80, method=6)
            if tel is None:   # pas de version téléphone : la capture ordinateur sert aussi sur téléphone
                tel_im = im.resize((780, round(780 * 9 / 16)), Image.LANCZOS)
            else:
                t = Image.open(tel).convert("RGB")
                t = t.resize((780, round(t.height * 780 / t.width)), Image.LANCZOS)
                tel_im = t.crop((0, 0, 780, min(1040, t.height)))
            tel_im.save(out / f"{nom}-tel-780.webp", "WEBP", quality=78, method=6)
            print(code, nom, Path(ordi).parent.name + "/" + Path(ordi).name, tel_im.size)


if __name__ == "__main__":
    main()
