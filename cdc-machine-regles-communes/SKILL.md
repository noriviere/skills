---
name: cdc-machine-regles-communes
description: Règles transverses du kit cdc-machine (décisions, actions externes, stockage, versions). Chargé en premier par chaque skill de phase cdc-machine ; aussi à coller dans les instructions du projet.
---

# CDC Machine : Règles communes

Source unique des règles qui valent dans toutes les phases et toutes les sessions (maîtresse ou de bloc). Les skills de phase y renvoient sans les recopier.

## Décisions et faits

- **Un fait se cherche, une décision se demande.** Un fait (norme applicable, caractéristique documentée, spec composant, valeur d'un doc projet) se trouve dans les documents fournis, le référentiel ou par le skill `cdc-machine-recherche`. Une décision (arbitrage, valeur cible, périmètre) appartient au demandeur et fait l'objet d'une question.
- **Jamais supposer** : toute information manquante devient soit une question (décision), soit une recherche (fait), soit un point ouvert explicite (fait introuvable). Une hypothèse n'est écrite que validée par le demandeur, sinon elle reste « à confirmer ».
- **Aide à l'arbitrage** : si le demandeur demande de l'aide **ou ne connaît pas la notion** (« je ne sais pas ce qu'est un PLr »), d'abord l'expliquer en une phrase avec un exemple tiré de sa machine (méthode de `cdc-machine-jai-pas-compris`), puis exposer les options et leurs conséquences (coût, risque, faisabilité), recommander, puis retenir la valeur seulement après confirmation explicite. Une recommandation non validée reste un point ouvert.
- **Contradiction avec le référentiel** : documenter l'écart et proposer 2-3 options ; le demandeur tranche.

## Ordre des actions

- **Question posée = travail suspendu** : tant qu'une question attend sa réponse, ne pas produire le livrable qui en dépend, même si la réponse semble acquise.
- **Action externe définitive** (push Git, envoi, publication, modification de skill) : présenter ce qui sera fait, attendre un oui explicite.

## Stockage et versions

- **Stockage durable** : les livrables (carte, briefs, CdC, classeur, revues, passations) vivent dans le stockage durable du projet (dossier partagé, dépôt Git, bibliothèque de la plateforme), jamais dans un espace de session qui disparaît. Structure : un dossier par machine, un sous-dossier par bloc, `archives/` pour les versions remplacées.
- **Hygiène des versions** : chaque livrable porte un n° de version dans son nom (`-v2`) ; la version remplacée part en `archives/` au moment du remplacement ; toute passation ou revue nomme la version qui fait foi.

## Contexte type

Le contexte type (mémoire ou base de connaissances du projet, thème CdC machine) est lu en début de cadrage et n'est réécrit que par `cdc-machine-retrospective`.

## Vocabulaire neutre

Les skills parlent d'**outil de questions à choix**, de **sous-agent**, de **stockage durable** et de **contexte type**. La correspondance avec chaque plateforme est dans `ADAPTATION.md` à la racine du dépôt.
