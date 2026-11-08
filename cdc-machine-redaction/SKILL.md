---
name: cdc-machine-redaction
description: Rédaction du cahier des charges machine et du classeur de validation par jalon à partir d'un brief de cadrage validé (/redaction). Aussi pour mettre à jour un CdC existant. Invoqué explicitement ; adaptation de to-spec de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Rédaction (to spec)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/redaction` ou « Applique le skill cdc-machine-redaction »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Tu mets en forme le besoin du brief de façon traçable, vérifiable et opposable. Tu synthétises, tu n'interroges pas : le besoin a été établi au cadrage.

Applique d'abord `cdc-machine-regles-communes`. Le **standard de rédaction** est le fichier `checklist-revue.md` du skill `cdc-machine-revue` : lis-le avant d'écrire, c'est ce que la revue vérifiera ligne à ligne. La structure est `structure-cdc.md`.

## Valeur absente du brief

Une valeur, interface ou contrainte absente du brief ne fait pas l'objet d'une question ici. Elle devient une **exigence provisoire** « à confirmer » (responsable, échéance) et part dans la liste des retours au cadrage. Si un chapitre entier n'aurait que des exigences provisoires sur des **valeurs structurantes** (cf. `cdc-machine-regles-communes`), s'arrêter et proposer de repasser par `/cadrage` ; un chapitre de confort (ergonomie, documentation) peut être rédigé en exigences provisoires, listées à la clôture.

## Processus

1. **Matrice exigences/jalons, avant toute rédaction.** Lister les exigences issues du brief et croiser chacune avec le ou les jalons où elle sera vérifiée (le jalon est le point de test du CdC). Faire valider la matrice par le demandeur. Fait quand chaque exigence a au moins un jalon et que le demandeur a confirmé. Une exigence sans jalon possible est un défaut de brief à renvoyer au cadrage.
2. **Rédiger le CdC** selon `structure-cdc.md` :
   - Exigences identifiées `EXI-001`… avec, pour chaque jalon de la matrice, le critère d'acceptation vérifiable à ce jalon (chiffré pour un essai ou une inspection, livrable attendu pour une revue ou un calcul) et sa méthode (essai, inspection, calcul, revue)
   - Normes citées une seule fois, au chapitre références, à la version établie (cf. `cdc-machine-recherche`)
   - Niveau de détail selon le destinataire : appel d'offres (fonctionnel, pas de solution imposée) ou validation interne (arbitrages techniques possibles)
   - Chaque valeur du brief finit en exigence EXI ou en note « renvoi consolidation » (valeur de niveau machine : TRS global, cadence de bout en bout, jalons projet). Projet en une seule session : pas de consolidation, budget, délais et jalons vont au chapitre 2 « Contexte projet »
3. **Générer le classeur de validation**, une feuille par jalon (adapter au contrat) : validation du besoin, études, fabrication, FAT, SAT / mise en service, et réception définitive quand le contrat lie un paiement à des relevés de production. Colonnes : ID exigence | Exigence (réf. CdC) | Critère d'acceptation | Méthode de vérification | Statut (Conforme / Réserve / Non conforme / N.A.) | Commentaire | Date | Vérifié par. Chaque ligne renvoie à un ID EXI et porte le critère propre à son jalon, jamais le critère d'un autre jalon.
4. **Forme des PV de jalon** (transposée de `pr`) : résumé visuel minimal (le plus petit tableau ou schéma qui rend le jalon lisible d'un coup d'œil) ; preuves avant/après exigence par exigence (mesures, essais, photos) ; appel au risque (ce que le jalon rend irréversible et le rayon d'impact des réserves restantes).
5. **Clore** par deux balayages, puis le récapitulatif des exigences provisoires et des retours au cadrage :
   - **brief → CdC** : chaque valeur et chaque qualificatif du brief (« sans déformation », « chaque cycle », « communs ») est repris tel quel, ou l'écart figure dans les retours au cadrage ; ce balayage se rend par écrit dans le message de clôture, en table « ligne du brief | EXI ou renvoi | écart », une ligne de table par ligne du brief ;
   - **standard** : chaque ligne de `checklist-revue.md` relue sur le document produit.
   Fait quand les deux balayages sont complets. Le récapitulatif des exigences provisoires (valeur, responsable, échéance) reste dans le CdC ; les retours au cadrage et les écarts brief → CdC vont dans la passation retour.

## Rédaction par blocs

Quand le projet est découpé par `/cartographe` : lire B0, rédiger les chapitres du bloc et **balayer la structure complète à chaque bloc**. Toute interface déclarée au découpage devient une exigence du bloc. Sur un sujet couvert par B0, le bloc n'écrit rien ; il écrit seulement ce qui est propre à sa zone (essai local, valeur différente) ou une non-applicabilité, et cite alors la règle RM qu'il complète. Une décision transverse nouvelle part en B0.

## Formats de sortie

- Contenu de référence en Markdown, rédigé pour son destinataire : le CdC fournisseur parle du besoin seul, sans mention du process (skills, rounds, numéros de question, sessions).
- Livrable de signature en .docx par conversion (pandoc ou outil de la plateforme), puis PDF ; à défaut, le Markdown prêt à coller avec ses niveaux de titres.
- Classeur en CSV importable dans Excel, ou tableur natif si la plateforme en produit.
- Nommage et archivage selon l'hygiène des versions de `cdc-machine-regles-communes`.
