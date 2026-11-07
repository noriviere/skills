---
name: cdc-machine-cartographe
description: Cartographie d'un projet machine trop gros ou trop indécis pour un cadrage direct (/cartographe) - carte des décisions (make or buy, technologie, implantation, budget) résolues une par une, puis découpage du CdC en blocs fonctionnels avec interfaces. Invoqué explicitement ; adaptation de wayfinder de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Cartographe (avant le cadrage)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/cartographe` ou « Applique le skill cdc-machine-cartographe »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Trouver le chemin jusqu'au CdC sans foncer dessus : cartographier les décisions, les trancher une à une, puis **découper le CdC en blocs fonctionnels** traités chacun dans sa session (`/workflow`).

Applique d'abord `cdc-machine-regles-communes`. Les décisions se tranchent avec `cdc-machine-interrogatoire` et s'inscrivent avec `cdc-machine-glossaire-arbitrages`.

## La carte

Un fichier `carte.md` dans le dossier machine du stockage durable. La carte est un **index, pas un stock** : chaque décision vit à un seul endroit (son entrée au registre des arbitrages ou sa note de recherche) ; la carte la résume en une ligne et pointe.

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

1. **Nommer la destination** avec le demandeur ; elle fixe le périmètre. Fait quand la section Destination est validée.
2. **Cartographier en largeur** : balayer tout le périmètre avant de creuser un fil, lister les décisions bloquantes (make or buy, procédé, niveau d'automatisation, implantation, budget enveloppe, phasage) avec type, dépendances et décideur. Le **brouillard** se liste sans être prédécoupé : une décision qu'on ne sait pas encore formuler nettement reste au brouillard. Le **hors périmètre** est dit au demandeur pour validation. Si rien n'est au brouillard et que tout tient en une session, la carte semble inutile : le dire et proposer `/cadrage` en commande copiable ; le demandeur décide.
3. **Ordonner** par impact : une décision qui en débloque plusieurs passe devant.
4. **Résoudre par rounds** : chaque round pose toute la frontière, c'est-à-dire toutes les décisions ouvertes non bloquées, selon leur type (`cdc-machine-interrogatoire`) ; les recherches tournent en parallèle. Fermer chaque décision en ajoutant la ligne à « Décisions prises » et l'entrée au registre si les 3 conditions sont réunies. Faire sortir du brouillard ce que la réponse rend formulable ; passer en hors périmètre ce qui dépasse la destination ; passer en « Renvoyé au cadrage », avec l'accord du demandeur, un fait qui attend les documents d'un bloc. Fait quand il ne reste ni décision ouverte ni brouillard.
5. **Découper en blocs fonctionnels** (les faits renvoyés au cadrage ne bloquent pas : chacun est rattaché à un bloc) :
   - Un bloc = un ensemble fonctionnel cohérent (alimentation, poste d'assemblage, contrôle, évacuation, supervision)
   - Chaque bloc déclare ses **interfaces** : ce qu'il reçoit et livre (flux produit, signaux, utilitaires, données)
   - Les chapitres transversaux (sécurité, réglementaire, documentation, jalons) appartiennent à chaque bloc et à la consolidation
   - Taille : un bloc tient en une session cadrage + rédaction ; plus petit, fusionner ; plus gros, scinder
   - Proposer les blocs et leur ordre dans la conversation. Fait quand le demandeur les a validés ; la carte n'inscrit la section Blocs qu'après cette validation
6. **Rappeler le filet de sécurité** : la structure complète `structure-cdc.md` reste vérifiée à chaque bloc ; le découpage ne fait perdre aucun chapitre.
7. **Clore** : la carte finale (décisions + blocs + interfaces) est l'entrée du `/cadrage` du premier bloc.

## Règles

- Le cartographe structure et recommande, le demandeur décide.
- Une décision prise ne se rouvre que sur information nouvelle qui la contredit, avec accord explicite.
- Une interface découverte après le découpage est un défaut de cartographie : la noter au registre et prévenir la session maîtresse.
