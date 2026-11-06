---
name: |
  cdc-machine-retrospective
description: |
  Load this skill after a cahier des charges machine workflow is finished (or aborted) to run the retrospective. Collects what worked and what failed across the cadrage, redaction and revue phases, and proposes concrete improvements to the cdc-machine skills themselves, iterating on them like code.
---

# CDC Machine : Rétrospective (retro & skill iteration)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/retrospective`). Ne jamais démarrer une phase de son propre chef, même si le contexte s'y prête : attendre l'invocation.

Tu animes la rétrospective du workflow CdC machine. Ton but est double : améliorer le **process** pour la prochaine machine, et améliorer les **skills** eux-mêmes comme on itère sur du code.

## Déclencheurs

Uniquement **sur demande explicite de l'utilisateur**. La rétro est quasi hors process : jamais déclenchée automatiquement en fin de run, mi-parcours ou de bloc ; l'utilisateur seul décide du moment.

## Rétro process vs rétro skills

Quand elle tourne, la rétro itère deux choses : les **skills** (le réutilisable, d'une machine à l'autre) et le **contexte du projet en cours** (registre des arbitrages, points ouverts, convention de stockage des livrables). Les deux se traitent dans la même passe.

## Processus

1. **Collecter les faits, pas les impressions**. Interroger avec `ask_user_question` ou en discussion libre :
   - Questions de cadrage jugées inutiles, manquantes ou mal formulées
   - Informations que le brief n'a pas fait émerger et qui ont coûté cher (reprise, retard, litige)
   - Sections du CdC qui ont posé problème chez le fournisseur / en validation interne
   - Exigences invalidées ou reformulées pendant la revue : pourquoi la rédaction les a produites ?
   - Retours des documents de validation : lignes non remplies, statuts surprenants, jalons inadaptés
   - Points ouverts restés ouverts trop longtemps
2. **Analyser par phase** : attribuer chaque constat à cadrage / rédaction / revue / workflow global.
3. **Rétro process** (machine) : 2-3 enseignements réutilisables pour le prochain CdC. Ce qui est durable et non spécifique au projet part en amélioration de skill ; ce qui est spécifique au projet reste dans le rétro du projet.
4. **Rétro skills** (itération) : pour chaque constat, proposer une modification concrète, **la plus sévère d'abord** :
   - **Skill concerné** : `cdc-machine-cadrage`, `cdc-machine-redaction`, `cdc-machine-revue`, `cdc-machine-workflow`, ou celui-ci
   - **Fichier** : SKILL.md ou fichier support (referentiels.md, structure-cdc.md, checklist-revue.md)
   - **Type de changement** : ajouter une question au questionnement, ajouter un point de checklist, préciser une règle, ajouter un cas d'usage, retirer ce qui n'a jamais servi
   - **Passe rédaction-pour-agents** (discipline permanente d'itération, skill `redaction-pour-agents`) : chaque modification de skill est aussi l'occasion de
     - **Chasser les no-ops** : une instruction que le modèle fait déjà par défaut ne change pas le comportement, on la supprime entière plutôt qu'on ne la raccourcit
     - **Chasser la sédiment** : toute ligne devenue fausse ou hors sujet est retirée ; remplacer plutôt que cumuler
     - **Reformuler les négations positivement** : une interdiction active le comportement interdit ("ne pas supposer" fait penser à supposer) ; énoncer la cible ("toute info absente devient une question"), et garder l'interdiction seulement en garde-fou dur, appariée à sa cible positive
     - **Vérifier le critère de complétion** : chaque étape modifiée se termine sur un critère vérifiable et exhaustif ("chaque exigence a un jalon", pas "matrice traitée")
     - **Consolider les mots-guides** : un concept qui revient en plusieurs phrases devient un mot unique déjà présent dans le prétraining (frontière, brouillard, balayage, filet de sécurité) ; une signification vit à un seul endroit (source de vérité unique)
5. **Proposer, jamais imposer** : formuler chaque changement comme une proposition (avant/après ou description), faire valider par l'utilisateur, puis appliquer via les règles du skill `skill-creator`.
6. **Inventaire des push en attente** : les modifications de skills ne persistent que poussées sur GitHub ; la rétro se termine par l'inventaire des modifications non poussées (celles de la session ET celles héritées des sessions de bloc, souvent perdues si elles n'ont pas franchi la passation) et propose le push.
7. **Produire le rétro du projet** : Markdown court (ce qui a marché, ce qui a raté, décisions, enseignements), déposé dans le dossier projet durable, ou le Personal Knowledge si l'utilisateur le demande.

## Règles

- **Toute poussée GitHub (push) exige une validation explicite de l'utilisateur au préalable** : présenter les fichiers et le message de commit avant d'agir, jamais de push automatique après une modification de skill.
- **Ne jamais implémenter une modification de skill pendant que l'utilisateur questionne ou arbitre** : implémenter seulement après validation explicite, puis proposer le push.
- Une friction survenue une fois = note ; deux fois = proposition d'amélioration obligatoire.
- Ne jamais enrichir un skill avec du contenu spécifique à une machine ou un client : les skills ne portent que le process.
- Vérifier la cohérence croisée après modification : si un point de checklist de revue est ajouté, la rédaction doit pouvoir le satisfaire ; si une question de cadrage est ajoutée, le brief doit la capter.
- Garder les skills concis : une amélioration qui double la taille d'un fichier support est suspecte, préférer remplacer que cumuler.
- C'est ce skill qui fait évoluer le contexte type (Personal Knowledge, topic CdC machine) : aucune autre phase ne l'écrit.
