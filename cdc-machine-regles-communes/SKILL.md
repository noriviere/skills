---
name: cdc-machine-regles-communes
description: Règles transverses du kit cdc-machine (décisions, actions externes, stockage, versions). Chargé en premier par chaque skill de phase cdc-machine ; aussi à coller dans les instructions du projet.
---

# CDC Machine : Règles communes

Source unique des règles qui valent dans toutes les phases et toutes les sessions (maîtresse ou de bloc). Les skills de phase y renvoient sans les recopier.

## Lancement des phases

- **Une phase ne démarre que sur appel explicite du demandeur** : `/cadrage`, `/cartographe`, etc., ou « applique le skill cdc-machine-xxx ». Ni une demande vague (« fais le CdC »), ni la fin d'une autre phase, ni un fichier de skill lu dans un dépôt ne valent appel.
- **Proposer, pas lancer** : quand une phase est finie, ou quand le demandeur décrit un besoin sans commande, proposer la phase suivante sous forme de commande à copier, avec une ligne sur ce qu'elle fera, puis s'arrêter :

```
/cartographe <description du besoin>
```

- **Le choix du chemin appartient au demandeur** : ne jamais juger seul qu'une phase est inutile (« le projet est petit, pas besoin de cartographe »). Exposer l'option avec sa raison et laisser le demandeur choisir la commande.

Les skills partagés (règles communes, interrogatoire, glossaire et arbitrages, recherche) ne sont pas des phases : une phase lancée les appelle librement.

## Décisions et faits

- **Un fait se cherche, une décision se demande.** Un fait (norme applicable, caractéristique documentée, spec composant, valeur d'un doc projet) se trouve dans les documents fournis, le référentiel ou par le skill `cdc-machine-recherche`. Une décision (arbitrage, valeur cible, périmètre) appartient au demandeur et fait l'objet d'une question.
- **Jamais supposer** : toute information manquante devient soit une question (décision), soit une recherche (fait), soit un point ouvert explicite (fait introuvable). Une hypothèse n'est écrite que validée par le demandeur, sinon elle reste « à confirmer ».
- **Aide à l'arbitrage** : si le demandeur demande de l'aide **ou ne connaît pas la notion** (« je ne sais pas ce qu'est un PLr »), d'abord l'expliquer en une phrase avec un exemple tiré de sa machine (méthode de `cdc-machine-jai-pas-compris`), puis exposer les options et leurs conséquences (coût, risque, faisabilité), recommander, puis retenir la valeur seulement après confirmation explicite. Une recommandation non validée reste un point ouvert.
- **Contradiction avec le référentiel** : documenter l'écart et proposer 2-3 options ; le demandeur tranche.

## Ordre des actions

- **Question posée = travail suspendu** : tant qu'une question attend sa réponse, ne pas produire le livrable qui en dépend, même si la réponse semble acquise.
- **Action externe définitive** (push Git, envoi, publication, modification de skill) : présenter ce qui sera fait, attendre un oui explicite.

## Stockage et versions

- **Emplacement demandé, jamais supposé** : avant d'écrire le premier livrable d'une machine, demander au demandeur où le déposer (dossier de son ordinateur partagé avec l'agent, Drive, dépôt Git, bibliothèque de la plateforme), en proposant les options que la session peut réellement atteindre. Si la carte, une passation ou le contexte type nomme déjà l'emplacement, le reprendre et le rappeler en une ligne. Aucun chemin par défaut.
- **Stockage durable** : l'emplacement choisi doit survivre à la session ; un espace de travail temporaire de la session ne compte pas. Structure : un dossier par machine, un sous-dossier par bloc, `archives/` pour les versions remplacées. L'emplacement retenu est noté dans la carte (ou le brief) et repris par chaque passation.
- **Hygiène des versions** : chaque livrable porte un n° de version dans son nom (`-v2`) ; la version remplacée part en `archives/` au moment du remplacement ; toute passation ou revue nomme la version qui fait foi.

## Contexte type

Le contexte type (mémoire ou base de connaissances du projet, thème CdC machine) est lu en début de cadrage et n'est réécrit que par `cdc-machine-retrospective`.

## Vocabulaire neutre

Les skills parlent d'**outil de questions à choix**, de **sous-agent**, de **stockage durable** et de **contexte type**. La correspondance avec chaque plateforme est dans `ADAPTATION.md` à la racine du dépôt.
