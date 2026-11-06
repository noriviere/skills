# Mécanique d'un skill

La branche « skill » de `redaction-pour-agents` (`SKILL.md`) : ce qui change quand le document rédigé est un skill (frontmatter, choix d'invocation, skill d'aiguillage). Tout le reste de la rédaction relève de la référence générale de `SKILL.md`.

## Frontmatter

Format ouvert Agent Skills, lu par toutes les plateformes du kit (cf. `ADAPTATION.md`) :

- `name` : minuscules et tirets, identique au nom du dossier, **sur une seule ligne** (jamais `name: |`, qui ajoute un retour à la ligne au nom).
- `description` : le pointeur de contexte du skill, en une ligne ; les règles de pointeur de `SKILL.md` s'y appliquent.
- `disable-model-invocation: true` : seulement pour un skill invoqué par l'utilisateur (voir ci-dessous). Doubler par `policy: allow_implicit_invocation: false` dans `agents/openai.yaml` pour Codex.
- Le corps n'emploie que le vocabulaire neutre de plateforme (`ADAPTATION.md`) : « outil de questions à choix », « sous-agent », « stockage durable », jamais le nom d'un outil propre à une plateforme.

## Invocation

Deux choix, qui arbitrent entre les deux charges :

- **Invoqué par le modèle** (pas de `disable-model-invocation`) : la description reste en contexte en permanence, l'agent peut déclencher le skill seul, et **les autres skills peuvent l'appeler**. Charge de contexte permanente contre découvrabilité. C'est le cas des skills partagés du kit (`cdc-machine-regles-communes`, `cdc-machine-interrogatoire`, `cdc-machine-glossaire-arbitrages`, `cdc-machine-recherche`) : une référence utile à plusieurs phases vit en un seul endroit parce qu'un autre skill peut l'invoquer. La description porte alors les déclencheurs, un par branche.
- **Invoqué par l'utilisateur** (`disable-model-invocation: true`) : seul l'humain qui tape la commande le lance, et aucun autre skill ne peut l'appeler. Zéro charge de contexte, mais charge cognitive : l'humain est l'index qui doit se souvenir que le skill existe. La description devient un résumé d'une ligne pour l'humain, qui nomme la commande. C'est le cas des phases (`/cadrage`, `/redaction`, `/revue`…).

Choisir l'invocation par le modèle seulement si l'agent doit atteindre le skill seul, ou si un autre skill doit l'appeler.

Une référence dont ont besoin deux skills invoqués par l'utilisateur ne peut vivre dans aucun des deux : sans description, aucun ne peut appeler l'autre. La placer dans un skill partagé invocable par le modèle, ou dans un simple fichier que chacun désigne.

## Découper par invocation

Le découpage par invocation (le découpage par séquence est dans `SKILL.md`) : extraire un skill invocable par le modèle quand un mot-guide distinct doit le déclencher seul, ou qu'un autre skill doit l'atteindre. La nouvelle description coûte en contexte à chaque tour : cette portée indépendante doit le valoir.

## Skill d'aiguillage

Quand les skills invoqués par l'utilisateur deviennent trop nombreux pour être retenus, un **skill d'aiguillage** soigne la charge cognitive : un seul skill invoqué par l'utilisateur qui nomme les autres et dit quand lancer chacun. Il ne peut que les indiquer, pas les déclencher. Dans le kit, c'est `cdc-machine-workflow`.
