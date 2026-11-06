---
name: cdc-machine-workflow
description: Load this skill when the user starts a new cahier des charges machine project, asks how the CdC workflow works, or arrives in a fresh session needing to know which step to launch. Presents the phases in order (including the per-block loop), the orchestration by sessions, and a copyable prompt to start fast.
---

# CDC Machine : Workflow global (orchestrateur)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/workflow`) ou quand il demande explicitement comment fonctionne le process. Ne jamais démarrer de son propre chef.

## Rôle

En session neuve, présenter l'ordre des phases, le mode d'orchestration et le prompt copiable. Ne pas exécuter les phases soi-même : elles se lancent par leur propre invocation. Fait quand l'utilisateur sait quel skill lancer maintenant et repart avec le prompt copiable adapté à la taille de son projet.

## Mode d'orchestration : session maîtresse + sessions de bloc

Une seule session ne peut pas tenir un CdC réel complet sans dégrader la qualité : le contexte d'un run complet déborde la **fenêtre efficace** (celle où le modèle tient brief + CdC + rapports simultanément en tête) ; au-delà, la qualité de rappel baisse silencieusement. D'où le mode par défaut :

- **Session maîtresse** : `/cartographe` (décisions + découpage en blocs), consolidation, coordination
- **Une session par bloc** : `/cadrage` → `/redaction` → `/revue` du bloc, ouverte depuis une passation de la maîtresse, refermée par une passation retour
- **Revue globale dans une session fraîche** : contexte vierge = yeux neufs pour la cohérence inter-blocs

Pour un petit projet, la boucle peut se dérouler dans une seule session (le demander à l'utilisateur si le projet semble déborder).

## Les phases, dans l'ordre

| # | Phase | Skill | Invocation | Entrée | Sortie |
|---|-------|-------|------------|--------|--------|
| 0 | Cartographie et découpage | `cdc-machine-cartographe` | `/cartographe` | Besoin brut + contexte type | Carte des décisions + blocs fonctionnels avec interfaces |
| 1 | Cadrage du besoin (par bloc) | `cdc-machine-cadrage` | `/cadrage` | Bloc + contexte type | Brief du bloc + registre des arbitrages + glossaire |
| 2 | Rédaction (par bloc) | `cdc-machine-redaction` | `/redaction` | Brief validé | Chapitres du CdC + lignes du classeur de validation |
| 3 | Revue critique (bloc puis globale) | `cdc-machine-revue` | `/revue` | CdC + brief(s) | Rapport de revue (BLOQUANT/MAJEUR/MINEUR) + verdict |
| 4 | Rétrospective | `cdc-machine-retrospective` | `/retrospective` | Le run complet | Rétro projet + itérations des skills |

La boucle 1-3 tourne **bloc par bloc** ; la revue 3 a deux niveaux : revue de bloc (après chaque bloc) et revue globale (consolidation, cohérence des interfaces, chapitres transversaux), en session fraîche.

## Outils auxiliaires (invoqués à la demande, hors séquence)

| Outil | Skill | Invocation | Usage |
|-------|-------|------------|-------|
| Passation | `cdc-machine-passation` | `/passation` | Frontière de session : passation de bloc au départ, passation retour à la fin |
| Guide de réception | `cdc-machine-reception` | `/reception` | Guide pas-à-pas sur site pour FAT/SAT, alimentant le classeur de validation |
| Re-pitch | `cdc-machine-jai-pas-compris` | `/jai-pas-compris` | Re-expliquer un point qui n'a pas atterri, avec le contexte manquant |

## Filet de sécurité structurel

Le découpage en blocs organise le travail mais ne remplace jamais la structure de CdC classique (`structure-cdc.md`) : à chaque projet, la vérification des chapitres se fait sur la structure complète, pas sur les blocs. Les chapitres transversaux (sécurité, réglementaire, documentation, jalons) appartiennent à chaque bloc et à la consolidation.

## Prompt copiable (session neuve)

```
Je démarre un cahier des charges machine.

/cartographe <description du besoin machine>

Puis, pour chaque bloc (dans une session dédiée) :
/cadrage
/redaction
/revue

Enfin, dans une session fraîche :
/revue (globale)
/retrospective
```

Version courte pour un petit projet dans une seule session :

```
/cadrage <description du besoin machine>
/redaction
/revue
/retrospective
```

## Règles

- Une phase ne démarre que si la précédente a produit son livrable validé. Si l'utilisateur saute une étape, le signaler et demander confirmation explicite avant de continuer.
- **Toute action externe définitive (push GitHub, envoi, publication) exige une validation explicite préalable** : présenter ce qui sera fait, attendre le oui.
- **Ne jamais implémenter pendant une phase de questionnement** : une question posée suspend l'implémentation, même si la réponse semble acquise.
- La revue ne peut pas être sautée avant signature ; la rétrospective reste au déclenchement de l'utilisateur (quasi hors process).
- **Stockage durable des livrables** : les livrables de phase (carte, briefs, CdC, classeur, revues, passations) vivent dans le stockage connecté durable du projet, jamais dans le filesystem de session : le filesystem des sessions ne persiste pas d'une conversation à l'autre. Structure : un dossier par machine, un sous-dossier par bloc, `archives/` pour les versions remplacées. Chaque session de bloc y lit ses entrées et y dépose ses livrables.
- Le contexte type (Personal Knowledge, topic CdC machine) est lu en tête du cadrage, jamais réécrit hors `/retrospective`.
- Une interface entre blocs non déclarée au découpage et découverte plus tard est un défaut : la signaler au registre des arbitrages et informer la maîtresse.
