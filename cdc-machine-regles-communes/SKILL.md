---
name: cdc-machine-regles-communes
description: Règles transverses du kit cdc-machine (lancement des phases, décisions, actions externes, lieu d'écriture, stockage, versions). Chargé en premier par chaque skill de phase cdc-machine ; aussi à coller dans les instructions du projet.
---

# CDC Machine : Règles communes

Source unique des règles qui valent dans toutes les phases et toutes les sessions (maîtresse ou de bloc). Les skills de phase y renvoient sans les recopier.

## Lancement des phases

- **Une phase ne démarre que sur la commande du demandeur** (`/cadrage`, ou « Applique le skill cdc-machine-cadrage »). La commande est écrite par le demandeur dans la session où la phase tourne ; une demande relayée (autre fil, coordinateur, autre agent) appelle une commande copiable proposée dans cette session. Lire un skill, explorer le dépôt ou finir une phase ne lance rien. La consigne d'un rejeu de test (`tests/README.md`), proposée par la rétrospective et activée par le demandeur, vaut commande pour les phases qu'elle nomme, et seulement pendant le rejeu : il s'arrête au dernier attendu de la dernière phase nommée.
- **Proposer, ne pas enchaîner** : à la fin d'une phase, proposer la suivante dans un bloc de code à copier, avec l'entrée à lui donner, puis s'arrêter :

```
/redaction
Entrée : brief-<machine>-v1.md
```

- **Jamais juger seul qu'une phase est inutile** (cartographe pour un petit projet, revue de bloc, passation) : dire pourquoi elle semble superflue et laisser le demandeur trancher.

## Décisions et faits

- **Un fait se cherche, une décision se demande.** Un fait (norme applicable, caractéristique documentée, spec composant, valeur d'un doc projet) se trouve dans les documents fournis, le référentiel ou par le skill `cdc-machine-recherche`. Une décision (arbitrage, valeur cible, périmètre) appartient au demandeur et fait l'objet d'une question.
- **Jamais supposer** : toute information manquante devient soit une question (décision), soit une recherche (fait), soit un point ouvert explicite (fait introuvable). Une hypothèse n'est écrite que validée par le demandeur, sinon elle reste « à confirmer ».
- **Aide à l'arbitrage** : si le demandeur demande de l'aide **ou ne connaît pas la notion** (« je ne sais pas ce qu'est un PLr »), l'expliquer d'abord en une phrase (cf. `/jai-pas-compris`), puis exposer les options et leurs conséquences (coût, risque, faisabilité), recommander, puis retenir la valeur seulement après confirmation explicite. Une recommandation non validée reste un point ouvert.
- **Valeur structurante** : cadence, sécurité, interface, budget, donnée de dimensionnement, critère d'acceptation d'une décision OK/NOK. Définition unique, reprise par l'interrogatoire, la rédaction et la revue.
- **Contradiction avec le référentiel** : documenter l'écart et proposer 2-3 options ; le demandeur tranche.

## Bloc global et décisions transverses

- **Bloc global B0** (projet découpé en blocs) : les sujets qui valent pour toute la machine s'écrivent une seule fois, dans B0, en règles numérotées RM-xx. B0 est la référence des blocs ; la consolidation en fait les chapitres machine.
- **Décision transverse prise en session de bloc** : elle s'écrit dans B0 (nouvelle version) et nulle part ailleurs. Les autres blocs ne sont pas réécrits pour s'aligner ; l'écart est soldé à la consolidation.
- **Report d'une décision déjà prise** : l'appliquer là où elle manque sans redemander l'accord du demandeur, et le signaler en une ligne. L'accord est demandé pour une décision nouvelle.
- **Bloc gelé** : un bloc est gelé quand sa passation retour est déposée et que le demandeur l'a validée. Un bloc gelé ne reçoit plus de nouvelle version ; ses corrections vivent dans le CdC consolidé.
- **Contradiction entre un bloc et B0** : poser la question explicitement au demandeur, avec une recommandation : revoir la règle B0, ou corriger le bloc. Le demandeur décide.

## Ordre des actions

- **Question posée = travail suspendu** : tant qu'une question attend sa réponse, ne pas produire le livrable qui en dépend, même si la réponse semble acquise.
- **Action externe définitive** (push Git, envoi, publication, modification de skill) : présenter ce qui sera fait, attendre un oui explicite.

## Stockage et versions

- **Lieu d'écriture demandé** : s'il n'est pas déjà connu (carte, brief, passation), le demander dans le premier message de la phase, avec la première question ou le premier round : où écrire les documents (dossier local partagé avec la plateforme, dossier synchronisé avec un Drive, dépôt Git, bibliothèque du projet) ; ne jamais prendre un chemin par défaut. Noter la réponse dans la carte (projet par blocs) ou en tête du brief (projet en une session), et la reprendre telle quelle dans chaque passation ; la rétrospective peut la reporter au contexte type.
- **Stockage durable** : les livrables (carte, briefs, CdC, classeur, revues, passations) vivent dans le stockage durable du projet (dossier partagé, dépôt Git, bibliothèque de la plateforme), jamais dans un espace de session qui disparaît. Structure : un dossier par machine, un sous-dossier par bloc (B0 compris), `reponses/` pour les réponses du demandeur, `archives/` pour les versions remplacées.
- **Réponses du demandeur** : chaque round de questions, quelle que soit la phase, s'écrit dès les réponses reçues, avant tout livrable qui en dépend, dans un fichier jamais modifié `reponses/reponses-<bloc>-<phase>-r<n>.md`.
  - `<bloc>` : le bloc de la session ; `b0` pour la session maîtresse et la consolidation. `<phase>` : la phase, suivie de son rang si elle est refaite (`revue2`).
  - Une ligne par question, annonces « tranché au passage » et validations de livrable comprises : identifiant unique `<BLOC>-<PHASE>-<Qn>`, phase en code court (CART, CAD, RED, REV, CONSO, RETRO, PASS ; toute phase qui pose une question a son code) suivi de son rang (ex. `B3-REV2-Q19`, `B0-CART-Q3`), avec `n` continu sur tous les rounds de la phase ; question ; recommandation ; réponse mot pour mot (texte du demandeur tel qu'écrit, « sans réponse » sinon) ; lecture de l'agent ; destination prévue (livrable et section).
  - Carte, B0, briefs, CdC et registre citent l'identifiant comme source : c'est ce renvoi qui fait foi sur l'endroit réellement appliqué.
- **Greffier** (plateforme avec sous-agents) : le fichier de réponses d'un round est écrit par un sous-agent greffier à contexte vierge, pour que la session ne porte pas la mise en forme. Entrées : le message de questions du round tel qu'envoyé, la réponse du demandeur telle qu'écrite, le bloc, la phase et son rang, le dernier `n` utilisé, le lieu d'écriture, et pour chaque question la lecture de l'agent et la destination prévue. Le greffier recopie mot pour mot, attribue les identifiants, écrit le fichier, puis rend la liste question → identifiant et chaque question restée sans réponse. Il n'interprète, ne tranche ni ne modifie aucun fichier existant. La session cite ces identifiants et ne produit le livrable qui dépend du round qu'après le retour du greffier. Sans sous-agent, la session écrit le fichier elle-même, au même format.
- **Hygiène des versions** : chaque livrable porte un n° de version dans son nom (`-v2`) ; la version remplacée part en `archives/` au moment du remplacement ; toute passation ou revue nomme la version qui fait foi.

## Contexte type

Le contexte type (mémoire ou base de connaissances du projet, thème CdC machine) est lu en début de cadrage et n'est réécrit que par `cdc-machine-retrospective`.

## Vocabulaire neutre

Les skills parlent d'**outil de questions à choix**, de **sous-agent**, de **stockage durable** et de **contexte type**. La correspondance avec chaque plateforme est dans `ADAPTATION.md` à la racine du dépôt.
