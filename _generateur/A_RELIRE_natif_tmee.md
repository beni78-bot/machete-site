# Refonte Tmee : termes à faire relire par un natif (EN, ES, DE, IT)

Traduction du 27/12/2026, dans `_generateur/textes_<langue>.py`, bloc « refonte Tmee ».
Vouvoiement partout (Sie, usted, Lei). On écrit « voir / comprendre / savoir », jamais de promesse de gain.
Les cartes de tarifs (Gratuit, STARTER, ILLIMITÉ, 18 fonctions) reprennent mot pour mot la traduction de la page
Abonnement de l'appli (`frontend/src/i18n/<langue>.js`, production) : une correction là doit aussi être faite dans l'appli.

## Pour les 4 langues
- L'accroche traduit « gagner » (make, gana, verdienen, guadagna). Ici c'est une question, pas une promesse : à confirmer.
- « ILLIMITÉ » reste en français, suivi de sa traduction entre parenthèses, comme sur le site actuel. Dans l'appli, la ligne « + Smart Planning… » dit « Unlimited », « Ilimitado », « Unbegrenzt », « Illimitato ».
- La prononciation de Tmee (« Tee-mee » en anglais, « Ti-mi » ailleurs).
- La note « l'appli est disponible en français, les versions anglaise et espagnole arrivent bientôt » reste sur toutes les pages hors FR, car le vérificateur l'exige. Elle semble dépassée : l'appli existe en DE, EN, ES et IT. À confirmer avant publication.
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

## Italien (Lei, comme l'appli)
- Incohérence : le site actuel tutoie (« I tuoi dati, protetti »), alors que la refonte et l'appli vouvoient (Lei). À harmoniser.
- L'appli écrit « Per scoprire i suoi numeri reali » (minuscule) ; la refonte écrit « Suoi ».
- « costi d'acquisto », « rotture di stock », « inserzioni », « commercialista ».
- « IVA incassata / detratta / da versare ».
- Incohérence : « Senza impegno » (appli) et « Senza vincoli » (site).
- « Buongiorno, sono Tmee! Le faccio fare un giro? », « Al calcolo penso io. ».
