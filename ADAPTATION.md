# Adapter le kit à une plateforme

Les skills suivent le format ouvert **Agent Skills** : un dossier par skill, un `SKILL.md` avec un frontmatter `name` + `description`, et des fichiers support à côté. Ce format est lu tel quel par Claude (Claude.ai, Claude Code), Codex, GitHub Copilot, Gemini CLI et d'autres agents. Chaque skill a aussi un `agents/openai.yaml` pour Codex (nom affiché, invocation). Les corps de skills n'emploient que des termes neutres, listés ci-dessous ; seule cette page dit comment chaque plateforme les réalise.

## Termes neutres

| Terme des skills | Ce que c'est | Si la plateforme ne l'a pas |
| --- | --- | --- |
| **Commande `/xxx`** | Invocation explicite d'un skill de phase, seul déclencheur d'une phase | Écrire « Applique le skill cdc-machine-xxx » |
| **Commande à copier** | Bloc de code contenant la prochaine commande, que l'agent propose sans la lancer | Identique sur toutes les plateformes |
| **Outil de questions à choix** | Outil qui affiche des questions avec options cliquables | Questions en texte, au format ❓ / ➡️ de `cdc-machine-interrogatoire` |
| **Sous-agent** | Agent lancé avec un contexte vierge, qui rend un rapport | Une nouvelle conversation par sous-agent, en n'y collant que ses entrées |
| **Stockage durable** | Endroit où les livrables survivent à la session, choisi par le demandeur au premier livrable | Un dossier partagé ou un dépôt Git, organisé comme dans `cdc-machine-regles-communes` |
| **Contexte type** | Mémoire ou connaissances de projet lues à chaque cadrage | Un fichier `contexte-type.md` joint en début de session |
| **Charger un skill** | Faire entrer un autre skill en contexte | Joindre ou coller son `SKILL.md` |

## Champ `disable-model-invocation`

Les skills de phase (`cadrage`, `cartographe`, `redaction`, `revue`, `retrospective`, `passation`, `reception`, `jai-pas-compris`, `workflow`) portent `disable-model-invocation: true` : ils ne se lancent que sur demande. Claude respecte ce champ ; Codex lit l'équivalent `allow_implicit_invocation: false` dans `agents/openai.yaml` ; les plateformes qui ne le connaissent pas l'ignorent, et la description (qui nomme la commande) reste le déclencheur.

Les skills partagés (`regles-communes`, `interrogatoire`, `glossaire-arbitrages`, `recherche`) ne portent pas ce champ : les phases doivent pouvoir les appeler.

**Ce champ ne protège que les skills installés.** Si l'agent lit les fichiers du dépôt au lieu de les charger comme skills (« récupère le repo et charge les skills »), il ignore le frontmatter. Deux garde-fous restent alors : la ligne **Lancement** en tête de chaque phase et la règle « Lancement des phases » de `cdc-machine-regles-communes`. Pour un usage réel, installer les skills plutôt que de les faire lire.

## Par plateforme

| Plateforme | Installer | Questions à choix | Sous-agents | Stockage durable |
| --- | --- | --- | --- | --- |
| Claude Code | Copier les dossiers dans `.claude/skills/` (projet) ou `~/.claude/skills/` | `AskUserQuestion` | Outil Agent / Task | Le dépôt Git du projet |
| Claude.ai | Paramètres → Capacités → Skills : importer chaque dossier en .zip | Texte ou widget de questions | Non : nouvelle conversation | Fichiers du projet Claude, ou Google Drive via connecteur |
| Mistral Le Chat | Selon l'offre : import de skills si disponible, sinon contenu des `SKILL.md` dans les instructions d'un agent ou d'un projet | `ask_user_question` | Non : nouvelle conversation | Bibliothèque du projet |
| Codex, Copilot, Gemini CLI | Dossier de skills de l'outil (voir sa doc), ou plugin | Texte | Selon l'outil | Le dépôt Git |
| Sans gestion de skills (ChatGPT, autre) | Coller `cdc-machine-regles-communes` dans les instructions personnalisées ; joindre le `SKILL.md` de la phase à chaque session | Texte | Non : nouvelle conversation | Dossier partagé |

Les chemins d'installation évoluent vite : vérifier la documentation de la plateforme le jour de l'installation.

## Règles communes toujours présentes

Chaque phase charge `cdc-machine-regles-communes` elle-même. Sur une plateforme où un skill ne peut pas en appeler un autre, coller son contenu dans les instructions du projet ou de l'agent : il sera alors en contexte dans toutes les sessions, y compris les sessions de bloc.

## Où écrire les livrables

Au premier livrable d'une machine, la phase demande où écrire (règle « Emplacement demandé » de `cdc-machine-regles-communes`). Choix conseillés :

| Plateforme | Emplacement conseillé | Condition |
| --- | --- | --- |
| Claude (app de bureau, projet ou Cowork) | Un dossier de l'ordinateur partagé avec le projet, par exemple `CdC-machines/` | L'ordinateur doit être allumé et l'app connectée pendant les sessions |
| Claude Code | Un dossier du dépôt Git ou un dossier local hors dépôt | Committer et pousser pour que les sessions suivantes le voient |
| Mistral Le Chat | Google Drive via le connecteur, ou la bibliothèque du projet | Connecteur Drive autorisé |
| Autres | Dossier partagé ou dépôt Git | — |

**Pour passer d'une IA à l'autre** sur la même machine, placer ce dossier dans le dossier Google Drive synchronisé de l'ordinateur : Claude y écrit en local, Mistral le lit via Drive, et les livrables restent au même endroit.

L'emplacement retenu est noté dans la carte (ou le brief) et repris par chaque passation, pour ne pas être redemandé.
