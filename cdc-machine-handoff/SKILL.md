---
name: cdc-machine-handoff
description: Load this skill when the user wants to compact the current CdC machine session into a handoff document so another session (or another person) can continue the work seamlessly. Covers state of phases, livrables, points ouverts and next steps.
---

# CDC Machine : Passation (handoff)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/passation`). Ne jamais démarrer de son propre chef.

## Rôle

Compacter l'état d'un projet CdC machine en un document de passation, pour reprendre dans une autre session, avec un autre agent, ou transmettre à un collègue.

## Contenu du document de passation

1. **Phase en cours** : cadrage / rédaction / revue / rétrospective, et où on en est dedans
2. **Décisions actées** : renvoyer au registre des arbitrages, ne pas les recopier
3. **Livrables existants** : brief, CdC, classeur de validation, avec leur statut (draft, relu, signé)
4. **Points ouverts** : liste avec responsable et impact, telle quelle depuis le brief ou la dernière revue
5. **Prochaines étapes** : la prochaine action concrète, puis les suivantes
6. **Contexte de reprise** : ce que le nouvel agent doit lire en premier (contexte type, brief, glossaire)

## Règles

- La passation cite et pointe, elle ne duplique pas : le document fait référence aux livrables, il ne les réécrit pas.
- Si un point ouvert a bougé depuis le brief, la passation prime.
- Format Markdown court, une page maximum ; archivable dans le dossier projet ou le Personal Knowledge.