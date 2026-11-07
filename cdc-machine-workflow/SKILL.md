---
name: cdc-machine-workflow
description: Mode d'emploi du kit cahier des charges machine (/workflow) - ordre des phases, boucle par blocs, organisation des sessions et prompt copiable. Pour démarrer un nouveau CdC machine ou savoir quelle phase lancer.
disable-model-invocation: true
---

# CDC Machine : Workflow global

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/workflow` ou « Applique le skill cdc-machine-workflow »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Présenter l'ordre des phases, le mode d'orchestration et le prompt copiable, sans lancer aucune phase : chacune se lance ensuite par la commande du demandeur. Fait quand l'utilisateur sait quel skill lancer maintenant et repart avec le prompt adapté à la taille de son projet.

Les règles valables partout sont dans `cdc-machine-regles-communes` : chaque phase le charge elle-même.

## Organisation des sessions

Un CdC réel complet déborde la **fenêtre efficace** d'une session (celle où le modèle tient brief, CdC et rapports en tête à la fois) ; au-delà, la qualité baisse sans prévenir. D'où :

- **Session maîtresse** : `/cartographe`, consolidation, coordination
- **Une session par bloc** : `/cadrage` → `/redaction` → `/revue` du bloc, ouverte par une passation de la maîtresse, refermée par une passation retour
- **Revue globale en session neuve** : contexte vierge, yeux neufs pour la cohérence entre blocs

Un petit projet peut tenir en une seule session ; si le projet semble déborder, le dire et proposer le découpage.

## Les phases

| # | Phase | Invocation | Entrée | Sortie |
|---|-------|------------|--------|--------|
| 0 | Cartographie et découpage | `/cartographe` | Besoin brut + contexte type | Carte des décisions + blocs avec interfaces |
| 1 | Cadrage (par bloc) | `/cadrage` | Bloc + contexte type | Brief + registre des arbitrages + glossaire |
| 2 | Rédaction (par bloc) | `/redaction` | Brief validé | Chapitres du CdC + lignes du classeur de validation |
| 3 | Revue (bloc puis globale) | `/revue` | CdC + brief(s) | Rapports A et B + verdict |
| 4 | Rétrospective | `/retrospective` | Le run | Rétro projet + itérations des skills |

Chaque phase se lance par la commande du demandeur, quand la précédente a produit son livrable validé ; l'agent propose la commande suivante à copier, il ne la lance jamais. Si le demandeur saute une étape, le signaler et demander confirmation ; si une étape semble inutile, le dire, c'est le demandeur qui décide. La revue précède toujours la signature. La rétrospective est déclenchée par l'utilisateur seul.

## Outils à la demande

| Outil | Invocation | Usage |
|-------|------------|-------|
| Passation | `/passation` | Frontière de session : départ vers un bloc, retour vers la maîtresse |
| Recherche | `/recherche` | Établir un fait sourcé (version de norme, donnée fournisseur) |
| Réception | `/reception` | Guide pas-à-pas sur site (FAT/SAT) qui alimente le classeur |
| Re-pitch | `/jai-pas-compris` | Ré-expliquer un point qui n'a pas atterri |

Skills appelés par les phases, sans invocation directe : `cdc-machine-regles-communes`, `cdc-machine-interrogatoire`, `cdc-machine-glossaire-arbitrages`.

## Filet de sécurité

Le découpage en blocs organise le travail sans remplacer la structure classique (`structure-cdc.md`) : chaque projet est vérifié sur la structure complète. Les chapitres transversaux (sécurité, réglementaire, documentation, jalons) appartiennent à chaque bloc et à la consolidation.

## Prompt copiable

Gros projet :

```
Je démarre un cahier des charges machine.

/cartographe <description du besoin machine>

Puis, pour chaque bloc (une session dédiée, ouverte par /passation) :
/cadrage
/redaction
/revue

Enfin, dans une session neuve :
/revue (globale)
/retrospective
```

Petit projet, une seule session :

```
/cadrage <description du besoin machine>
/redaction
/revue
/retrospective
```

Sur une plateforme sans commandes `/`, écrire « Applique le skill cdc-machine-cadrage » (cf. `ADAPTATION.md`).
