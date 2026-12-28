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
    """Capture FR du Tableau de bord gratuit faite par MACHETE le 27/12 (compte fictif « Camille Martin »), choisie
    par le propriétaire : plan_gratuit_tableau_constats (sans le pied de page, qui montre d'anciennes versions des CGV)."""
    d = C / "tableau_de_bord_gratuit"
    return d / "plan_gratuit_tableau_constats_chromium.png", d / "plan_gratuit_tableau_constats_webkit-iphone.png"


# Recadrages iPhone particuliers : (haut, hauteur gardée en pixels source). Par défaut : (0, 1560).
# FR, Tableau de bord gratuit : 40 px retirés en haut (carré blanc parasite de la capture), hauteur entière gardée
# pour montrer « Vos chiffres à améliorer » ; la capture s'arrête avant le pied de page.
RECADRAGE_TEL = {("fr", "tableau_de_bord_gratuit"): (40, 1952)}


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
        # Captures anglaises faites par MACHETE le 28/12 (compte fictif, appli en anglais), Desktop/captures_2812/vitrine_en.
        # Smart Planning : écran « Today », qui montre le nouveau Tmee ; Smart Pricing : vue « Recommendations ».
        E = BUREAU / "captures_2812" / "vitrine_en"
        en = {"tableau_de_bord_gratuit": "tableau_de_bord_gratuit/plan_gratuit_tableau_constats",
              "smart_planning": "smart_planning/planning_aujourdhui", "smart_pricing": "smart_pricing/pricing_recommandations",
              "analyses": "analyses/analyses_ensemble", "objectifs": "objectifs/objectifs_ensemble",
              "fiscalite": "fiscalite/fiscalite_ensemble"}
        return {nom: (E / f"{f}_ordinateur.png", E / f"{f}_iphone.png") for nom, f in en.items()}
    # Smart Planning : vue « semaine », car l'écran « Aujourd'hui » DE/ES/IT du 24/12 montre encore l'ancien robot
    for nom, f in {**D95, "smart_planning": "d95_planning_semaine"}.items():
        s[nom] = (L / f"{f}_chromium.png", L / f"{f}_webkit-iphone.png")
    return s


def seize_neuviemes(im):
    h = round(im.width * 9 / 16)
    return im.crop((0, 0, im.width, min(h, im.height)))


def main(codes):
    for code in codes:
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
                haut, hauteur = RECADRAGE_TEL.get((code, nom), (0, 1560))
                t = t.crop((0, haut, t.width, min(haut + hauteur, t.height)))
                tel_im = t.resize((780, round(t.height * 780 / t.width)), Image.LANCZOS)
            tel_im.save(out / f"{nom}-tel-780.webp", "WEBP", quality=78, method=6)
            print(code, nom, Path(ordi).parent.name + "/" + Path(ordi).name, tel_im.size)


if __name__ == "__main__":
    # Usage : py -I _generateur/images_tmee.py [codes…] (par défaut les 5 langues)
    import sys
    main(sys.argv[1:] or ["fr", "en", "es", "de", "it"])
