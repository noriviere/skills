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

Une valeur, interface ou contrainte absente du brief ne fait pas l'objet d'une question ici. Elle devient une **exigence provisoire** « à confirmer » (responsable, échéance) et part dans la liste des retours au cadrage. Si un chapitre entier n'aurait que des exigences provisoires sur des **valeurs structurantes** (cadence, sécurité, interfaces, budget), s'arrêter et proposer de repasser par `/cadrage` ; un chapitre de confort (ergonomie, documentation) peut être rédigé en exigences provisoires, listées à la clôture.

## Processus

1. **Matrice exigences/jalons, avant toute rédaction.** Lister les exigences issues du brief et croiser chacune avec le ou les jalons où elle sera vérifiée (le jalon est le point de test du CdC). Faire valider la matrice par le demandeur. Fait quand chaque exigence a au moins un jalon et que le demandeur a confirmé. Une exigence sans jalon possible est un défaut de brief à renvoyer au cadrage.
2. **Rédiger le CdC** selon `structure-cdc.md` :
   - Exigences identifiées `EXI-001`… avec critère d'acceptation chiffré et méthode de vérification (essai, inspection, calcul, revue)
   - Normes citées une seule fois, au chapitre références, à la version établie (cf. `cdc-machine-recherche`)
   - Niveau de détail selon le destinataire : appel d'offres (fonctionnel, pas de solution imposée) ou validation interne (arbitrages techniques possibles)
   - Chaque valeur du brief finit en exigence EXI ou en note « renvoi consolidation » (valeur de niveau machine : TRS global, cadence de bout en bout, jalons projet). Projet en une seule session : pas de consolidation, budget, délais et jalons vont au chapitre 2 « Contexte projet »
3. **Générer le classeur de validation**, une feuille par jalon (adapter au contrat) : validation du besoin, études, fabrication, FAT, SAT / mise en service, réception définitive. Colonnes : ID exigence | Exigence (réf. CdC) | Critère d'acceptation | Méthode de vérification | Statut (Conforme / Réserve / Non conforme / N.A.) | Commentaire | Date | Vérifié par. Chaque ligne renvoie à un ID EXI.
4. **Forme des PV de jalon** (transposée de `pr`) : résumé visuel minimal (le plus petit tableau ou schéma qui rend le jalon lisible d'un coup d'œil) ; preuves avant/après exigence par exigence (mesures, essais, photos) ; appel au risque (ce que le jalon rend irréversible et le rayon d'impact des réserves restantes).
5. **Clore** avec le récapitulatif des exigences provisoires et des retours au cadrage. Fait quand chaque ligne de `checklist-revue.md` a été relue sur le document produit.

## Rédaction par blocs

Quand le projet est découpé par `/cartographe` : rédiger les chapitres du bloc et **balayer la structure complète à chaque bloc**. Toute interface déclarée au découpage devient une exigence du bloc. Pour chaque thème transversal déjà traité dans un bloc précédent (bruit, sécurité, documentation, ergonomie, nettoyage), le bloc porte soit une exigence adaptée à sa zone, soit une mention explicite de non-applicabilité.

## Formats de sortie

- Contenu de référence en Markdown.
- Livrable de signature en .docx par conversion (pandoc ou outil de la plateforme), puis PDF ; à défaut, le Markdown prêt à coller avec ses niveaux de titres.
- Classeur en CSV importable dans Excel, ou tableur natif si la plateforme en produit.
- Nommage et archivage selon l'hygiène des versions de `cdc-machine-regles-communes`.
