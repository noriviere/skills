# Mécanique d'un skill

À lire seulement pour écrire ou modifier un skill du kit. Le reste de `redaction-pour-agents` vaut pour tout document qu'un agent consomme.

## En-tête (frontmatter)

Format ouvert Agent Skills :

```yaml
---
name: cdc-machine-xxx
description: <pointeur sur une ligne : mot-clé métier en tête, puis les branches qui déclenchent>
disable-model-invocation: true   # skill de phase seulement
---
```

- `name` : minuscules et tirets, identique au nom du dossier, sur une ligne (jamais `name: |`).
- `description` : une ligne, en français ; c'est le pointeur qui décide quand le skill est atteint (cf. « Pointeurs de contexte »). Pour un skill de phase, elle nomme la commande (`/cadrage`).
- `agents/openai.yaml` à côté : nom affiché, description courte, et `allow_implicit_invocation: false` pour un skill de phase.
- Vocabulaire neutre de plateforme dans le corps (cf. `ADAPTATION.md`).

## Skill lancé par l'utilisateur ou appelé par l'IA

| | Skill de phase | Skill partagé |
| --- | --- | --- |
| Qui le lance | Le demandeur seul, par sa commande | Une phase, qui le charge |
| En-tête | `disable-model-invocation: true` | Sans ce champ ; la description commence par « Chargé seulement par une phase cdc-machine déjà lancée » |
| Corps | Commence par le garde-fou de lancement, puis « Applique d'abord `cdc-machine-regles-communes` » | Mécanique réutilisable, sans garde-fou |
| Fin | Propose la commande suivante dans un bloc copiable, sans la lancer | Rend la main à la phase |

Garde-fou de lancement, en tête de chaque skill de phase (à adapter au nom) :

```markdown
> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/xxx` ou « Applique le skill cdc-machine-xxx »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.
```

Le champ d'en-tête bloque le lancement sur les plateformes qui le lisent ; le garde-fou écrit couvre les autres, et le cas où l'agent lit le dépôt au lieu d'installer les skills.

## Rôle d'aiguillage de `/workflow`

Un skill par phase, jamais un méga-skill : chaque phase ne charge que son contexte. `cdc-machine-workflow` est l'aiguillage : il dit quelle phase lancer et donne les commandes à copier, sans exécuter aucune phase. Une nouvelle phase s'ajoute à sa table, et la table reste la source unique de l'ordre des phases.
