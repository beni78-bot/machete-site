# Textes à faire relire (vitrine v2, 13/12/2026)

Tous les textes du site sont dans un fichier par langue. Après correction, relancer depuis le dossier `site` :
`py -I _generateur/generer.py` puis `py -I _generateur/verifier.py`.

| Langue | Fichier à relire | Pages concernées | Relecteur |
|---|---|---|---|
| Anglais | `_generateur/textes_en.py` | 11 pages sous `/en/` | personne de langue maternelle anglaise |
| Espagnol | `_generateur/textes_es.py` | 11 pages sous `/es/` | personne de langue maternelle espagnole |
| Allemand | `_generateur/textes_de.py` | 11 pages sous `/de/` | personne de langue maternelle allemande |
| Italien | `_generateur/textes_it.py` | 11 pages sous `/it/` | personne de langue maternelle italienne |
| Français | `_generateur/textes_fr.py` | 11 pages (texte source) | relecture de fond (exactitude des affirmations) |

Les relecteurs n'ont pas besoin de toucher au code : ils peuvent relire les pages générées
(ou les captures du dossier `captures_vitrine_v2`) et noter leurs corrections.

## Ce que chaque fichier contient (dans l'ordre)
1. `ui` : menus, boutons, pied de page, encadré LANCEMENT, mention de langue, légendes.
2. `alt` : textes alternatifs des captures (lus par les lecteurs d'écran et les moteurs de recherche).
3. `fonctions` : les 9 pages de fonction (titre, description pour Google, texte, « ce que fait Machete »,
   « ce que vous y gagnez », questions fréquentes, légendes).
4. `accueil` puis `tarifs`.

## Choix à valider par chaque relecteur
- **Tutoiement / vouvoiement** : anglais neutre (« you ») ; espagnol en **usted** (comme l'application espagnole, validé le 13/12) ; allemand en **Sie** ;
  italien en **tu**. À confirmer selon l'usage des outils pour vendeurs dans chaque pays.
- **Noms des offres** : STARTER et ILLIMITÉ sont gardés tels quels (nom commercial), avec une traduction
  entre parenthèses pour ILLIMITÉ (« unlimited », « ilimitado », « unbegrenzt », « illimitato »).
- **Mention de langue de l'application** (sur chaque page étrangère) : « l'application est aujourd'hui en
  français ; l'anglais et l'espagnol arrivent bientôt ». Rien n'est promis pour l'allemand et l'italien :
  vérifier que la traduction ne le laisse pas entendre.
- **Textes juridiques** : libellés « (in French) », « (en francés) », « (auf Französisch) », « (in francese) ».
  En allemand, « Impressum » et « AGB » sont utilisés pour les mentions légales et les CGV : à confirmer.
- **Termes fiscaux** : TVA = VAT / IVA / Umsatzsteuer (MwSt. pour les prix) / IVA ; « franchise en base »
  et OSS ; « HT / TTC » = excl. VAT / sin IVA / zzgl. MwSt. / IVA esclusa.
- **Formes juridiques françaises** (micro-entreprise, EURL, SASU) : laissées en français, volontairement.
- **Libellés de l'application cités dans les FAQ** : la traduction est suivie du libellé français actuel
  entre parenthèses (« Paramètres › Mes téléphones », « Recalculer le planning »), puisque l'application est en
  français. Vérifier que ces libellés correspondent à la future version anglaise / espagnole quand elle sortira.
- **Exemple de dialogue avec l'assistant IA** : montant fictif « 412 € » et SKU d'exemple, présentés comme
  « échange illustratif, données fictives ».

## Affirmations à vérifier sur le fond (toutes langues, à partir du français)
Ces phrases décrivent le fonctionnement de l'application ; elles ont été écrites d'après le code au 13/12/2026.
- Smart Pricing : « recommandations seulement, aucun prix changé chez Amazon » ; l'analyse se lance à la main ;
  le prix minimum dépend du prix d'achat, des frais Amazon, de la TVA et des réglages.
- Smart Pricing, ventes du jour et application téléphone : nécessitent la connexion directe à Amazon
  (ouverture progressive, places limitées, demande depuis l'écran d'accueil de la première connexion).
- Application téléphone : connexion directe + double authentification ; appairage par
  Paramètres › Mes téléphones ; l'onglet « Aujourd'hui » est présenté comme « Bientôt » (non ouvert aux clients).
- Smart Planning : « Machete ne crée pas vos envois dans Seller Central ».
- Stocks : ventes par jour pondérées sur 7, 14, 30 et 90 jours, jours de rupture exclus ;
  « rupture proche » = moins de jours que transport + réception + marge de sécurité.
- Catalogue : nom court jusqu'à 80 caractères ; photo JPEG, PNG ou WebP ; modification sur ordinateur seulement ;
  rien n'est envoyé à Amazon.
- TVA et Europe : bêta, sur demande ; Machete ne dépose aucune déclaration.
- Publicité : les indicateurs du rapport Amazon Ads sont tous marketplaces confondus.
- Tarifs : encadré « Entreprise établie hors de France ? Écrivez-nous avant de vous abonner », en attendant l'avis
  du comptable sur l'autoliquidation (voir `docs/question_comptable_tva_autoliquidation_ue.md` dans SpecialDay-SaaS).

## Captures
- Site français : captures `fr` ; anglais, allemand et italien : captures `en` ; espagnol : captures `es`.
- Les captures anglaises et espagnoles montrent la version de l'application qui n'est pas encore en ligne :
  une légende l'indique sous chaque groupe de captures (« … version (coming soon), with fictional data »).
- Les noms de produits fictifs restent en français dans toutes les langues (mêmes données fictives).

## Ajouts vitrine v3 (à relire en priorité)
Dans chaque `textes_<langue>.py`, la section « vitrine v3 » à la fin du fichier, plus `ia_intro` et `ia_liste` (accueil).
- **Page « Connexion directe à Amazon »** et bloc de l'accueil : « plus de rapports à télécharger », ventes / stocks / frais
  mis à jour automatiquement, autorisation depuis Seller Central retirable à tout moment, ouverture progressive (places
  limitées), demande depuis l'écran d'accueil de l'application.
- **Page « Vos données, protégées »** et bloc de l'accueil : n'y écrire QUE les six affirmations vérifiées (hébergement à
  Francfort ; chiffres jamais vendus / partagés / utilisés pour d'autres vendeurs ; seul le pays des acheteurs ; connexion
  sans mot de passe par lien e-mail ; assistant IA (bientôt) en filtre, lecture seule, 30 jours
  au plus, coupable à tout moment ; prestataires et durées dans la Politique de confidentialité v1.6).
  Vérifier qu'aucune traduction n'ajoute une promesse absolue (« personne ne peut… »), un chiffrement ou une certification :
  la vérification automatique les refuse dans les 5 langues.
- **Encadré et question « autres places de marché »** : noms choisis par langue (validé le 14/12) — FR Cdiscount, Fnac,
  ManoMano ; EN eBay, Cdiscount, Kaufland ; ES PcComponentes, El Corte Inglés, Carrefour ; DE Kaufland, Otto, eBay ;
  IT eBay, ManoMano, ePRICE. La vérification automatique exige ces noms sur la page tarifs de chaque langue.
- **Double authentification** (décision du 14/12 : les clients n'en ont pas aujourd'hui) : retirée de la carte
  « Connexion sans mot de passe » et de la description de la page « Vos données », dans les 5 langues. Texte : « Vous vous
  connectez par un lien reçu par e-mail, sans mot de passe à retenir. » La carte « Assistant IA » (Bientôt) garde le code de
  double authentification, exigé à l'ouverture.

## Application téléphone « Bientôt » (décision du 14/12)

La double authentification n'est pas encore proposée aux clients : l'application téléphone est signalée « Bientôt »
(menu Fonctionnalités, ligne de l'accueil, liste « Inclus dans les deux formules » des tarifs). En haut de sa page, un badge
« Accès avec la double authentification, bientôt disponible dans votre compte ». FAQ « Qui peut l'utiliser ? » et
« Comment l'installer ? » réécrites sans date promise (« Mon compte » cité en français entre parenthèses hors FR).
À relire : formulation du badge et des deux réponses dans chaque langue.

## Vitrine v4 (14/12/2026) : double authentification, Copilote IA et application téléphone disponibles

- **Double authentification** : en option pour tous les comptes dans « Mon compte » (QR code, codes de secours). Nouvelle
  carte « Double authentification disponible » et nouvelle question dans la FAQ de la page « Vos données ».
- **Copilote IA (Claude)** : badge « Disponible » sur l'accueil (carte et section Assistant IA), carte de la page « Vos
  données » au présent. Conditions écrites partout : double authentification + connexion directe à Amazon (ouverture
  progressive, places limitées) ; lecture seule ; jamais les rapports bruts ni les données des acheteurs ; 30 jours au plus,
  coupable à tout moment. « Les autres assistants IA n'ont pas été testés » : aucun autre assistant n'est nommé
  (la vérification refuse ChatGPT, OpenAI, GPT, Gemini, Mistral, Le Chat).
- **Application téléphone** : « Disponible avec la double authentification » ; l'onglet Aujourd'hui reste « Bientôt ».
  FAQ « Qui peut l'utiliser ? » et « Comment l'installer ? » au présent.
- **Smart Pricing** : toujours « recommandations » ; badge « Bientôt : pilote automatique » sur sa page et dans la liste
  « Bientôt » des tarifs (avec Parrainage et l'onglet Aujourd'hui).
- **Politique de confidentialité** : v1.7 (pied de page, page « Vos données », section IA). Les CGV/CGU restent en v1.6.
- À relire dans chaque langue : « Disponible / Available / Disponible / Verfügbar / Disponibile », « pilote automatique »
  (EN autopilot, ES piloto automático, DE Autopilot, IT pilota automatico), « codes de secours » (backup codes, códigos de
  respaldo, Backup-Codes, codici di backup), « application d'authentification ».

## TVA sur les tarifs (v4, 14/12/2026)

« TVA française de 20 % en sus » est remplacé partout par : « Prix hors taxes. TVA applicable selon le pays
d'établissement et le statut fiscal du client ; autoliquidation pour les professionnels européens éligibles. »
Le prix TTC reste en petit, « pour un client établi en France » (17,88 € et 35,88 €). L'encadré « Entreprise établie
hors de France ? Écrivez-nous avant de vous abonner » reste en place jusqu'à nouvel ordre.
À relire (termes fiscaux) : EN reverse charge ; ES inversión del sujeto pasivo ; DE Reverse-Charge-Verfahren ;
IT inversione contabile (reverse charge) ; « pays d'établissement » et « statut fiscal » dans chaque langue.
