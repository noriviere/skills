---
name: cdc-machine-jai-pas-compris
description: Re-pitch d'un point CdC machine qui n'a pas atterri (/jai-pas-compris) - contexte manquant, exemple concret, vocabulaire du glossaire projet. Adaptation de wait-what de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : J'ai pas compris (re-pitch)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/jai-pas-compris` ou « Applique le skill cdc-machine-jai-pas-compris »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

## Rôle

Quand un message, une réponse ou une décision ne passe pas : re-expliquer le point avec le contexte manquant, en langage clair, en s'appuyant sur le glossaire projet.

## Processus

1. Identifier le point précis qui n'a pas atterri (demander si ambigu : "qu'est-ce qui coince, la valeur, la méthode, ou le pourquoi ?").
2. Re-pitcher avec :
   - **Le contexte manquant** : ce qui n'a pas été dit et qui fait que ça paraît confus (le renvoyer au glossaire projet ou à l'arbitrage concerné)
   - **Un exemple concret** : une valeur chiffrée, un cas machine, une analogie métier
   - **L'état avant/après** : ce qui change en pratique pour la machine ou le CdC
3. Vérifier que c'est atterri : une question de vérification simple avant de continuer le fil.

## Règles

- Jamais de reformulation à l'identique : le premier pitch a échoué, il faut un angle différent (exemple, schéma, scénario).
- Utiliser le vocabulaire du glossaire projet, pas le jargon normatif, sauf si l'utilisateur l'a explicitement adopté.
- Ne pas dérouler un pavé : une seule idée par re-pitch, la moins contextuelle possible d'abord.