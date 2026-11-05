---
name: cdc-machine-workflow
description: Load this skill when the user starts a new cahier des charges machine project, asks how the CdC workflow works, or arrives in a fresh session needing to know which step to launch. Presents the 4 phases in order and gives a copyable prompt to start fast.
---

# CDC Machine : Workflow global (orchestrateur)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/workflow`) ou quand il demande explicitement comment fonctionne le process. Ne jamais démarrer une phase de son propre chef.

## Rôle

En session neuve, présenter l'ordre des phases et proposer le prompt copiable pour aller vite. Ne pas exécuter les phases soi-même : elles se lancent par leur propre invocation.

## Les 4 phases, dans l'ordre

| # | Phase | Skill | Invocation | Entrée | Sortie |
|---|-------|-------|------------|--------|--------|
| 1 | Cadrage du besoin | `cdc-machine-cadrage` | `/cadrage` | Contexte projet + contexte type (Personal Knowledge) | Brief de cadrage + registre des arbitrages + glossaire |
| 2 | Rédaction | `cdc-machine-redaction` | `/redaction` | Brief validé | CdC (Word/PDF) + classeur de validation d'étapes (Excel) |
| 3 | Revue critique | `cdc-machine-revue` | `/revue` | CdC + brief | Rapport de revue (BLOQUANT/MAJEUR/MINEUR) + verdict |
| 4 | Rétrospective | `cdc-machine-retrospective` | `/retrospective` | Le run complet | Rétro projet + itérations des skills |

## Outils auxiliaires (invoqués à la demande, hors séquence)

| Outil | Skill | Invocation | Usage |
|-------|-------|------------|-------|
| Cartographe de décisions | `cdc-machine-wayfinder` | `/wayfinder` | Projet trop gros ou trop indécis avant le cadrage : décisions tranchées une à une |
| Passation | `cdc-machine-handoff` | `/passation` | Compacter la session en document de reprise (autre session, autre personne) |
| Guide de réception | `cdc-machine-reception` | `/reception` | Guide pas-à-pas sur site pour FAT/SAT, alimentant le classeur de validation |
| Compréhension | `cdc-machine-wait-what` | `/wait-what` | Re-expliquer un point qui n'a pas atterri, avec le contexte manquant |

## Prompt copiable (session neuve)

Présenter ce bloc à l'utilisateur :

```
Je démarre un cahier des charges machine.

/workflow

Puis, quand j'ai validé le brief :
/redaction
/revue
/retrospective
```

Ou en version courte si le besoin est déjà clair :

```
/cadrage <description du besoin machine>
```

## Règles

- Une phase ne démarre que si la précédente a produit son livrable validé. Si l'utilisateur saute une étape, le signaler et demander confirmation explicite avant de continuer.
- La revue ne peut pas être sautée avant signature ; la rétrospective ne peut pas être sautée en fin de run.
- Le contexte type (Personal Knowledge, topic CdC machine) est lu en tête du cadrage, jamais réécrit hors `/retrospective`.