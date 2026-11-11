---
name: cdc-machine-revue
description: Revue critique d'un cahier des charges machine ou d'un classeur de validation avant signature (/revue) - deux relecteurs isolés (couverture du brief, conformité au standard), constats BLOQUANT/MAJEUR/MINEUR et verdict. Revue de bloc, groupée ou globale ; invoqué explicitement ; adaptation de code-review de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Revue critique (code review)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/revue` ou « Applique le skill cdc-machine-revue »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Trouver les failles du CdC avant qu'un fournisseur ou un partenaire ne les exploite. Posture : le pire partenaire, celui qui respecte la lettre du document sans en respecter l'esprit.

Applique d'abord `cdc-machine-regles-communes`.

## Deux axes, deux contextes isolés

Un CdC peut couvrir tout le brief et rester inexploitable, ou être impeccable et avoir perdu la moitié du besoin. Les deux axes sont donc revus séparément, et **l'isolement est réel** : chaque relecteur démarre avec un contexte vierge qui ne contient que ses entrées.

| | Relecteur A : couverture | Relecteur B : standard |
| --- | --- | --- |
| Entrées | Brief (+ fichiers de réponses) et CdC | CdC et `checklist-revue.md` seulement, jamais le brief |
| Question | Qu'est-ce qui a été perdu ou dégradé entre brief et CdC ? | Comment un fournisseur lira-t-il ce document ? |
| Barre | Chaque fait et chaque exigence du brief comparé à sa reprise dans le CdC | Chaque ligne de la checklist appliquée au document entier |

**Mise en œuvre selon la plateforme** (cf. `ADAPTATION.md`) :

- **Avec sous-agents** : lancer A et B en parallèle, chacun avec un contexte vierge et le prompt ci-dessous.
- **Sans sous-agents** : écrire les deux prompts dans le stockage durable (`revue-prompt-A.md`, `revue-prompt-B.md`, chacun autonome, avec ses seules entrées), puis demander au demandeur, dans le premier message, de choisir : (1) ouvrir deux conversations neuves, une par prompt, et rapporter les deux rapports, que la session restitue et additionne ; (2) relecture dans cette seule conversation, B d'abord, puis A. Recommander (1). Tant que le demandeur n'a pas choisi, la revue est suspendue.
- Une revue faite dans une seule conversation (option 2) n'est pas une revue à deux axes : son rapport le dit en tête, et son verdict vaut minimum.

Prompt de chaque relecteur : son mandat (ligne « Question » ci-dessus), sa barre, ses entrées, et la consigne « Pour chaque constat : constat, localisation (section / ID EXI), sévérité BLOQUANT / MAJEUR / MINEUR, recommandation concrète ; pour chaque BLOQUANT, une reformulation prête à coller. Sévérités selon la grille de sévérité ; un point seulement flou, sans enjeu de litige, devient une question au demandeur. »

## Grille de sévérité

Chaque relecteur classe chaque constat avec cette grille, jointe à son prompt :

| Sévérité | Le constat est… | Exemples |
| --- | --- | --- |
| **BLOQUANT** | Une exigence sans valeur, ou dont la valeur est remplacée par un mot proscrit (« adapté », « rapide », « suffisant », « dans les règles de l'art »), ou une exigence provisoire « à confirmer » sur une valeur structurante (cf. `cdc-machine-regles-communes`) : le fournisseur peut livrer n'importe quoi | « cadence adaptée au besoin » ; « changement de référence rapide » ; valeur du brief disparue du CdC |
| **MAJEUR** | Une valeur présente mais dégradée : tolérance ou traçabilité perdue, mesure impossible au jalon qui la vérifie, valeur restée en description sans EXI | « 6 N·m » sans ± 10 % ; « TRS 85 % sur 1 000 000 de cycles » ; « < 5 min » en description seulement |
| **MINEUR** | Un défaut de forme sans effet sur ce que le fournisseur doit livrer | norme citée dans une exigence au lieu du chapitre références ; ID mal formé |

Un constat qui hésite entre deux niveaux prend le plus haut, avec la raison.

## Règles de sévérité fixes

- CdC sans IDs d'exigence ou sans critères d'acceptation chiffrés : NON APTE d'office.
- Exigence absente de tout document de validation, ou ligne de validation sans ID d'exigence : MAJEUR.
- Liste normative manquante : MAJEUR ; norme répétée hors chapitre références : MINEUR.
- Contradiction entre deux exigences, entre un bloc et B0, ou entre les deux côtés d'une interface : BLOQUANT. Règle B0 recopiée dans un bloc sans changement de valeur : MINEUR.

## Restitution

1. **Rapport A puis rapport B**, côte à côte, tels que rendus : ni dédoublonnage, ni reclassement croisé. Un constat d'un axe ne masque ni n'atténue un constat de l'autre.
2. **Verdict**, en section séparée, qui additionne les deux axes sans les réécrire :
   - **APTE** : aucun BLOQUANT ni MAJEUR sur aucun axe
   - **APTE AVEC RÉSERVES** : des MAJEURS traitables, avec plan d'action daté
   - **NON APTE** : au moins un BLOQUANT non levé, sur n'importe quel axe
3. Le document n'est modifié qu'après accord explicite du demandeur.

## Après le verdict

Déposer le rapport (A, B, verdict) dans le stockage durable : `revue-<bloc>-vN.md` au dossier du bloc, `revue-groupee-vN.md` ou `revue-globale-vN.md` au niveau machine, `revue-<machine>-vN.md` pour un projet en une session. Il nomme la version relue. Proposer ensuite la commande suivante en bloc copiable, sans la lancer :

| Revue | APTE, ou réserves acceptées par le demandeur | NON APTE, ou réserves refusées |
| --- | --- | --- |
| De bloc | `/passation` retour | La session du bloc corrige après accord (nouvelle version du CdC du bloc, avant le gel), puis `/passation` retour ; la revue groupée vérifie les corrections |
| Groupée | `/consolidation` | `/consolidation`, qui solde les constats en un round ; les blocs gelés ne sont pas réécrits |
| Globale | `/mise-en-page` | `/passation` vers la session maîtresse, avec le rapport : elle corrige le CdC consolidé après accord (nouvelle version), puis une nouvelle revue globale relit cette version en session neuve |
| Projet en une session | `/mise-en-page` | La session corrige après accord (nouvelle version), puis `/revue` relit cette version |

Fait quand le rapport est déposé et la commande proposée.

## Revue de bloc et revue globale

- **Revue de bloc** : une seule par bloc, entrées limitées au brief et aux chapitres du bloc. Les corrections qui suivent sont vérifiées par la revue groupée, pas par une nouvelle revue de bloc.
- **Revue groupée** : avant `/consolidation`, en session neuve, sur B0 et les blocs gelés ; A vérifie B0 contre ses sources et chaque bloc contre son brief ; B reçoit en plus B0, applique la checklist (lignes « revue groupée seulement » comprises) et la cohérence entre blocs et avec B0. Une contradiction bloc / B0 est un constat ; la question « revoir la règle ou corriger le bloc » est posée au demandeur, et la correction vit dans le CdC consolidé, sans nouvelle version du bloc. Les questions au demandeur arrivent en un seul tour.
- **Revue globale** : dans une session neuve, sur le CdC consolidé ; A vérifie en plus la carte (chaque interface déclarée reprise des deux côtés), B la cohérence entre blocs (cadence, TRS, jalons, transversaux).
