---
name: cdc-machine-glossaire-arbitrages
description: Chargé seulement par une phase cdc-machine déjà lancée - tenue du glossaire projet et du registre des arbitrages (format ADR) pendant un interrogatoire CdC machine. Appelé par cdc-machine-cadrage, cdc-machine-cartographe et cdc-machine-redaction ; adaptation de domain-modeling de Matt Pocock.
---

# CDC Machine : Glossaire et registre des arbitrages

Construire le langage du projet pendant qu'on le discute, et noter les décisions au moment où elles se figent, pas en fin de session.

## Glossaire projet

- **Confronter** : quand le demandeur emploie un terme qui contredit le glossaire, le signaler tout de suite (« le glossaire définit "poste" comme X, vous semblez dire Y : lequel ? »).
- **Aiguiser** : un terme flou ou surchargé reçoit une proposition de terme canonique (« "cycle", c'est le temps de cycle machine ou le cycle produit complet ? »).
- **Scénarios** : éprouver les frontières entre notions par des cas concrets (changement de format, pièce hors tolérance, arrêt d'urgence en charge).
- **Inscrire en marchant** : chaque terme stabilisé entre au glossaire immédiatement. Format : terme, définition en une phrase, termes à éviter.
- Le glossaire ne contient que du vocabulaire : ni exigence, ni décision, ni solution technique.

## Registre des arbitrages (ADR)

Un arbitrage entre au registre seulement si les **3 conditions** sont réunies :

1. **Dur à inverser** : changer d'avis plus tard coûte (budget, délai, contrat)
2. **Surprenant sans contexte** : un lecteur futur se demandera « pourquoi ça ? »
3. **Vrai arbitrage** : il y avait des alternatives réelles

Sinon le choix reste dans le brief (ou la carte, ou B0) avec l'identifiant de sa réponse, sans entrée au registre (le registre se dilue vite).

Format d'une entrée : `ARB-xxx` | titre | contexte | options envisagées | décision | raison | date | décideur | source (identifiant de réponse).

## Où ils vivent

Glossaire et registre sont deux fichiers du dossier machine dans le stockage durable, embarqués dans le brief puis en annexes A5 / A6 du CdC. Créés au premier terme ou au premier arbitrage, pas avant.
