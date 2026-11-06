---
name: cdc-machine-revue
description: Revue critique d'un cahier des charges machine ou d'un classeur de validation avant signature (/revue) - deux relecteurs isolés (couverture du brief, conformité au standard), constats BLOQUANT/MAJEUR/MINEUR et verdict. Revue de bloc ou revue globale ; invoqué explicitement ; adaptation de code-review de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Revue critique (code review)

**Lancement** : uniquement sur `/revue` tapé par le demandeur, ou « applique le skill cdc-machine-revue ». Sinon, proposer la commande à copier et s'arrêter (cf. `cdc-machine-regles-communes`).

Trouver les failles du CdC avant qu'un fournisseur ou un partenaire ne les exploite. Posture : le pire partenaire, celui qui respecte la lettre du document sans en respecter l'esprit.

Applique d'abord `cdc-machine-regles-communes`.

## Deux axes, deux contextes isolés

Un CdC peut couvrir tout le brief et rester inexploitable, ou être impeccable et avoir perdu la moitié du besoin. Les deux axes sont donc revus séparément, et **l'isolement est réel** : chaque relecteur démarre avec un contexte vierge qui ne contient que ses entrées.

| | Relecteur A : couverture | Relecteur B : standard |
| --- | --- | --- |
| Entrées | Brief (+ réponses d'interrogatoire) et CdC | CdC et `checklist-revue.md` seulement, jamais le brief |
| Question | Qu'est-ce qui a été perdu ou dégradé entre brief et CdC ? | Comment un fournisseur lira-t-il ce document ? |
| Barre | Chaque fait et chaque exigence du brief comparé à sa reprise dans le CdC | Chaque ligne de la checklist appliquée au document entier |

**Mise en œuvre selon la plateforme** (cf. `ADAPTATION.md`) :

- **Avec sous-agents** : lancer A et B en parallèle, chacun avec un contexte vierge et le prompt ci-dessous.
- **Sans sous-agents** : deux sessions neuves, une par relecteur, chacune ne recevant que ses entrées ; la session courante fusionne les deux rapports ensuite.
- Une revue où A et B tournent dans la même conversation n'est pas une revue à deux axes : le signaler au demandeur au lieu de la présenter comme telle.

Prompt de chaque relecteur : son mandat (ligne « Question » ci-dessus), sa barre, ses entrées, et la consigne « Pour chaque constat : constat, localisation (section / ID EXI), sévérité BLOQUANT / MAJEUR / MINEUR, recommandation concrète ; pour chaque BLOQUANT, une reformulation prête à coller. Sévérité selon la grille ci-dessous ; un point seulement flou devient une question au demandeur. » Le prompt embarque la grille de sévérité.

## Grille de sévérité

Classer chaque constat par ce que le pire partenaire peut en faire, pas par l'importance du sujet.

| Sévérité | Le constat | Exemples |
| --- | --- | --- |
| **BLOQUANT** | Le besoin n'est plus opposable : valeur absente, ou remplacée par un mot non défini que le fournisseur remplit à sa guise | « cadence adaptée », « changement rapide », « qualité suffisante » ; exigence du brief disparue |
| **MAJEUR** | La valeur est là, mais dégradée ou impossible à démontrer | Tolérance ou condition perdue ; mesure impossible au jalon (TRS sur un million de cycles) ; valeur chiffrée restée en description sans EXI ; exigence sans méthode de vérification |
| **MINEUR** | La forme gêne sans ouvrir de litige | Norme répétée hors chapitre références ; « est » au lieu de « doit » ; numérotation |

Un constat qui relève de deux lignes prend la plus haute. Règles fixes, qui priment :

- CdC sans IDs d'exigence ou sans critères d'acceptation chiffrés : NON APTE d'office.
- Exigence absente de tout document de validation, ou ligne de validation sans ID d'exigence : MAJEUR.
- Liste normative manquante : MAJEUR ; norme répétée hors chapitre références : MINEUR.

## Restitution

1. **Rapport A puis rapport B**, côte à côte, tels que rendus : ni dédoublonnage, ni reclassement croisé. Un constat d'un axe ne masque ni n'atténue un constat de l'autre.
2. **Verdict**, en section séparée, qui additionne les deux axes sans les réécrire :
   - **APTE** : aucun BLOQUANT ni MAJEUR sur aucun axe
   - **APTE AVEC RÉSERVES** : des MAJEURS traitables, avec plan d'action daté
   - **NON APTE** : au moins un BLOQUANT non levé, sur n'importe quel axe
3. Le document n'est modifié qu'après accord explicite du demandeur.

## Revue de bloc et revue globale

- **Revue de bloc** : après chaque bloc, entrées limitées au brief et aux chapitres du bloc.
- **Revue globale** : dans une session neuve, sur le CdC consolidé ; A vérifie en plus la carte (chaque interface déclarée reprise des deux côtés), B la cohérence entre blocs (cadence, TRS, jalons, transversaux).
