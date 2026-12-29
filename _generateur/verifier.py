# -*- coding: utf-8 -*-
"""Vérification automatique du site vitrine (5 langues). Usage (depuis le dossier site) : py -I _generateur/verifier.py
Contrôle : expressions interdites, liens vers une démo, mentions obligatoires, hreflang réciproques, canonical,
sitemap, images (présentes, texte alternatif, chargement différé), liens internes et ancres, liens externes (HTTP)."""
import html, importlib.util, re, sys, urllib.error, urllib.request
from html.parser import HTMLParser
from pathlib import Path

ICI = Path(__file__).resolve().parent
SITE = ICI.parent
spec = importlib.util.spec_from_file_location("generer", ICI / "generer.py")
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
DOMAINE = G.DOMAINE
CLES = G.CLES

INTERDITS_COMMUNS = [r"d[ée]mo\b", r"\bdemo", r"lifetime", r"leader", r"★", r"testimonial", r"n°\s?1\b",
                     r"\+\s?\d+\s?(vendeurs|sellers|clientes|customers|clients|Verkäufer|venditori)", r"aujourd.hui_telephone|app_aujourdhui"]
# Protection des données : aucune promesse absolue, aucun chiffrement ni certification non confirmés.
INTERDITS_DONNEES = [r"personne ne peut", r"nobody can|no one can", r"nadie puede", r"niemand kann", r"nessuno può",
                     r"chiffrement|chiffré", r"encrypt", r"cifrad|encriptad", r"verschlüssel", r"crittograf|cifratur",
                     r"certifi|zertifi|ISO ?27001|SOC ?2|HDS", r"100 ?% ?(sécuris|secure|segur|sicher|sicur)",
                     r"inviolable|unhackable|infalible|unknackbar|inattaccabil", r"passerelle sécurisée|secure gateway|pasarela segura|sichere Schnittstelle|collegamento sicuro",
                     r"risque zéro|zero risk|riesgo cero|null Risiko|rischio zero",
                     # Copilote IA : Claude (14/12), puis ChatGPT, comme la liste de la page Abonnement de l'appli en
                     # production (27/12, « Assistant IA (Claude ou ChatGPT) ») ; aucun autre assistant.
                     r"Gemini|Mistral|Le Chat",
                     # 29/12 : le plugin ChatGPT n'est pas encore validé par OpenAI : « Claude ; ChatGPT bientôt ».
                     r"Claude (ou|or|o|oder) ChatGPT",
                     # Confidentialité : version 1.7 depuis le 14/12 ; CGV/CGU : version 1.7 depuis le 26/12
                     # (api.lmm-solutions.com/api/legal/current-versions, 29/12).
                     r"confidentialite\"[^\n]{0,200}v1\.6", r"(v|version |versión |Version |versione )1\.[0-6]\b",
                     # Copilote IA, double authentification et application téléphone sont disponibles (14/12) : plus au futur.
                     # TVA (14/12) : plus de « TVA française de 20 % en sus » pour tous ; TVA selon le pays et le statut du client.
                     r"TVA française de 20|20\s?% French VAT|IVA francés del 20|20\s?% französische|IVA francese del 20",
                     r"ne recevra jamais|will never receive|nunca recibirá|wird nie Ihre|non riceverà mai|pas encore disponible|not available yet|todavía no está disponible|noch nicht verfügbar|non è ancora disponibile"]
OBLIG_DONNEES = [r"Francfort|Frankfurt|Fráncfort|Francoforte", r"30", r"https://app\.lmm-solutions\.com/confidentialite",
                 r"v1\.7"]
OBLIG_AUTRES_PLACES = {"fr": [r"Cdiscount", r"Fnac", r"ManoMano"], "en": [r"eBay", r"Cdiscount", r"Kaufland"],
                       "es": [r"PcComponentes", r"El Corte Inglés", r"Carrefour"], "de": [r"Kaufland", r"Otto", r"eBay"],
                       "it": [r"eBay", r"ManoMano", r"ePRICE"]}
INTERDITS = {
    "fr": [r"à vie", r"mises? à jour inclus", r"garanti", r"\bmeilleur", r"témoignage", r"avis client", r"numéro 1",
           r"bêta sur invitation", r"2 mois offerts", r"des centaines|des milliers", r"automatiquement (vos|les) prix"],
    "en": [r"updates? included", r"guarantee", r"\bbest\b", r"customer review", r"2 months free", r"hundreds of|thousands of",
           r"automatically (change|update)s? (your )?prices"],
    "es": [r"de por vida", r"garantiz", r"\bel mejor\b|\bla mejor\b", r"testimonio", r"reseña", r"opiniones de clientes",
           r"cientos de|miles de", r"2 meses gratis"],
    "de": [r"lebenslang", r"garantiert", r"\bder beste\b|\bdie beste\b|\bdas beste\b", r"Kundenbewertung", r"Erfahrungsbericht",
           r"Hunderte|Tausende", r"2 Monate gratis"],
    "it": [r"a vita", r"garanti", r"\bil migliore\b|\bla migliore\b", r"testimonianz", r"recension", r"centinaia di|migliaia di",
           r"2 mesi gratis"],
}
OBLIG_TOUTES = [r"login#inscription"]
OBLIG_PRIX = [r"14,90|€14\.90", r"29,90|€29\.90", r"17,88|€17\.88", r"35,88|€35\.88", 
                            r"sans carte bancaire|no credit card|sin tarjeta|ohne Kreditkarte|senza carta",
              r"[Ss]ans engagement|[Nn]o commitment|[Ss]in compromiso|[Oo]hne Vertragsbindung|[Ss]enza vincoli"]
OBLIG_TVA = [r"autoliquidation|reverse charge|inversión del sujeto pasivo|Reverse-Charge",
             r"établi en France|established in France|establecido en Francia|in Frankreich ansässigen|stabilito in Francia"]
OBLIG_TARIFS = [r"mailto:contact@lmm-solutions\.com",
                r"hors de France|outside France|fuera de Francia|außerhalb Frankreichs|fuori dalla Francia"]
# Mention de langue de l'appli (28/12) : FR, EN, ES, IT disponibles, l'allemand arrive bientôt ; sur les 5 langues.
OBLIG_ETRANGER = {"fr": r"disponible en français, anglais, espagnol et italien",
                  "en": r"available in French, English, Spanish and Italian",
                  "es": r"disponible en francés, inglés, español e italiano",
                  "de": r"auf Französisch, Englisch, Spanisch und Italienisch verfügbar",
                  "it": r"disponibile in francese, inglese, spagnolo e italiano"}
EN_FRANCAIS = {"en": "(in French", "es": "(en francés", "de": "(auf Französisch", "it": "(in francese"}

class Collecte(HTMLParser):
    def __init__(s):
        super().__init__(); s.liens, s.ids, s.texte, s.imgs, s.alternates, s.canon, s.lang = [], set(), [], [], {}, None, None
        s._script = False
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == "html": s.lang = a.get("lang")
        if "id" in a: s.ids.add(a["id"])
        if tag == "link" and a.get("rel") == "alternate": s.alternates[a.get("hreflang")] = a.get("href")
        if tag == "link" and a.get("rel") == "canonical": s.canon = a.get("href")
        if tag == "img": s.imgs.append(a)
        if tag == "script": s._script = True
        for k in ("href", "src"):
            if a.get(k): s.liens.append(a[k])
        if a.get("srcset"):
            s.liens += [x.strip().split(" ")[0] for x in a["srcset"].split(",")]
    def handle_endtag(s, tag):
        if tag == "script": s._script = False
    def handle_data(s, d):
        if not s._script: s.texte.append(d)

erreurs = []
pages = {}
for code in G.LANGUES:
    for cle in CLES:
        url = G.chemin(code, cle)
        f = SITE / url.strip("/") / "index.html" if url != "/" else SITE / "index.html"
        if not f.exists():
            erreurs.append(f"page absente : {url}"); continue
        brut = f.read_text(encoding="utf-8")
        c = Collecte(); c.feed(brut)
        pages[url] = (code, cle, c, brut)

for url, (code, cle, c, brut) in pages.items():
    visible = html.unescape(" ".join(c.texte))
    alts = " ".join(i.get("alt", "") for i in c.imgs)
    tout = visible + " " + alts + " " + html.unescape(brut)
    for m in INTERDITS_COMMUNS + INTERDITS[code] + INTERDITS_DONNEES:
        for x in re.finditer(m, tout, re.I):
            erreurs.append(f"{url} : expression interdite « {x.group(0)} » …{tout[max(0, x.start()-40):x.end()+30]!r}")
    for l in c.liens:
        if re.search(r"demo", l, re.I): erreurs.append(f"{url} : lien vers une démo {l}")
    oblig = OBLIG_TOUTES + (OBLIG_PRIX if cle in ("accueil", "tarifs") else []) + (OBLIG_TARIFS + OBLIG_AUTRES_PLACES[code] if cle == "tarifs" else [])
    oblig += OBLIG_DONNEES if cle in ("accueil", "donnees") else []
    oblig += OBLIG_TVA if cle in ("accueil", "tarifs") else []
    oblig += [re.escape('href="' + G.chemin(code, "connexion") + '"'), re.escape('href="' + G.chemin(code, "donnees") + '"')]
    oblig.append(OBLIG_ETRANGER[code])
    # Fiche Amazon (20/12) : mention de non-affiliation, exacte, dans le pied de page de chaque page.
    MENTION_AMAZON = {"fr": "Machete est un service indépendant, non affilié à Amazon.",
                      "en": "Machete is an independent service, not affiliated with Amazon.",
                      "es": "Machete es un servicio independiente, no afiliado a Amazon.",
                      "de": "Machete ist ein unabhängiger Dienst und nicht mit Amazon verbunden.",
                      "it": "Machete è un servizio indipendente, non affiliato ad Amazon."}
    pied = brut[brut.rfind("<footer"):] if "<footer" in brut else ""
    if MENTION_AMAZON[code] not in html.unescape(pied):
        erreurs.append(f"{url} : mention « {MENTION_AMAZON[code]} » absente du pied de page")
    # v4 (14/12) : application téléphone, Copilote IA et double authentification « Disponible » ; pilote automatique « Bientôt ».
    app = re.escape(G.chemin(code, "application"))
    if re.search(rf'href="{app}"[^>]*>[^<]*<span class="badge badge-bientot">|href="{app}"[^>]*>[^<]*</a> <span class="badge badge-bientot">', tout):
        erreurs.append(f"{url} : application téléphone encore marquée « Bientôt »")
    if cle == "application": oblig.append(r'<div class="statuts"><span class="badge badge-dispo">')
    if cle == "accueil":
        oblig.append(rf'id="{G.ANCRES["application"]}">\s*<div class="rangee-texte">\s*<div class="rangee-tete">[^\n]*badge-dispo')
        oblig += [r"Claude", r'<span class="surtitre">[^<]*<span class="badge badge-dispo"']
    if cle in ("accueil", "donnees"): oblig.append(r'<h3>[^<]*<span class="badge badge-dispo">')
    if cle == "pricing": oblig.append(r'<div class="statuts">[^\n]*badge-bientot')
    if "tmee" in G.T[code]:
        # Refonte Tmee (27/12) : l'accueil montre les 3 cartes de l'appli (Gratuit, STARTER, ILLIMITÉ), essai de 15 jours
        retirer = {rf'id="{G.ANCRES["application"]}">\s*<div class="rangee-texte">\s*<div class="rangee-tete">[^\n]*badge-dispo',
                   r'<span class="surtitre">[^<]*<span class="badge badge-dispo"'}
        if cle == "accueil":
            retirer |= {OBLIG_TVA[1], r'<h3>[^<]*<span class="badge badge-dispo">'}
            oblig += [r"\b0[\s\u00a0]€|€0\b", r"\b15\b", re.escape(G.T[code]["tmee"]["gratuit"]["liste"][5])]
        oblig = [m for m in oblig if m not in retirer]
        if re.search(r"14 jours|14 days|14-day|14 días|14 Tage|14 giorni", tout):
            erreurs.append(f"{url} : essai de 14 jours (l'essai dure 15 jours depuis la refonte)")
    # 27/12/2026 : le code LANCEMENT ne fonctionne plus dans l'appli : plus aucune mention, dans aucune langue
    for interdit in (r"LANCEMENT", r"2 mois|2 months|2-month|2 meses|2 Monate|2 mesi"):
        if re.search(interdit, tout): erreurs.append(f"{url} : mention retirée : {interdit}")
    for m in oblig:
        if not re.search(m, tout): erreurs.append(f"{url} : mention obligatoire absente : {m}")
    if code != "fr":
        pied = brut[brut.find('<footer'):]
        if pied.count(EN_FRANCAIS[code]) < 3: erreurs.append(f"{url} : textes juridiques sans la mention {EN_FRANCAIS[code]}")
        for juridique in ("/cgv", "/confidentialite", "/mentions-legales"):
            if f'https://app.lmm-solutions.com{juridique}"' not in brut: erreurs.append(f"{url} : lien juridique absent {juridique}")
    # langue, canonical, hreflang
    if c.lang != G.T[code]["lang"]: erreurs.append(f"{url} : lang={c.lang}")
    if c.canon != DOMAINE + url: erreurs.append(f"{url} : canonical {c.canon}")
    attendus = {l: DOMAINE + G.chemin(l, cle) for l in G.LANGUES}
    attendus["x-default"] = DOMAINE + G.chemin("fr", cle)
    if c.alternates != attendus: erreurs.append(f"{url} : hreflang incorrects {c.alternates}")
    for l, h in c.alternates.items():
        cible = h[len(DOMAINE):]
        if cible not in pages: erreurs.append(f"{url} : hreflang {l} vers une page absente {cible}")
        elif DOMAINE + url not in pages[cible][2].alternates.values(): erreurs.append(f"{url} : hreflang non réciproque avec {cible}")
    # sélecteur de langue : chaque langue pointe vers la même page
    for l in G.LANGUES:
        if f'href="{G.chemin(l, cle)}" hreflang="{l}"' not in brut: erreurs.append(f"{url} : sélecteur de langue sans {l}")
    # images
    for i in c.imgs:
        decoratif = "/assets/tmee/" in i.get("src", "") and i.get("alt") == ""   # Tmee : son texte est dans la bulle
        if not i.get("alt") and not decoratif: erreurs.append(f"{url} : image sans texte alternatif {i.get('src')}")
        if "/captures/" in i.get("src", ""):
            if i.get("loading") not in ("lazy", "eager"): erreurs.append(f"{url} : image sans loading {i.get('src')}")
            if not i.get("width") or not i.get("height"): erreurs.append(f"{url} : image sans dimensions {i.get('src')}")
            parties = i["src"].split("/")
            dossier = parties[3]
            if dossier == "tmee":   # refonte Tmee : une capture par langue, assets/captures/tmee/<code>/
                if parties[4] != code: erreurs.append(f"{url} : capture d'une autre langue {i['src']}")
            elif dossier != G.CAPTURES[code]: erreurs.append(f"{url} : capture d'une autre langue {i['src']}")
    differees = sum(i.get("loading") == "lazy" for i in c.imgs)
    if cle == "accueil" and differees < (8 if "tmee" in G.T[code] else 10): erreurs.append(f"{url} : trop peu d'images en chargement différé ({differees})")

# liens internes et ancres
externes = set()
for url, (code, cle, c, brut) in pages.items():
    for l in c.liens:
        if l.startswith(("mailto:", "data:")): continue
        if l.startswith(DOMAINE): l = l[len(DOMAINE):]
        elif l.startswith("http"): externes.add(l.split("#")[0]); continue
        chemin, _, ancre = l.partition("#")
        cible = chemin or url
        if cible in pages:
            if ancre and ancre not in pages[cible][2].ids: erreurs.append(f"{url} : ancre manquante {l}")
        else:
            p = SITE / cible.lstrip("/")
            if p.is_dir(): p = p / "index.html"
            if not p.exists(): erreurs.append(f"{url} : fichier introuvable {l}")

# sitemap
sm = (SITE / "sitemap.xml").read_text(encoding="utf-8")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
if sorted(locs) != sorted(DOMAINE + u for u in pages): erreurs.append(f"sitemap : {len(locs)} adresses pour {len(pages)} pages")
if sm.count('hreflang="x-default"') != len(pages): erreurs.append("sitemap : alternates x-default incomplets")

# aucune capture « Aujourd'hui » du téléphone publiée
for f in (SITE / "assets" / "captures").rglob("*"):
    if "app_aujourdhui" in f.name: erreurs.append(f"capture interdite présente : {f}")

# liens externes
for e in sorted(externes):
    req = urllib.request.Request(e, headers={"User-Agent": "Mozilla/5.0 (verification de liens)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            print(r.status, e); code_http = r.status
        if code_http >= 400: erreurs.append(f"lien externe {code_http} : {e}")
    except urllib.error.HTTPError as x:
        erreurs.append(f"lien externe {x.code} : {e}"); print(x.code, e)
    except Exception as x:
        erreurs.append(f"lien externe en échec : {e} ({x})"); print("ÉCHEC", e, x)

print(f"\n{len(pages)} pages, {len(locs)} adresses dans le sitemap, {len(externes)} liens externes.")
print("\n".join("✗ " + x for x in erreurs) if erreurs else "✓ Aucune erreur.")
sys.exit(1 if erreurs else 0)
