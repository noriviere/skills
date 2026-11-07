---
name: cdc-machine-regles-communes
description: Règles transverses du kit cdc-machine (lancement des phases, décisions, actions externes, lieu d'écriture, stockage, versions). Chargé en premier par chaque skill de phase cdc-machine ; aussi à coller dans les instructions du projet.
---

# CDC Machine : Règles communes

Source unique des règles qui valent dans toutes les phases et toutes les sessions (maîtresse ou de bloc). Les skills de phase y renvoient sans les recopier.

## Lancement des phases

- **Une phase ne démarre que sur la commande du demandeur** (`/cadrage`, ou « Applique le skill cdc-machine-cadrage »). La commande est écrite par le demandeur dans la session où la phase tourne ; une demande relayée (autre fil, coordinateur, autre agent) appelle une commande copiable proposée dans cette session. Lire un skill, explorer le dépôt ou finir une phase ne lance rien.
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

## Ordre des actions

- **Question posée = travail suspendu** : tant qu'une question attend sa réponse, ne pas produire le livrable qui en dépend, même si la réponse semble acquise.
- **Action externe définitive** (push Git, envoi, publication, modification de skill) : présenter ce qui sera fait, attendre un oui explicite.

## Stockage et versions

- **Lieu d'écriture demandé** : avant le premier livrable du projet, demander au demandeur où écrire les documents (dossier local partagé avec la plateforme, dossier synchronisé avec un Drive, dépôt Git, bibliothèque du projet) ; ne jamais prendre un chemin par défaut. Noter la réponse dans le contexte type du projet (ou la carte, ou la passation) pour ne plus la redemander, et la reprendre telle quelle dans chaque session de bloc.
- **Stockage durable** : les livrables (carte, briefs, CdC, classeur, revues, passations) vivent dans le stockage durable du projet (dossier partagé, dépôt Git, bibliothèque de la plateforme), jamais dans un espace de session qui disparaît. Structure : un dossier par machine, un sous-dossier par bloc, `archives/` pour les versions remplacées.
- **Hygiène des versions** : chaque livrable porte un n° de version dans son nom (`-v2`) ; la version remplacée part en `archives/` au moment du remplacement ; toute passation ou revue nomme la version qui fait foi.

## Contexte type

Le contexte type (mémoire ou base de connaissances du projet, thème CdC machine) est lu en début de cadrage et n'est réécrit que par `cdc-machine-retrospective`.

## Vocabulaire neutre

Les skills parlent d'**outil de questions à choix**, de **sous-agent**, de **stockage durable** et de **contexte type**. La correspondance avec chaque plateforme est dans `ADAPTATION.md` à la racine du dépôt.
