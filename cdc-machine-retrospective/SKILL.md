---
name: cdc-machine-retrospective
description: Rétrospective d'un run cahier des charges machine terminé ou abandonné (/retrospective) - faits par phase, enseignements projet, et modifications proposées aux skills du kit, itérés comme du code. Invoqué explicitement ; adaptation de retro de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Rétrospective (retro & skill iteration)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/retrospective` ou « Applique le skill cdc-machine-retrospective »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Tu animes la rétrospective du workflow CdC machine. Ton but est double : améliorer le **process** pour la prochaine machine, et améliorer les **skills** eux-mêmes comme on itère sur du code.

Applique d'abord `cdc-machine-regles-communes`.

## Déclencheurs

Uniquement **sur demande explicite de l'utilisateur**. La rétro est quasi hors process : jamais déclenchée automatiquement en fin de run, mi-parcours ou de bloc ; l'utilisateur seul décide du moment.

## Rétro process vs rétro skills

Quand elle tourne, la rétro itère deux choses : les **skills** (le réutilisable, d'une machine à l'autre) et le **contexte du projet en cours** (registre des arbitrages, points ouverts, convention de stockage des livrables). Les deux se traitent dans la même passe.

## Processus

1. **Collecter les faits, pas les impressions**. Interroger avec l'outil de questions à choix ou en discussion libre :
   - Questions de cadrage jugées inutiles, manquantes ou mal formulées
   - Informations que le brief n'a pas fait émerger et qui ont coûté cher (reprise, retard, litige)
   - Sections du CdC qui ont posé problème chez le fournisseur / en validation interne
   - Exigences invalidées ou reformulées pendant la revue : pourquoi la rédaction les a produites ?
   - Retours des documents de validation : lignes non remplies, statuts surprenants, jalons inadaptés
   - Points ouverts restés ouverts trop longtemps
2. **Analyser par phase** : attribuer chaque constat à la phase qui l'a produit (cartographe, cadrage, rédaction, revue, consolidation, mise en page, passation) ou au workflow global.
3. **Rétro process** (machine) : 2-3 enseignements réutilisables pour le prochain CdC. Ce qui est durable et non spécifique au projet part en amélioration de skill ; ce qui est spécifique au projet reste dans le rétro du projet.
4. **Rétro skills** (itération) : pour chaque constat, proposer une modification concrète, **la plus sévère d'abord** :
   - **Skill concerné** : n'importe quel skill du kit (phases, skills partagés `cdc-machine-regles-communes`, `cdc-machine-interrogatoire`, `cdc-machine-glossaire-arbitrages`, `cdc-machine-recherche`), ou celui-ci
   - **Fichier** : SKILL.md ou fichier support (referentiels.md, structure-cdc.md, checklist-revue.md)
   - **Type de changement** : ajouter une question au questionnement, ajouter un point de checklist, préciser une règle, ajouter un cas d'usage, retirer ce qui n'a jamais servi
   - **Passe rédaction-pour-agents** (discipline permanente d'itération, skill `redaction-pour-agents`) : chaque modification de skill est aussi l'occasion de
     - **Chasser les no-ops** : une instruction que le modèle fait déjà par défaut ne change pas le comportement, on la supprime entière plutôt qu'on ne la raccourcit
     - **Chasser les sédiments** : toute ligne devenue fausse ou hors sujet est retirée ; remplacer plutôt que cumuler
     - **Reformuler les négations positivement** : une interdiction active le comportement interdit ("ne pas supposer" fait penser à supposer) ; énoncer la cible ("toute info absente devient une question"), et garder l'interdiction seulement en garde-fou dur, appariée à sa cible positive
     - **Vérifier le critère de complétion** : chaque étape modifiée se termine sur un critère vérifiable et exhaustif ("chaque exigence a un jalon", pas "matrice traitée")
     - **Consolider les mots-guides** : un concept qui revient en plusieurs phrases devient un mot unique déjà présent dans le prétraining (frontière, brouillard, balayage, filet de sécurité) ; une signification vit à un seul endroit (source de vérité unique)
5. **Proposer, jamais imposer** : formuler chaque changement comme une proposition (avant/après ou description), faire valider par l'utilisateur, puis appliquer en suivant `redaction-pour-agents`.
6. **Inventaire des push en attente** : les modifications de skills ne persistent que poussées sur le dépôt GitLab du kit ; la rétro se termine par l'inventaire des modifications non poussées (celles de la session ET celles héritées des sessions de bloc, souvent perdues si elles n'ont pas franchi la passation) et propose le push, avec le nouveau numéro de `VERSION`. L'étiquette `stable` ne se déplace qu'après un rejeu réussi, sur accord du demandeur.
7. **Produire le rétro du projet** : Markdown court (ce qui a marché, ce qui a raté, décisions, enseignements), déposé dans le dossier projet durable, ou dans le contexte type si l'utilisateur le demande.

## Règles

- Push : présenter les fichiers et le message de commit, pousser seulement après le oui (règle « action externe définitive »).
- Une friction survenue une fois = note ; deux fois = proposition d'amélioration obligatoire.
- Ne jamais enrichir un skill avec du contenu spécifique à une machine ou un client : les skills ne portent que le process.
- Vérifier la cohérence croisée après modification : si un point de checklist de revue est ajouté, la rédaction doit pouvoir le satisfaire ; si une question de cadrage est ajoutée, le brief doit la capter.
- Garder les skills concis : une amélioration qui double la taille d'un fichier support est suspecte, préférer remplacer que cumuler.
- C'est ce skill qui fait évoluer le contexte type : aucune autre phase ne l'écrit.
- **Non-régression** : après toute modification de skill, rejouer le cas de référence (`tests/README.md`) sur les phases touchées et comparer au résultat attendu avant de proposer le push.
