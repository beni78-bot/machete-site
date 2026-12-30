# Refonte Tmee : termes à faire relire par un natif (EN, ES, DE, IT)

Traduction du 27/12/2026, dans `_generateur/textes_<langue>.py`, bloc « refonte Tmee ».
Vouvoiement partout (Sie, usted, Lei). On écrit « voir / comprendre / savoir », jamais de promesse de gain.
Les cartes de tarifs (Gratuit, STARTER, ILLIMITÉ, 18 fonctions) reprennent mot pour mot la traduction de la page
Abonnement de l'appli (`frontend/src/i18n/<langue>.js`, production) : une correction là doit aussi être faite dans l'appli.

## Pour les 4 langues
- L'accroche traduit « gagner » (make, gana, verdienen, guadagna). Ici c'est une question, pas une promesse : à confirmer.
- « ILLIMITÉ » reste en français, suivi de sa traduction entre parenthèses, comme sur le site actuel. Dans l'appli, la ligne « + Smart Planning… » dit « Unlimited », « Ilimitado », « Unbegrenzt », « Illimitato ».
- La prononciation de Tmee (« Tee-mee » en anglais, « Ti-mi » ailleurs).
- Mention de langue (28/12, sur les 5 langues) : « l'appli est disponible en français, anglais, espagnol et italien ; l'allemand arrive bientôt ». La FAQ « L'appli existe-t-elle dans ma langue ? » et la légende des captures ont été alignées (plus de « bientôt » pour EN, ES, IT). En DE et IT, les pages de fonctions montrent encore les captures anglaises : c'est dit dans la FAQ.
- Les bulles de Tmee : ton chaleureux et familier, mais toujours au vouvoiement.

## Anglais (britannique, comme l'appli : « Personalised »)
- « cost prices » (terme de l'appli ; on pourrait aussi dire « product costs » ou « COGS »).
- « stock-outs », « fulfilment fees », « listings ».
- « Shall I show you around? », « I do the maths. », « Shall we look together? ».
- « Pay simulation » (appli) : peu clair en anglais (rémunération du dirigeant).

## Espagnol (usted)
- « tarifas de Amazon » pour « frais » (on pourrait aussi dire « comisiones »).
- « costes de compra » (appli) et « roturas de stock ».
- « IVA repercutido / soportado / por ingresar » : termes d'Espagne, à vérifier.
- Incohérence : « Sin compromiso » (appli) et « Sin compromiso de permanencia » (site).
- « tiendas europeas » (appli) et « marketplaces » (ailleurs sur le site).
- « ¿Le enseño todo? », « gestor o asesor contable », « plan Gratis ».

## Allemand (Sie)
- « Selbstkosten » (appli) : à comparer avec « Einkaufspreis » ou « Wareneinsatz », plus parlants pour un vendeur.
- Incohérence : « Ohne Verpflichtung » (appli) et « Ohne Vertragsbindung » (site).
- « Lagerengpässe », « Angebote » (pour les annonces), « netto / Monat ».
- « Darf ich Sie herumführen? », « Das Rechnen übernehme ich. » (corrigé : « Ich übernehme die Rechnung » pouvait se comprendre « je paie l'addition »).
- Le nom du plan entre guillemets : « Plan „Kostenlos“ ».

## Italien (Lei sur tout le site depuis le 28/12)
- Tout le site italien est passé au « Lei », avec la majuscule de politesse (Suo, Le, La). À relire en entier : pages de fonctions, tarifs, « I Suoi dati, protetti ».
- Boutons, sans aucun tutoiement : « Crei il Suo account gratuito », « Provi Machete », « Provi 15 giorni », « Scopra i prezzi », « Veda tutto ciò che è incluso », « Accesso » (connexion), « Chiudere », « Passare al contenuto ». L'appli, elle, garde l'impératif familier sur ses boutons (« Accedi », « Vedi i piani », « Prova la demo ») : corrigé dans l'appli le 29/12 (lot c0a7f3c6).
- L'adresse /it/i-tuoi-dati/ devient /it/i-suoi-dati/ ; l'ancienne adresse redirige vers la nouvelle.
- L'appli écrit « Per scoprire i suoi numeri reali » (minuscule) ; la refonte écrit « Suoi ».
- « costi d'acquisto », « rotture di stock », « inserzioni », « commercialista ».
- « IVA incassata / detratta / da versare ».
- Incohérence : « Senza impegno » (appli) et « Senza vincoli » (site).
- « Buongiorno, sono Tmee! Le faccio fare un giro? », « Al calcolo penso io. ».

## Accueil, 3 sections du 30/12 (application téléphone, protection des données, Tmee dans l'assistant IA)
Tous les textes de ces sections sont nouveaux, dans les 4 langues ; ils sont à la fin de chaque `textes_<langue>.py`
(bloc `T["tmee"].update(...)` du 30/12). Points à regarder en priorité :

### Anglais
- « Machete in your pocket », « Your data stays yours », « Your AI, without handing over your data ».
- « Your figures are nobody’s business but yours » (bulle de Tmee) : ton à vérifier.
- « Read-only Amazon connection », « Two-factor authentication », « backup codes », « restock ».
- « Sign in by scanning a QR code on your computer: no password to type ».

### Espagnol (usted)
- « Machete en su bolsillo », « Sus datos siguen siendo suyos », « Su IA, sin confiarle sus datos ».
- « Sus cifras solo le conciernen a usted » (bulle), « reponer », « informes en bruto ».
- « Verificación en dos pasos », « códigos de respaldo », « Conexión con Amazon de solo lectura ».

### Allemand (Sie)
- « Machete in Ihrer Tasche », « Ihre Daten bleiben Ihre Daten », « Ihre KI, ohne ihr Ihre Daten anzuvertrauen ».
- « Ihre Zahlen gehen nur Sie etwas an » (bulle), « Rohberichte », « nachzufüllende Produkte ».
- « Jedes Konto ist getrennt » : « isoliert » serait-il plus juste ?
- « Amazon-Verbindung nur mit Lesezugriff », « Backup-Codes ».

### Italien (Lei)
- « Machete in tasca », « I Suoi dati restano Suoi », « La Sua IA, senza affidarle i Suoi dati ».
- « Le Sue cifre riguardano solo Lei » (bulle), « report grezzi », « riassortire ».
- « Accesso inquadrando un codice QR », « codici di riserva », « schermata Home ».
