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

- **Session maîtresse** : `/cartographe`, bloc global B0, `/consolidation`, coordination
- **Une session par bloc** : `/cadrage` → `/redaction` → `/revue` du bloc (une seule revue par bloc), ouverte par une passation de la maîtresse, refermée par une passation retour
- **Revues groupée et globale en session neuve** : la revue groupée relit B0 et les blocs gelés avant la consolidation, la revue globale relit le CdC consolidé ; contexte vierge, yeux neufs pour la cohérence entre blocs

Un petit projet peut tenir en une seule session ; si le projet semble déborder, le dire et proposer le découpage.

## Les phases

| # | Phase | Invocation | Entrée | Sortie |
|---|-------|------------|--------|--------|
| 0 | Cartographie et découpage | `/cartographe` | Besoin brut + contexte type | Carte des décisions + blocs avec interfaces |
| 1 | Cadrage (par bloc) | `/cadrage` | Passation de départ + carte + B0 + contexte type | Brief + registre des arbitrages + glossaire |
| 2 | Rédaction (par bloc) | `/redaction` | Brief validé | Chapitres du CdC + lignes du classeur de validation |
| 3 | Revue (bloc, groupée, globale) | `/revue` | CdC + brief(s), ou B0 + blocs gelés | Rapports A et B + verdict |
| 4 | Consolidation | `/consolidation` | Carte + B0 + blocs gelés (CdC, classeurs, passations retour) + revue groupée | CdC consolidé + classeur unique |
| 5 | Mise en page | `/mise-en-page` | CdC consolidé (ou CdC d'un projet en une session) + glossaire + classeur, après une revue APTE ou aux réserves acceptées | CdC Word et PDF + classeur mis en forme, dans le dossier d'envoi |
| 6 | Rétrospective | `/retrospective` | Le run | Rétro projet + itérations des skills |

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

Le découpage en blocs organise le travail sans remplacer la structure classique (`structure-cdc.md`) : chaque projet est vérifié sur la structure complète. Les sujets transverses vivent dans le **bloc global B0**, écrit une seule fois (cf. `cdc-machine-regles-communes`) ; chaque bloc ne porte que ce qui est propre à sa zone.

## Prompt copiable

Ces blocs sont une **feuille de route**, pas une commande groupée : on colle une commande à la fois, dans la session indiquée, quand la phase précédente a livré. Une feuille de route collée d'un coup ne lance que sa première commande ; l'agent propose ensuite la suivante.

Gros projet :

```
Je démarre un cahier des charges machine.

/cartographe <description du besoin machine>

Puis, pour chaque bloc (une session dédiée, ouverte par /passation) :
/cadrage
/redaction
/revue

Puis, dans une session neuve :
/revue (groupée : B0 + blocs gelés)

Dans la session maîtresse :
/consolidation

Enfin, dans une session neuve :
/revue (globale)
/mise-en-page (quand la revue globale est APTE, ou ses réserves acceptées)
/retrospective
```

Petit projet, une seule session :

```
/cadrage <description du besoin machine>
/redaction
/revue
/mise-en-page (quand la revue est APTE, ou ses réserves acceptées)
/retrospective
```

Sur une plateforme sans commandes `/`, écrire « Applique le skill cdc-machine-cadrage » (cf. `ADAPTATION.md`).
