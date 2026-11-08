---
name: cdc-machine-cartographe
description: Cartographie d'un projet machine trop gros ou trop indécis pour un cadrage direct (/cartographe) - carte des décisions (make or buy, technologie, implantation, budget) résolues une par une, puis découpage du CdC en blocs fonctionnels avec interfaces. Invoqué explicitement ; adaptation de wayfinder de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Cartographe (avant le cadrage)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/cartographe` ou « Applique le skill cdc-machine-cartographe »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Trouver le chemin jusqu'au CdC sans foncer dessus : cartographier les décisions, les trancher une à une, puis **découper le CdC en blocs fonctionnels** traités chacun dans sa session (organisation : `cdc-machine-workflow`).

Applique d'abord `cdc-machine-regles-communes`. Les décisions se tranchent avec `cdc-machine-interrogatoire` et s'inscrivent avec `cdc-machine-glossaire-arbitrages`.

## La carte

Un fichier `carte-vN.md` dans le dossier machine du stockage durable (versions selon `cdc-machine-regles-communes`). La carte est un document de travail : elle s'écrit au fil des rounds sans validation préalable, sauf les sections Destination, Hors périmètre et Blocs, validées avant d'être écrites, comme la B0 ; chaque section validée inscrite donne une nouvelle version. Elle est un **index, pas un stock** : chaque décision vit à un seul endroit (son entrée au registre des arbitrages, sa réponse dans `reponses/` ou sa note de recherche) ; la carte la résume en une ligne et pointe.

```markdown
## Destination
<ce que vaut la fin de la carte : CdC d'appel d'offres, CdC interne, décision make or buy... une ou deux lignes>

## Notes
<type de machine, skills à charger à chaque session, préférences du demandeur>

## Décisions prises
- <titre> : <réponse en une ligne> → <ARB-xxx ou note>

## Décisions ouvertes
- [ ] <titre> | type | bloquée par | qui tranche

## Brouillard
<décisions pressenties pas encore formulables>

## Hors périmètre
<ce que le projet ne couvrira pas, validé par le demandeur>

## Points ouverts
- <point> | impact | responsable | échéance

## Renvoyé au cadrage
- <fait qui attend les documents d'un bloc> | bloc | source attendue

## Blocs
<rempli après validation du découpage par le demandeur>
```

## Types de décisions

Chaque décision ouverte porte un type, qui dit comment la résoudre :

- **Interrogatoire** (avec le demandeur) : le cas par défaut, via `cdc-machine-interrogatoire`.
- **Recherche** (sans le demandeur) : un fait manque (norme, offre fournisseur, donnée bâtiment), via `cdc-machine-recherche`.
- **Maquette** (avec le demandeur) : un objet grossier pour réagir dessus (esquisse d'implantation, chronogramme de cycle pour vérifier une cadence, bilan de puissance approché).
- **Tâche terrain** (humain) : un relevé ou une démarche qui débloque une décision (mesurer la pression d'air réelle, obtenir un plan de dalle). Résolue quand c'est fait ; la réponse note les valeurs obtenues.

## Processus

1. **Nommer la destination** avec le demandeur ; elle fixe le périmètre. Une décision que la destination tranche (appel d'offres intégrateurs → achat, donc make or buy réglé) s'annonce « tranchée au passage » en tête du premier round qui suit la destination. Fait quand la section Destination est validée.
2. **Cartographier en largeur** : balayer tout le périmètre avant de creuser un fil, lister les décisions bloquantes (make or buy, procédé, niveau d'automatisation, implantation, budget enveloppe, phasage) avec type, dépendances et décideur. Le **brouillard** se liste sans être prédécoupé : une décision qu'on ne sait pas encore formuler nettement reste au brouillard. Les **domaines à couvrir** (pour `cdc-machine-interrogatoire`) sont ceux que le type de machine rend logiques, en partant de `structure-cdc.md` et des exemples de projets passés ; la liste évolue en rétrospective. Le **hors périmètre** est dit au demandeur pour validation. Si rien n'est au brouillard et que tout tient en une session, la carte semble inutile : le dire et proposer `/cadrage` en commande copiable ; le demandeur décide.
3. **Ordonner** par impact : une décision qui en débloque plusieurs passe devant.
4. **Résoudre par rounds** : chaque round pose toute la frontière, c'est-à-dire toutes les décisions ouvertes non bloquées, selon leur type (`cdc-machine-interrogatoire`) ; les recherches tournent en parallèle. Fermer chaque décision en ajoutant la ligne à « Décisions prises » et l'entrée au registre si les 3 conditions sont réunies. Faire sortir du brouillard ce que la réponse rend formulable ; passer en hors périmètre ce qui dépasse la destination ; passer en « Renvoyé au cadrage », avec l'accord du demandeur, un fait qui attend les documents d'un bloc. Une décision restée sans réponse passe en « Points ouverts » avec son impact, son responsable (le demandeur par défaut) et son échéance (par défaut : avant le cadrage du bloc concerné). Fait quand le brouillard est vide et que chaque décision est prise, en point ouvert, renvoyée au cadrage ou hors périmètre.
5. **Découper en blocs fonctionnels** (les faits renvoyés au cadrage ne bloquent pas : chacun est rattaché à un bloc) :
   - Un bloc = un ensemble fonctionnel cohérent (alimentation, poste d'assemblage, contrôle, évacuation, supervision)
   - Chaque bloc déclare ses **interfaces** : ce qu'il reçoit et livre (flux produit, signaux, utilitaires, données)
   - Les sujets transverses (sécurité, réglementaire, hygiène, moyens d'essai, exploitation, ambiance, règles contractuelles, jalons) vont dans le bloc global B0, pas dans les blocs
   - Taille : un bloc tient en une session cadrage + rédaction ; plus petit, fusionner ; plus gros, scinder. Redécouper un bloc en cours de cadrage coûte un retour à la session maîtresse et une nouvelle passation : la taille se règle donc ici.
   - **Estimer chaque bloc** avant de proposer le découpage : domaines à couvrir, décisions et faits renvoyés au cadrage qu'il porte, interfaces, rounds de cadrage attendus. Repère : au-delà d'environ 4 rounds ou 30 questions de cadrage, ou de 3 interfaces, le bloc risque de déborder une session. Présenter l'estimation en table (bloc | domaines | questions attendues | interfaces | risque de débordement) avec, pour chaque bloc à risque, une recommandation (scinder et comment, ou garder) ; le demandeur tranche.
   - Proposer les blocs, leur estimation et leur ordre dans la conversation. Fait quand le demandeur les a validés ; la carte n'inscrit la section Blocs qu'après cette validation
6. **Rappeler le filet de sécurité** : la structure complète `structure-cdc.md` reste vérifiée à chaque bloc ; le découpage ne fait perdre aucun chapitre.
7. **Bloc global B0 v1** : chaque décision prise ou fait établi qui vaut pour toute la machine devient une règle RM-xx avec sa source (ARB, identifiant de réponse, note de recherche) ; puis balayer `structure-cdc.md` : les chapitres 2, 3 et 8 à 11, et la part de niveau machine des chapitres 5 à 7 (cadence et TRS de bout en bout, maintenance, ergonomie), ont chacun une règle ou un point ouvert avec responsable. Proposer B0 dans la conversation, puis l'écrire seulement après validation. Fait quand le demandeur l'a validée et qu'aucun de ces chapitres n'est muet.
8. **Clore** : proposer en commande copiable `/passation` de départ vers le premier bloc, avec pour entrée la carte finale (décisions + blocs + interfaces) et la B0 v1 ; le `/cadrage` du bloc se lance ensuite dans sa propre session.

## Règles

- Le cartographe structure et recommande, le demandeur décide.
- Une décision prise ne se rouvre que sur information nouvelle qui la contredit, avec accord explicite.
- Une interface découverte après le découpage est un défaut de cartographie : la noter au registre et prévenir la session maîtresse.
