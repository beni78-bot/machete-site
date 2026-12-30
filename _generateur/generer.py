# -*- coding: utf-8 -*-
"""Génère le site vitrine en 5 langues (accueil, tarifs, 9 pages de fonctions, connexion directe à Amazon,
protection des données) et le sitemap.

Usage (depuis le dossier site) : py -I _generateur/generer.py
Les textes sont dans _generateur/textes_<langue>.py ; les captures WebP dans assets/captures/<fr|en|es>/
(produites par _generateur/images.py). Ce dossier commence par « _ » : GitHub Pages ne le publie pas.
Après une modification de texte : relancer ce script, puis la vérification automatique."""
import importlib.util, json
from pathlib import Path

ICI = Path(__file__).resolve().parent
SITE = ICI.parent
DOMAINE = "https://lmm-solutions.com"
INSCRIPTION = "https://app.lmm-solutions.com/login#inscription"
CONNEXION = "https://app.lmm-solutions.com/login"
DATE = "2026-12-13"
LANGUES = ["fr", "en", "es", "de", "it"]
CAPTURES = {"fr": "fr", "en": "en", "es": "es", "de": "en", "it": "en"}   # DE et IT : captures anglaises
FONCTIONS = ["ventes", "planning", "stocks", "pricing", "objectifs", "publicite", "tva", "catalogue", "application"]
# Pages hors de la liste des fonctions de l'accueil : connexion directe (gabarit de fonction) et protection des données.
AUTRES_PAGES = ["connexion", "donnees"]
CLES = ["accueil", "tarifs"] + FONCTIONS + AUTRES_PAGES
ANCRES = {"ventes": "suivi", "planning": "planning", "stocks": "stocks", "pricing": "pricing", "objectifs": "objectifs",
          "publicite": "publicite", "tva": "tva", "catalogue": "catalogue", "application": "application"}
# Captures de chaque fonction : écran principal (ordinateur, téléphone) et écrans complémentaires.
# L'onglet « Aujourd'hui » de l'application téléphone n'est jamais montré (pas encore ouvert aux clients).
ECRANS = {
    "ventes": ("tableau_de_bord", "tableau_de_bord",
               [("suivi_ventes_aujourdhui", "ordinateur"), ("suivi_ventes_mois", "ordinateur"),
                ("analyses", "ordinateur"), ("suivi_ventes_aujourdhui", "telephone")]),
    "planning": ("smart_planning_aujourdhui", "smart_planning_aujourdhui",
                 [("smart_planning_semaine", "ordinateur"), ("smart_planning_semaine", "telephone")]),
    "stocks": ("stocks", "stocks", []),
    "pricing": ("smart_pricing", "smart_pricing", []),
    "objectifs": ("objectifs", "objectifs", [("performance", "ordinateur"), ("performance", "telephone")]),
    "publicite": ("publicite", "publicite", []),
    "tva": ("tva_europe", "tva_europe", []),
    "catalogue": ("catalogue_noms_photos", "catalogue_noms_photos", [("catalogue_modifier", "ordinateur")]),
    "application": (None, "app_ventes", [("app_stocks", "telephone")]),
    "connexion": ("suivi_ventes_aujourdhui", "suivi_ventes_aujourdhui", [("stocks", "ordinateur"), ("smart_pricing", "ordinateur")]),
}
DIMS = {"ordinateur": ((960, 1600), (1600, 1000)), "telephone": ((390, 780), (780, 1688))}

ICONES = {
    "ventes": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "planning": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15l2 2 4-4"/>',
    "stocks": '<path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8M12 13v8"/>',
    "pricing": '<path d="M20.6 13.4l-7.2 7.2a2 2 0 01-2.8 0L3 13V3h10l7.6 7.6a2 2 0 010 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "objectifs": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "publicite": '<path d="M3 11l15-6v14L3 13z"/><path d="M7 12.5V18a2 2 0 004 0v-4"/>',
    "tva": '<path d="M3 21h18M5 21V10M19 21V10M9 21V10M15 21V10M2 10l10-6 10 6z"/>',
    "catalogue": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/>',
    "application": '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "ia": '<path d="M12 3l1.9 5.6L19.5 10l-5.6 1.9L12 17.5l-1.9-5.6L4.5 10l5.6-1.4z"/>',
    "parrainage": '<path d="M16 21v-2a4 4 0 00-4-4H6a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/>',
    "lien": '<path d="M10 13a5 5 0 007.5.5l3-3a5 5 0 00-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 00-7.5-.5l-3 3a5 5 0 007 7l1.7-1.7"/>',
    "import": '<path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
    "bouclier": '<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/>',
    "cadenas": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',
    "grille": '<path d="M4 4h16v16H4z"/><path d="M4 9h16M9 20V9"/>',
    "courbe": '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
    "horloge": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "serenite": '<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/>',
    "ecran": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 4v5"/>',
    "langue": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',
    "connexion": '<path d="M10 13a5 5 0 007.5.5l3-3a5 5 0 00-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 00-7.5-.5l-3 3a5 5 0 007 7l1.7-1.7"/>',
    "europe": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "acheteur": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/>',
    "email": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
}
COULEURS = {"ventes": "", "planning": "bleu", "stocks": "ambre", "pricing": "violet", "objectifs": "bleu",
            "publicite": "", "tva": "violet", "catalogue": "ambre", "application": "bleu",
            "connexion": "bleu"}
BADGES = {"dispo": "badge-dispo", "nouveau": "badge-dispo", "bientot": "badge-bientot", "beta": "badge-beta",
          "connexion": "badge-beta"}


def ico(nom, taille=22):
    return (f'<svg width="{taille}" height="{taille}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES[nom]}</svg>')


def charger(code):
    spec = importlib.util.spec_from_file_location(f"textes_{code}", ICI / f"textes_{code}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.T


T = {c: charger(c) for c in LANGUES}


def chemin(code, cle):
    return T[code]["chemins"][cle]


def image(code, nom, appareil, classe="", charge="lazy", sizes=None, alt=None):
    t = T[code]
    dossier = CAPTURES[code]
    (petite, grande), (l, h) = DIMS[appareil]
    from PIL import Image   # hauteur réelle (29/12 : la capture Publicité est recadrée au-dessus des textes internes)
    with Image.open(SITE / f"assets/captures/{dossier}/{nom}_{appareil}-{grande}.webp") as im:
        l, h = im.size
    alt = alt or (t["alt"][nom] + (t["ui"]["alt_tel"] if appareil == "telephone" else "") + t["ui"]["alt_fictif"])
    base = f"/assets/captures/{dossier}/{nom}_{appareil}"
    sizes = sizes or ("(max-width: 960px) 92vw, 720px" if appareil == "ordinateur" else "(max-width: 640px) 46vw, 240px")
    prio = ' fetchpriority="high"' if charge == "eager" else ""
    return (f'<img class="{classe}" src="{base}-{grande}.webp" srcset="{base}-{petite}.webp {petite}w, '
            f'{base}-{grande}.webp {grande}w" sizes="{sizes}" width="{l}" height="{h}" loading="{charge}" '
            f'decoding="async"{prio} alt="{alt}">')


def badges(code, statuts):
    return " ".join(f'<span class="badge {BADGES[b]}">{texte}</span>' for b, texte in statuts)


# ------------------------------------------------------------------------------------------------ gabarit
def tete(code, cle, titre, description, og_titre=None, ld=None):
    t = T[code]
    alternates = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{DOMAINE}{chemin(c, cle)}">' for c in LANGUES)
    ld_html = f'\n<script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False)}\n</script>' if ld else ""
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{DOMAINE}{chemin(code, cle)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{DOMAINE}{chemin('fr', cle)}">
<meta name="theme-color" content="#0A1E37">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['og']}">
<meta property="og:site_name" content="Machete">
<meta property="og:title" content="{og_titre or titre}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{DOMAINE}{chemin(code, cle)}">
<meta property="og:image" content="{DOMAINE}/assets/partage.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/marque/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/marque/icone-180.png">
<link rel="preload" href="/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/vitrine.css">{ld_html}
</head>
<body>
<a class="saut" href="#contenu">{t['ui']['saut']}</a>
"""


COURANT, ACTIF = ' aria-current="page"', ' aria-current="true"'


def entete(code, cle):
    t, u = T[code], T[code]["ui"]
    accueil = chemin(code, "accueil")
    sous = "\n".join(f'          <a href="{chemin(code, f)}"{COURANT if f == cle else ""}>'
                     f'{t["fonctions"][f]["menu"]}</a>' for f in FONCTIONS)
    langues = "".join(
        f'<a{ACTIF if c == code else ""} href="{chemin(c, cle)}" hreflang="{c}" lang="{c}" '
        f'title="{T[c]["nom"]}">{c.upper()}</a>' for c in LANGUES)
    tarifs_courant = ' aria-current="page"' if cle == "tarifs" else ""
    return f"""
<header class="entete" id="entete">
  <div class="conteneur">
    <a class="logo" href="{accueil}" aria-label="{u['accueil_label']}"><img src="/assets/marque/logo-machete-wordmark.webp" alt="Machete" width="129" height="30"></a>
    <button class="bouton-menu" type="button" aria-expanded="false" aria-controls="navigation" data-ouvrir="{u['menu']}" data-fermer="{u['fermer']}">{u['menu']}</button>
    <nav class="nav" id="navigation" aria-label="{u['nav_label']}">
      <div class="menu">
        <button type="button" aria-haspopup="true">{u['nav_fonctions']}</button>
        <div class="sous-menu">
{sous}
          <a href="{chemin(code, 'connexion')}"{COURANT if cle == 'connexion' else ''}>{t['fonctions']['connexion']['menu']} <span class="badge badge-beta">{u['places_limitees']}</span></a>
        </div>
      </div>
      <a href="{chemin(code, 'tarifs')}"{tarifs_courant}>{u['nav_tarifs']}</a>
      <div class="menu">
        <button type="button" aria-haspopup="true">{u['nav_ressources']}</button>
        <div class="sous-menu">
          <a href="https://blog.lmm-solutions.com" hreflang="fr">{u['blog']}</a>
          <a href="{chemin(code, 'donnees')}"{COURANT if cle == 'donnees' else ''}>{u['donnees_menu']}</a>
          <a href="{accueil}#faq">{u['faq']}</a>
          <a href="mailto:contact@lmm-solutions.com">{u['ecrire']}</a>
        </div>
      </div>
      <a class="optionnel" href="{accueil}#histoire">{u['apropos']}</a>
    </nav>
    <div class="langue" role="navigation" aria-label="{u['langue_label']}">{langues}</div>
    <div class="actions-entete">
      <a class="lien-connexion" href="{CONNEXION}">{u['connexion']}</a>
      <a class="btn btn-principal btn-petit" href="{INSCRIPTION}">{u['essayer']}</a>
    </div>
  </div>
</header>
"""


def pied(code):
    t, u, p = T[code], T[code]["ui"], T[code]["ui"]["pied"]
    accueil = chemin(code, "accueil")
    fonctions = "\n".join(f'          <li><a href="{chemin(code, f)}">{t["fonctions"][f]["menu"]}</a></li>' for f in FONCTIONS + ["connexion"])
    langues = "\n".join(f'          <li><a href="{chemin(c, "accueil")}" hreflang="{c}" lang="{c}">{T[c]["nom"]}</a></li>'
                        for c in LANGUES if c != code)
    hl = '' if code == "fr" else ' hreflang="fr"'
    return f"""
<footer class="pied">
  <div class="conteneur">
    <div class="colonnes colonnes-5">
      <div>
        <img class="logo-pied" src="/assets/marque/logo-machete-wordmark-clair.webp" alt="Machete" width="122" height="28">
        <p style="margin:0 0 10px">{p['slogan']}</p>
        <a href="mailto:contact@lmm-solutions.com">contact@lmm-solutions.com</a>
      </div>
      <nav aria-label="{u['nav_fonctions']}">
        <h2>{u['nav_fonctions']}</h2>
        <ul>
{fonctions}
        </ul>
      </nav>
      <nav aria-label="{p['produit']}">
        <h2>{p['produit']}</h2>
        <ul>
          <li><a href="{chemin(code, 'tarifs')}">{u['nav_tarifs']}</a></li>
          <li><a href="{chemin(code, 'donnees')}">{u['donnees_menu']}</a></li>
          <li><a href="{accueil}#assistant-ia">{p['ia']}</a></li>
          <li><a href="https://blog.lmm-solutions.com" hreflang="fr">{u['blog']}</a></li>
          <li><a href="{accueil}#faq">{u['faq']}</a></li>
          <li><a href="{accueil}#histoire">{u['apropos']}</a></li>
          <li><a href="{CONNEXION}">{u['connexion']}</a></li>
        </ul>
      </nav>
      <nav aria-label="{p['legal']}">
        <h2>{p['legal']}</h2>
        <ul>
          <li><a href="https://app.lmm-solutions.com/cgv"{hl}>{p['cgv']}</a></li>
          <li><a href="https://app.lmm-solutions.com/confidentialite"{hl}>{p['confid']}</a></li>
          <li><a href="https://app.lmm-solutions.com/mentions-legales"{hl}>{p['mentions']}</a></li>
        </ul>
      </nav>
      <nav aria-label="{p['langues']}">
        <h2>{p['langues']}</h2>
        <ul>
{langues}
        </ul>
      </nav>
    </div>
    {note_langue(code)}
    <div class="bas">
      <span>{p['copyright']}</span>
      <span>{p['avert']}</span>
    </div>
  </div>
</footer>

<script src="/assets/vitrine.js" defer></script>
</body>
</html>
"""


def note_langue(code):
    # 29/12 : une seule fois par page, en petit, dans le pied de page (plus en haut des pages ni sous le bloc final).
    n = T[code]["ui"].get("note_langue")
    return f'<p class="note-langue-pied">{n}</p>' if n else ""


def legende_captures(code):
    return f'<p class="legende-captures">{T[code]["ui"]["legende_captures"]}</p>'


def lancement(code, classe="lancement"):
    texte = T[code]["ui"].get("lancement")
    return f'<p class="{classe}">{texte}</p>' if texte else ""


def faq_html(questions):
    return "\n".join(f"      <details>\n        <summary>{q}</summary>\n        <p>{r}</p>\n      </details>"
                     for q, r in questions)


def final(code, titre, texte, secondaire=None):
    u = T[code]["ui"]
    sec = secondaire or (chemin(code, "tarifs"), u["voir_tarifs"])
    return f"""
<section class="section" aria-labelledby="titre-final">
  <div class="conteneur">
    <div class="final">
      <h2 id="titre-final">{titre}</h2>
      <p>{texte}</p>
      <div class="ctas">
        <a class="btn btn-principal" href="{INSCRIPTION}">{u['essai_long']}</a>
        <a class="btn btn-secondaire" href="{sec[0]}">{sec[1]}</a>
      </div>
    </div>
  </div>
</section>
"""


def offres(code, detaillees=False):
    u, p = T[code]["ui"], T[code]["tarifs"]
    def liste(items):
        return "\n".join(f"          <li>{x}</li>" for x in items)
    return f"""    <div class="offres">
      <article class="offre">
        <h3>STARTER</h3>
        <p class="pour">{p['starter_pour']}</p>
        <div class="prix"><b>{p['prix_starter']}</b><span>{p['ht_mois']}</span></div>
        <p class="ttc">{p['ttc_starter']}</p>
        <a class="btn btn-contour" href="{INSCRIPTION}">{u['essai_offre']}</a>
        <ul class="liste-coches">
{liste(p['starter_liste_detail'] if detaillees else p['starter_liste'])}
        </ul>
      </article>
      <article class="offre mise-en-avant">
        <span class="etiquette">{p['etiquette']}</span>
        <h3>ILLIMITÉ{p['illimite_trad']}</h3>
        <p class="pour">{p['illimite_pour']}</p>
        <div class="prix"><b>{p['prix_illimite']}</b><span>{p['ht_mois']}</span></div>
        <p class="ttc">{p['ttc_illimite']}</p>
        <a class="btn btn-principal" href="{INSCRIPTION}">{u['essai_offre']}</a>
        <ul class="liste-coches">
{liste(p['illimite_liste_detail'] if detaillees else p['illimite_liste'])}
        </ul>
      </article>
    </div>"""


# ------------------------------------------------------------------------------------------------ accueil
def page_accueil(code):
    if "tmee" in T[code]:
        return page_accueil_tmee(code)
    t, u, a = T[code], T[code]["ui"], T[code]["accueil"]
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Machete",
          "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "url": DOMAINE + chemin(code, "accueil"),
          "inLanguage": t["lang"], "description": a["ld_description"],
          "publisher": {"@type": "Organization", "name": "LMM SOLUTIONS", "email": "contact@lmm-solutions.com"},
          "offers": [{"@type": "Offer", "name": "STARTER", "price": "14.90", "priceCurrency": "EUR", "valueAddedTaxIncluded": False},
                     {"@type": "Offer", "name": "ILLIMITÉ", "price": "29.90", "priceCurrency": "EUR", "valueAddedTaxIncluded": False}]}
    h = tete(code, "accueil", a["titre"], a["description"], a["og_titre"], ld) + entete(code, "accueil")
    benef = "\n".join(f'      <li><span class="ico">{ico(i)}</span><div><b>{b}</b><span>{s}</span></div></li>'
                      for i, (b, s) in zip(["courbe", "horloge", "serenite", "ecran"], a["benefices"]))
    rangees = []
    for n, f in enumerate(FONCTIONS):
        F = t["fonctions"][f]
        ordi, tel, _ = ECRANS[f]
        if ordi:
            visuel = (f'<div class="duo">{image(code, ordi, "ordinateur", "ecran-ordi")}'
                      f'{image(code, tel, "telephone", "ecran-tel", sizes="(max-width: 640px) 30vw, 170px")}</div>')
        else:
            visuel = (f'<div class="duo duo-tel">{image(code, tel, "telephone", "ecran-tel")}'
                      f'{image(code, ECRANS[f][2][0][0], "telephone", "ecran-tel")}</div>')
        statut = badges(code, F["statut_court"]) if F.get("statut_court") else ""
        rangees.append(f"""    <article class="rangee{' inverse' if n % 2 else ''}" id="{ANCRES[f]}">
      <div class="rangee-texte">
        <div class="rangee-tete"><span class="ico {COULEURS[f]}">{ico(f)}</span>{statut}</div>
        <h3>{F['nom']}</h3>
        <p class="accroche">{F['accroche']}</p>
        <p>{F['resume']}</p>
        <a class="lien-fleche" href="{chemin(code, f)}">{F['lien']}</a>
      </div>
      {visuel}
    </article>""")
    bientot = "\n".join(f"""      <article class="carte{'' if b.get('statut') == 'dispo' else ' bientot'}">
        <div class="tete"><span class="ico{'' if b.get('statut') == 'dispo' else ' ambre'}">{ico(i)}</span>{badges(code, [(b.get('statut', 'bientot'), u['badges'][b.get('statut', 'bientot')])])}</div>
        <h3>{b['nom']}</h3>
        <p class="accroche">{b['accroche']}</p>
        <p>{b['texte']}</p>
      </article>""" for i, b in zip(["ia", "parrainage"], a["bientot"]))
    c2, cb, Fc = a["import_rapports"], a["connexion_bloc"], t["fonctions"]["connexion"]
    secu = cartes_donnees(code)
    points_connexion = "\n".join(f"          <li>{x}</li>" for x in cb["points"])
    ia_liste = "\n".join(f"        <li>{x}</li>" for x in a["ia_liste"])
    bulle = "\n".join(f'      <p class="{k}">{x}</p>' for k, x in a["ia_bulle"])
    histoire = "\n".join(f"      <p>{x}</p>" for x in a["histoire"])
    h += f"""
<main id="contenu">

<section class="heros" aria-labelledby="titre-principal">
  <div class="conteneur">
    <div>
      <span class="pastille"><i></i>{a['pastille']}</span>
      <h1 id="titre-principal">{a['h1']}</h1>
      <p class="chapo">{a['chapo']}</p>
      <div class="ctas">
        <a class="btn btn-principal" href="{INSCRIPTION}">{u['essai_long']}</a>
        <a class="btn btn-secondaire" href="{chemin(code, 'tarifs')}">{u['voir_tarifs']}</a>
      </div>
      <ul class="reassurance">
        <li>{u['reassurance'][0]}</li>
        <li>{u['reassurance'][1]}</li>
      </ul>
      {lancement(code)}
    </div>
    <figure class="heros-visuel">
      <div class="duo duo-heros">{image(code, 'tableau_de_bord', 'ordinateur', 'ecran-ordi', 'eager', '(max-width: 960px) 92vw, 620px')}{image(code, 'tableau_de_bord', 'telephone', 'ecran-tel', 'eager', '(max-width: 640px) 30vw, 150px')}</div>
      <figcaption class="legende-maquette">{u['legende_captures']}</figcaption>
    </figure>
  </div>
</section>

<section class="benefices" aria-label="{a['benefices_label']}">
  <div class="conteneur">
    <ul>
{benef}
    </ul>
  </div>
</section>

<section class="section section-blanche bloc-connexion" id="connexion-amazon" aria-labelledby="titre-connexion">
  <div class="conteneur">
    <article class="rangee">
      <div class="rangee-texte">
        <div class="rangee-tete"><span class="ico bleu">{ico('connexion')}</span><span class="badge badge-beta">{u['places_limitees']}</span></div>
        <span class="surtitre">{Fc['nom']}</span>
        <h2 id="titre-connexion">{cb['titre']}</h2>
        <p>{cb['texte']}</p>
        <ul class="liste-coches">
{points_connexion}
        </ul>
        <a class="lien-fleche" href="{chemin(code, 'connexion')}">{Fc['lien']}</a>
      </div>
      <div class="duo">{image(code, 'suivi_ventes_aujourdhui', 'ordinateur', 'ecran-ordi')}{image(code, 'suivi_ventes_aujourdhui', 'telephone', 'ecran-tel', sizes='(max-width: 640px) 30vw, 170px')}</div>
    </article>
    <div class="connexion connexion-seule">
      <article class="carte">
        <span class="ico" style="flex-shrink:0">{ico('import')}</span>
        <div>
          <h3 style="margin:0 0 6px;font-size:18px">{c2['titre']} <span class="badge badge-dispo">{c2['badge']}</span></h3>
          <p>{c2['texte']}</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section" id="fonctionnalites" aria-labelledby="titre-fonctionnalites">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{u['nav_fonctions']}</span>
      <h2 id="titre-fonctionnalites">{a['h2_fonctions']}</h2>
      <p class="intro">{a['intro_fonctions']}</p>
    </div>
    <div class="rangees">
{chr(10).join(rangees)}
    </div>
    {legende_captures(code)}

    <div class="grille grille-2 bientots">
{bientot}
    </div>

  </div>
</section>

<section class="section section-sombre" id="assistant-ia" aria-labelledby="titre-ia">
  <div class="conteneur ia">
    <div>
      <span class="surtitre">{a['ia_surtitre']} <span class="badge badge-dispo" style="margin-left:6px">{u['badges']['dispo']}</span></span>
      <h2 id="titre-ia">{a['ia_titre']}</h2>
      <p class="intro" style="margin-bottom:24px">{a['ia_intro']}</p>
      <ul class="liste-coches">
{ia_liste}
      </ul>
      <p class="petit">{a['ia_petit']}</p>
    </div>
    <div class="bulle" aria-hidden="true">
{bulle}
      <small style="color:#94A3B8;font-size:12px">{a['ia_legende']}</small>
    </div>
  </div>
</section>

<section class="section section-blanche" id="histoire" aria-labelledby="titre-histoire">
  <div class="conteneur histoire">
    <div>
      <span class="surtitre">{a['histoire_surtitre']}</span>
      <blockquote id="titre-histoire">{a['histoire_titre']}</blockquote>
    </div>
    <div>
{histoire}
      <p class="signature">{a['signature']}</p>
    </div>
  </div>
</section>

<section class="section section-sombre" id="securite" aria-labelledby="titre-securite">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{a['secu_surtitre']}</span>
      <h2 id="titre-securite">{a['secu_titre']}</h2>
      <p class="intro">{a['secu_intro']}</p>
    </div>
    <div class="securite">
{secu}
    </div>
    <p class="centre lien-donnees"><a class="lien-fleche" href="{chemin(code, 'donnees')}">{u['donnees_lien']}</a></p>
  </div>
</section>

<section class="section section-blanche" id="tarifs" aria-labelledby="titre-tarifs">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{u['nav_tarifs']}</span>
      <h2 id="titre-tarifs">{a['tarifs_titre']}</h2>
      <p class="intro">{a['tarifs_intro']}</p>
    </div>
{offres(code)}
    {lancement(code, 'lancement lancement-clair')}
    <p class="mentions-prix">{a['tarifs_mention']}</p>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="titre-faq">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{u['faq']}</span>
      <h2 id="titre-faq">{a['faq_titre']}</h2>
    </div>
    <div class="faq">
{faq_html(a['faq'])}
    </div>
  </div>
</section>
{final(code, a['final_titre'], a['final_texte'])}
</main>
"""
    return h + pied(code)


# ------------------------------------------------------------------------------------------------ refonte Tmee
# Accueil « offre gratuite » guidé par Tmee (27/12/2026). Images de Tmee reprises telles quelles de Desktop/tmee_poses
# (version du 27/12 à 22 h 10, poses nommées d'après le guide des couleurs, fond transparent, rien de redessiné) :
# l'original HD (pose Calme, 256/512 px) pour Tmee en grand ; Joyeux, Attention et Rassuré (fichiers 256 px, nets
# en 2× jusqu'à 128 px CSS) dans les petites bulles. Critique n'est pas utilisé.
POSES = ("joyeux", "attention", "rassure")


def tmee(code, taille=120, bulle=None, classe="", charge="lazy", pose=None):
    """Tmee à `taille` px CSS. Sans pose : original HD, fichier 256 px (≤ 128 px CSS en 2×) ou 512 px (accueil).
    Avec une pose (fichier 256 px) : 128 px CSS au plus."""
    if pose:
        assert pose in POSES and taille <= 128, pose
        img = (f'<img class="tmee-img" src="/assets/tmee/tmee-{pose}-256.webp" width="{taille}" '
               f'height="{taille}" alt="" loading="{charge}" decoding="async">')
    else:
        fichier = 256 if taille <= 128 else 512
        img = (f'<img class="tmee-img" src="/assets/tmee/tmee-hd-{fichier}.webp" '
               f'srcset="/assets/tmee/tmee-hd-256.webp 256w, /assets/tmee/tmee-hd-512.webp 512w" sizes="{taille}px" '
               f'width="{taille}" height="{taille}" alt="" loading="{charge}" decoding="async">')
    b = f'<p class="tmee-bulle">{bulle}</p>' if bulle else ""
    return f'<div class="tmee {classe}">{b}{img}</div>'


def capture_tmee(code, nom, alt, charge="lazy", sizes="(max-width: 960px) 92vw, 880px"):
    base = f"/assets/captures/tmee/{code}/{nom}"
    prio = ' fetchpriority="high"' if charge == "eager" else ""
    # Téléphone : la même page capturée sur iPhone (lisible) ; ordinateur : capture 1280 × 720
    from PIL import Image   # hauteur réelle de la version téléphone (elle varie selon l'écran capturé)
    with Image.open(SITE / base.lstrip("/") .__add__("-tel-780.webp")) as im:
        h_tel = im.height
    return (f'<picture><source media="(max-width: 640px)" srcset="{base}-tel-780.webp" width="780" height="{h_tel}">'
            f'<img class="capture" src="{base}-1280.webp" srcset="{base}-640.webp 640w, {base}-1280.webp 1280w" '
            f'sizes="{sizes}" width="1280" height="720" loading="{charge}" decoding="async"{prio} alt="{alt}"></picture>')


def offres_tmee(code, detaillees=False):
    """Les 3 cartes de la page Abonnement de l'appli : Gratuit, STARTER, ILLIMITÉ."""
    m = T[code]["tmee"]
    g = m["gratuit"]
    coche = lambda x: f"          <li>{x}</li>"
    gratuit = f"""      <article class="offre-t offre-gratuite">
        <h3>{g['nom']}</h3>
        <p class="pour">{g['pour']}</p>
        <div class="prix"><b>{g['prix']}</b><span>{m['par_mois']}</span></div>
        <p class="ttc">{g['duree']}</p>
        <p class="pastilles"><span class="pastille-offre">{g['pastille']}</span><span class="engagement">✓ {m['sans_engagement']}</span></p>
        <a class="btn btn-principal" href="{INSCRIPTION}">{g['bouton']}</a>
        <ul class="liste-coches">
{chr(10).join(coche(x) for x in g['liste'])}
        </ul>
        <p class="plus">{g['plus']}</p>
      </article>"""
    payantes = []
    for c in m["payantes"]:
        liste = "\n".join(coche(x) for x in c["liste"])
        liste = (f'        <ul class="liste-coches">\n{liste}\n        </ul>' if detaillees else
                 f'        <details class="inclus"><summary>{m["voir_tout"]}</summary>\n        <ul class="liste-coches">\n{liste}\n        </ul></details>')
        payantes.append(f"""      <article class="offre-t">
        <h3>{c['nom']}</h3>
        <p class="pour">{c['pour']}</p>
        <div class="prix"><b>{c['prix']}</b><span>{m['ht_mois']}</span></div>
        <p class="ttc">{c['ttc']}</p>
        <p class="pastilles"><span class="pastille-offre pastille-bleue">{c['pastille']}</span><span class="engagement">✓ {m['sans_engagement']}</span></p>
        <a class="btn btn-contour" href="{INSCRIPTION}">{m['essai_bouton']}</a>
        <p class="sous-bouton">{m['essai_sous']}</p>
{liste}
      </article>""")
    return f'    <div class="offres-t">\n{gratuit}\n' + "\n".join(payantes) + "\n    </div>"


def page_accueil_tmee(code):
    t, u, m = T[code], T[code]["ui"], T[code]["tmee"]
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Machete",
          "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "url": DOMAINE + chemin(code, "accueil"),
          "inLanguage": t["lang"], "description": m["description"],
          "publisher": {"@type": "Organization", "name": "LMM SOLUTIONS", "email": "contact@lmm-solutions.com"},
          "offers": [{"@type": "Offer", "name": "Gratuit", "price": "0", "priceCurrency": "EUR"},
                     {"@type": "Offer", "name": "STARTER", "price": "14.90", "priceCurrency": "EUR", "valueAddedTaxIncluded": False},
                     {"@type": "Offer", "name": "ILLIMITÉ", "price": "29.90", "priceCurrency": "EUR", "valueAddedTaxIncluded": False}]}
    h = tete(code, "accueil", m["titre"], m["description"], m["og_titre"], ld) + entete(code, "accueil")
    icones_pb = ["pricing", "tva", "stocks"]   # frais, TVA, ruptures
    cartes_pb = "\n".join(f"""      <article class="carte-t">
        <span class="ico ambre">{ico(i)}</span>
        <h3>{titre}</h3>
        <p>{texte}</p>
      </article>""" for i, (titre, texte) in zip(icones_pb, m["pb_cartes"]))
    points_tdb = "\n".join(f"        <li>{x}</li>" for x in m["tdb_points"])
    etapes = "\n".join(f"""      <li class="etape">
        <span class="numero" aria-hidden="true">{n}</span>
        <h3>{titre}</h3>
        <p>{texte}</p>
      </li>""" for n, (titre, texte) in enumerate(m["etapes"], 1))
    modules = "\n".join(f"""      <article class="module{' inverse' if n % 2 else ''}">
        <div class="module-texte">
          <h3>{nom}</h3>
          <p>{phrase}</p>
        </div>
        <figure class="cadre">{capture_tmee(code, cle, alt)}</figure>
      </article>""" for n, (cle, nom, phrase, alt) in enumerate(m["modules"]))
    donnees = "\n".join(f"""      <article class="carte-t">
        <span class="ico">{ico(i)}</span>
        <h3>{titre}</h3>
        <p>{texte}</p>
      </article>""" for i, titre, texte in m["don_points"])
    points_poche = "\n".join(f"        <li>{x}</li>" for x in m["poche_points"])
    points_ia = "\n".join(f"        <li>{x}</li>" for x in m["ia_points"])
    reassurance = "\n".join(f"        <li>{x}</li>" for x in m["reassurance"])
    h += f"""
<main id="contenu" class="accueil-tmee">

<section class="heros-t" aria-labelledby="titre-principal">
  <div class="conteneur">
    <div class="heros-texte">
      <h1 id="titre-principal">{m['h1']}</h1>
      <p class="chapo">{m['chapo']}</p>
      <a class="btn btn-principal btn-grand" href="{INSCRIPTION}">{m['bouton']}</a>
      <ul class="reassurance-t">
{reassurance}
      </ul>
    </div>
    <figure class="heros-tmee">
      {tmee(code, 260, m['bulle_heros'], 'tmee-heros', 'eager')}
      <figcaption class="masque-visuel">{m['tmee_nom']}</figcaption>
    </figure>
  </div>
</section>

<section class="section section-blanche" id="probleme" aria-labelledby="titre-probleme">
  <div class="conteneur">
    <div class="tete-section">
      <div>
        <span class="surtitre">{m['pb_surtitre']}</span>
        <h2 id="titre-probleme">{m['pb_titre']}</h2>
      </div>
      {tmee(code, 96, m['pb_bulle'], pose='attention')}
    </div>
    <div class="cartes-3">
{cartes_pb}
    </div>
  </div>
</section>

<section class="section" id="tableau-de-bord" aria-labelledby="titre-tdb">
  <div class="conteneur tdb">
    <div class="tdb-texte">
      <span class="surtitre">{m['tdb_surtitre']}</span>
      <h2 id="titre-tdb">{m['tdb_titre']}</h2>
      <p class="intro">{m['tdb_texte']}</p>
      <ul class="liste-coches">
{points_tdb}
      </ul>
      {tmee(code, 96, m['tdb_bulle'], 'tmee-gauche', pose='joyeux')}
    </div>
    <figure class="cadre cadre-grand">{capture_tmee(code, 'tableau_de_bord_gratuit', m['tdb_alt'], sizes='(max-width: 960px) 92vw, 700px')}</figure>
  </div>
</section>

<section class="section section-blanche" id="application" aria-labelledby="titre-poche">
  <div class="conteneur poche">
    <div class="poche-texte">
      <span class="surtitre">{m['poche_surtitre']}</span>
      <h2 id="titre-poche">{m['poche_titre']}</h2>
      <p class="intro">{m['poche_texte']}</p>
      <ul class="liste-coches">
{points_poche}
      </ul>
      <p class="note-section">{m['poche_note']}</p>
      <p><a class="lien-fleche" href="{chemin(code, 'application')}">{m['poche_lien']}</a></p>
    </div>
    <figure class="poche-visuel">
      {image(code, 'app_ventes', 'telephone', 'ecran-tel', sizes='(max-width: 640px) 60vw, 280px', alt=m['poche_alt'])}
      {tmee(code, 96, m['poche_bulle'], 'tmee-poche', pose='joyeux')}
    </figure>
  </div>
</section>

<section class="section section-sombre section-donnees" id="securite" aria-labelledby="titre-donnees">
  <div class="conteneur">
    <div class="tete-section">
      <div>
        <span class="surtitre">{m['don_surtitre']}</span>
        <h2 id="titre-donnees">{m['don_titre']}</h2>
        <p class="intro">{m['don_texte']}</p>
      </div>
      {tmee(code, 96, m['don_bulle'], pose='rassure')}
    </div>
    <div class="cartes-3">
{donnees}
    </div>
    <p class="centre vendeur" id="histoire">{m['don_vendeur']}</p>
    <p class="centre lien-donnees"><a class="lien-fleche" href="{chemin(code, 'donnees')}">{u['donnees_lien']}</a></p>
  </div>
</section>

<section class="section" id="assistant-ia" aria-labelledby="titre-ia">
  <div class="conteneur ia">
    <div class="ia-texte">
      <span class="surtitre">{m['ia_surtitre']}</span>
      <h2 id="titre-ia">{m['ia_titre']}</h2>
      <p class="intro">{m['ia_texte']}</p>
      <ul class="liste-coches">
{points_ia}
      </ul>
      <p class="note-section">{m['ia_note']}</p>
    </div>
    <figure class="ia-visuel">
      {tmee(code, 220, m['ia_bulle'], 'tmee-ia')}
    </figure>
  </div>
</section>

<section class="section section-blanche" id="comment" aria-labelledby="titre-etapes">
  <div class="conteneur">
    <div class="tete-section">
      <div>
        <span class="surtitre">{m['etapes_surtitre']}</span>
        <h2 id="titre-etapes">{m['etapes_titre']}</h2>
      </div>
      {tmee(code, 96, m['etapes_bulle'], pose='rassure')}
    </div>
    <ol class="etapes">
{etapes}
    </ol>
    <p class="centre"><a class="btn btn-principal" href="{INSCRIPTION}">{m['bouton']}</a></p>
  </div>
</section>

<section class="section" id="fonctionnalites" aria-labelledby="titre-plus">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{m['plus_surtitre']}</span>
      <h2 id="titre-plus">{m['plus_titre']}</h2>
      <p class="intro">{m['plus_intro']}</p>
    </div>
    <div class="modules">
{modules}
    </div>
    <article class="assistant">
      {tmee(code, 120)}
      <div>
        <h3>{m['assistant_titre']}</h3>
        <p>{m['assistant_texte']}</p>
      </div>
    </article>
    <p class="legende-captures">{m['captures']}</p>
  </div>
</section>

<section class="section" id="tarifs" aria-labelledby="titre-tarifs">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{m['tarifs_surtitre']}</span>
      <h2 id="titre-tarifs">{m['tarifs_titre']}</h2>
      <p class="intro">{m['tarifs_intro']}</p>
    </div>
{offres_tmee(code)}
    <p class="mentions-prix">{m['tarifs_mention']}</p>
  </div>
</section>

<section class="section section-blanche" id="faq" aria-labelledby="titre-faq">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{u['faq']}</span>
      <h2 id="titre-faq">{m['faq_titre']}</h2>
    </div>
    <div class="faq">
{faq_html(m['faq'])}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="titre-final">
  <div class="conteneur">
    <div class="final-t">
      {tmee(code, 96, m['final_bulle'], pose='joyeux')}
      <h2 id="titre-final">{m['final_titre']}</h2>
      <p>{m['final_texte']}</p>
      <a class="btn btn-principal btn-grand" href="{INSCRIPTION}">{m['bouton']}</a>
    </div>
  </div>
</section>
</main>
"""
    return h + pied(code)


# ------------------------------------------------------------------------------------------------ fonction
def page_fonction(code, f):
    t, u, F, pf = T[code], T[code]["ui"], T[code]["fonctions"][f], T[code]["ui"]["page_fonction"]
    ordi, tel, extras = ECRANS[f]
    h = tete(code, f, F["titre"], F["description"]) + entete(code, f)
    if ordi:
        from PIL import Image   # capture ordinateur recadrée en bandeau (Publicité, 29/12) : centrée face au téléphone
        with Image.open(SITE / f"assets/captures/{CAPTURES[code]}/{ordi}_ordinateur-{DIMS['ordinateur'][0][1]}.webp") as im:
            court = " ecrans-court" if im.height / im.width < 0.45 else ""
        ecrans = f"""    <div class="ecrans{court}">
      <figure class="ecran-grand">{image(code, ordi, 'ordinateur', 'ecran-ordi', 'eager', '(max-width: 960px) 92vw, 840px')}<figcaption>{pf['ordi']}</figcaption></figure>
      <figure class="ecran-tel-grand">{image(code, tel, 'telephone', 'ecran-tel', 'eager', '(max-width: 960px) 60vw, 280px')}<figcaption>{pf['tel']}</figcaption></figure>
    </div>"""
    else:
        ecrans = f"""    <div class="ecrans ecrans-tel">
      <figure class="ecran-tel-grand">{image(code, tel, 'telephone', 'ecran-tel', 'eager', '(max-width: 640px) 80vw, 300px')}<figcaption>{F['legendes'][tel + '_telephone']}</figcaption></figure>
""" + "\n".join(f"""      <figure class="ecran-tel-grand">{image(code, n, 'telephone', 'ecran-tel', 'eager', '(max-width: 640px) 80vw, 300px')}<figcaption>{F['legendes'][n + '_telephone']}</figcaption></figure>"""
                for n, _ in extras) + "\n    </div>"
        extras = []
    galerie = ""
    if extras:
        figs = "\n".join(
            f'      <figure class="{"galerie-ordi" if ap == "ordinateur" else "galerie-tel"}">{image(code, n, ap, "ecran-ordi" if ap == "ordinateur" else "ecran-tel")}'
            f'<figcaption>{F["legendes"][n + "_" + ap]}</figcaption></figure>' for n, ap in extras)
        galerie = f"""
<section class="section section-blanche" aria-labelledby="titre-galerie">
  <div class="conteneur">
    <h2 id="titre-galerie" class="centre">{pf['autres_ecrans']}</h2>
    <div class="galerie">
{figs}
    </div>
    {legende_captures(code)}
  </div>
</section>
"""
    fait = "\n".join(f"        <li>{x}</li>" for x in F["fait"])
    gain = "\n".join(f"        <li>{x}</li>" for x in F["gain"])
    autres = "\n".join(f'      <a class="puce-fonction" href="{chemin(code, g)}"><span class="ico {COULEURS[g]}">{ico(g, 18)}</span>{t["fonctions"][g]["menu"]}</a>'
                       for g in FONCTIONS + ["connexion"] if g != f)
    note = f'\n    <p class="note-fonction">{F["note"]}</p>' if F.get("note") else ""
    h += f"""
<main id="contenu">

<section class="tete-page tete-fonction" aria-labelledby="titre-principal">
  <div class="conteneur">
    <span class="pastille"><i></i>{F['nom']}</span>
    <h1 id="titre-principal">{F['h1']}</h1>
    <p>{F['intro']}</p>
    <div class="statuts">{badges(code, F['statut'])}</div>
    <div class="ctas ctas-centre">
      <a class="btn btn-principal" href="{INSCRIPTION}">{u['essai_long']}</a>
      <a class="btn btn-secondaire" href="{chemin(code, 'tarifs')}">{u['voir_tarifs']}</a>
    </div>
  </div>
</section>

<section class="section section-ecrans" aria-label="{pf['ecrans_label']}">
  <div class="conteneur">
{ecrans}
    {legende_captures(code) if not galerie else ''}
  </div>
</section>

<section class="section" aria-labelledby="titre-fait">
  <div class="conteneur deux-colonnes">
    <div>
      <h2 id="titre-fait">{pf['fait']}</h2>
      <ul class="liste-coches">
{fait}
      </ul>
    </div>
    <div class="encadre-gain">
      <h2>{pf['gain']}</h2>
      <ul class="liste-coches">
{gain}
      </ul>
    </div>
  </div>{note}
</section>
{galerie}
<section class="section{' section-blanche' if not galerie else ''}" aria-labelledby="titre-faq">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{u['faq']}</span>
      <h2 id="titre-faq">{pf['faq'].format(nom=F['nom'])}</h2>
    </div>
    <div class="faq">
{faq_html(F['faq'])}
    </div>
  </div>
</section>
{final(code, pf['final_titre'], pf['final_texte'])}
<nav class="section section-autres" aria-labelledby="titre-autres">
  <div class="conteneur">
    <h2 id="titre-autres" class="centre">{pf['autres']}</h2>
    <div class="puces-fonctions">
{autres}
    </div>
  </div>
</nav>

</main>
"""
    return h + pied(code)


# ------------------------------------------------------------------------------------------------ tarifs
def page_tarifs(code):
    t, u, p = T[code], T[code]["ui"], T[code]["tarifs"]
    h = tete(code, "tarifs", p["titre"], p["description"]) + entete(code, "tarifs")
    inclus = "\n".join(f'        <li><a href="{chemin(code, k)}">{x}</a></li>' if k else f"        <li>{x}</li>"
                       for k, x in p["inclus"])
    h += f"""
<main id="contenu">

<section class="tete-page" aria-labelledby="titre-principal">
  <div class="conteneur">
    <span class="pastille"><i></i>{u['reassurance'][0]}</span>
    <h1 id="titre-principal">{p['h1']}</h1>
    <p>{p['intro']}</p>
    {lancement(code)}
  </div>
</section>

<section class="section" aria-labelledby="titre-formules">
  <div class="conteneur">
    <h2 id="titre-formules" class="masque-visuel">{p['formules']}</h2>
{offres_tmee(code, True) if "tmee" in t else offres(code, True)}

    <p class="hors-france">{ico('langue', 18)}<span>{p['hors_france']}</span></p>
    <p class="hors-france">{ico('grille', 18)}<span>{p['autres_places']}</span></p>

    <div class="commun">
      <h3>{p['inclus_titre']}</h3>
      <ul class="liste-coches">
{inclus}
      </ul>
      <div class="bientot-liste">
        <span><span class="badge badge-beta">{p['connexion_badge']}</span> {p['connexion_texte']} <a href="{chemin(code, 'connexion')}">{t['fonctions']['connexion']['lien']}</a></span>
      </div>
      <div class="bientot-liste" style="border-top:0;padding-top:0;margin-top:10px">
        <span class="badge badge-bientot">{u['badges']['bientot']}</span>
        {' <span aria-hidden="true">·</span> '.join(f'<span>{x}</span>' for x in p['bientot'])}
      </div>
    </div>

    <p class="mentions-prix">{p['mentions']}</p>
  </div>
</section>

<section class="section section-blanche" id="faq" aria-labelledby="titre-faq">
  <div class="conteneur">
    <div class="centre">
      <span class="surtitre">{p['faq_surtitre']}</span>
      <h2 id="titre-faq">{p['faq_titre']}</h2>
    </div>
    <div class="faq">
{faq_html(p['faq'])}
    </div>
  </div>
</section>
{final(code, p['final_titre'], p['final_texte'], (chemin(code, 'accueil') + '#fonctionnalites', p['decouvrir']))}
</main>
"""
    return h + pied(code)


# ------------------------------------------------------------------------------------------------ données
def cartes_donnees(code):
    """Les affirmations vérifiées sur la protection des données (mêmes textes sur l'accueil et sur la page)."""
    u = T[code]["ui"]
    return "\n".join(f"""      <article class="carte">
        <span class="ico">{ico(i)}</span>
        <h3>{b}{' ' + badges(code, [(statut, u['badges'][statut])]) if statut else ''}</h3>
        <p>{s}</p>
      </article>""" for i, b, s, statut in T[code]["donnees"]["points"])


def page_donnees(code):
    u, d = T[code]["ui"], T[code]["donnees"]
    h = tete(code, "donnees", d["titre"], d["description"]) + entete(code, "donnees")
    h += f"""
<main id="contenu">

<section class="tete-page" aria-labelledby="titre-principal">
  <div class="conteneur">
    <span class="pastille"><i></i>{d['pastille']}</span>
    <h1 id="titre-principal">{d['h1']}</h1>
    <p>{d['intro']}</p>
  </div>
</section>

<section class="section section-sombre" aria-label="{d['h1']}">
  <div class="conteneur">
    <div class="securite">
{cartes_donnees(code)}
    </div>
  </div>
</section>

<section class="section section-blanche" id="faq" aria-labelledby="titre-faq">
  <div class="conteneur">
    <div class="centre">
      <h2 id="titre-faq">{u['faq']}</h2>
    </div>
    <div class="faq">
{faq_html(d['faq'])}
    </div>
  </div>
</section>
{final(code, d['final_titre'], d['final_texte'])}
</main>
"""
    return h + pied(code)


# ------------------------------------------------------------------------------------------------ sortie
def ecrire(chemin_url, contenu):
    f = SITE / chemin_url.strip("/") / "index.html" if chemin_url != "/" else SITE / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(contenu, encoding="utf-8", newline="\n")


# Anciennes adresses publiées, redirigées vers la nouvelle (GitHub Pages n'a pas de redirection serveur).
# 28/12 : le site italien passe au « Lei » ; /it/i-tuoi-dati/ devient /it/i-suoi-dati/.
REDIRECTIONS = {"/it/i-tuoi-dati/": "/it/i-suoi-dati/"}


def page_redirection(cible):
    u = DOMAINE + cible
    return (f'<!DOCTYPE html>\n<html lang="it"><head><meta charset="utf-8"><title>Machete</title>'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="{u}">'
            f'<meta http-equiv="refresh" content="0; url={cible}"></head>'
            f'<body><p><a href="{cible}">{u}</a></p></body></html>\n')


def main():
    urls = []
    for ancienne, cible in REDIRECTIONS.items():
        ecrire(ancienne, page_redirection(cible))
    for code in LANGUES:
        ecrire(chemin(code, "accueil"), page_accueil(code))
        ecrire(chemin(code, "tarifs"), page_tarifs(code))
        for f in FONCTIONS + ["connexion"]:
            ecrire(chemin(code, f), page_fonction(code, f))
        ecrire(chemin(code, "donnees"), page_donnees(code))
    cles = CLES
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for cle in cles:
        for code in LANGUES:
            alt = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{DOMAINE}{chemin(c, cle)}"/>' for c in LANGUES)
            alt += f'<xhtml:link rel="alternate" hreflang="x-default" href="{DOMAINE}{chemin("fr", cle)}"/>'
            lignes.append(f"<url><loc>{DOMAINE}{chemin(code, cle)}</loc><lastmod>{DATE}</lastmod>{alt}</url>")
            urls.append(chemin(code, cle))
    lignes.append("</urlset>")
    (SITE / "sitemap.xml").write_text("\n".join(lignes) + "\n", encoding="utf-8", newline="\n")
    print(len(urls), "pages générées")


if __name__ == "__main__":
    main()
