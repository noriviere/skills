# Adapter le kit à une plateforme

Les skills suivent le format ouvert **Agent Skills** : un dossier par skill, un `SKILL.md` avec un frontmatter `name` + `description`, et des fichiers support à côté. Ce format est lu tel quel par Claude (Claude.ai, Claude Code), Codex, GitHub Copilot, Gemini CLI et d'autres agents. Chaque skill a aussi un `agents/openai.yaml` pour Codex (nom affiché, invocation). Les corps de skills n'emploient que des termes neutres, listés ci-dessous ; seule cette page dit comment chaque plateforme les réalise.

## Termes neutres

| Terme des skills | Ce que c'est | Si la plateforme ne l'a pas |
| --- | --- | --- |
| **Commande `/xxx`** | Invocation explicite d'un skill de phase | Écrire « Applique le skill cdc-machine-xxx » |
| **Outil de questions à choix** | Outil qui affiche des questions avec options cliquables | Questions en texte, au format ❓ / ➡️ de `cdc-machine-interrogatoire` |
| **Sous-agent** | Agent lancé avec un contexte vierge, qui rend un rapport (relecteurs A et B, recherche) | Une nouvelle conversation par sous-agent, en n'y collant que ses entrées |
| **Stockage durable** | Endroit où les livrables survivent à la session | Un dossier partagé ou un dépôt Git, organisé comme dans `cdc-machine-regles-communes` |
| **Lancement explicite** | Une phase ne démarre que sur la commande du demandeur ; l'agent propose la suivante dans un bloc copiable | Garde-fou écrit en tête de chaque phase (cf. ci-dessous) |
| **Lieu d'écriture** | Dossier où vivent les livrables, demandé au demandeur dans le premier message de la phase s'il n'est pas encore connu | Voir « Lieu d'écriture des livrables » ci-dessous |
| **Contexte type** | Mémoire ou connaissances de projet lues à chaque cadrage | Un fichier `contexte-type.md` joint en début de session |
| **Exécution de scripts** | Lancer les scripts Python de `/mise-en-page` (avec LibreOffice et Playwright) | Faire la mise en page sur une plateforme qui exécute du code ; ailleurs, livrer le Markdown et le classeur tels quels |
| **Charger un skill** | Faire entrer un autre skill en contexte | Joindre ou coller son `SKILL.md` |

## Lancement explicite et champ `disable-model-invocation`

Les skills de phase (`cadrage`, `cartographe`, `redaction`, `revue`, `consolidation`, `mise-en-page`, `retrospective`, `passation`, `reception`, `jai-pas-compris`, `workflow`) portent `disable-model-invocation: true` : ils ne se lancent que sur demande. Claude respecte ce champ ; Codex lit l'équivalent `allow_implicit_invocation: false` dans `agents/openai.yaml` ; les plateformes qui ne le connaissent pas l'ignorent, et la description (qui nomme la commande) reste le déclencheur.

Les skills partagés (`regles-communes`, `interrogatoire`, `glossaire-arbitrages`, `recherche`) ne portent pas ce champ : les phases doivent pouvoir les appeler. Leur description commence par « Chargé seulement par une phase cdc-machine déjà lancée », pour qu'ils ne se chargent pas hors d'une phase.

Le champ ne joue que si les skills sont **installés**. Un agent qui lit le dépôt au lieu d'installer les skills ignore l'en-tête : c'est pourquoi chaque phase commence aussi par un **garde-fou de lancement** écrit, et `cdc-machine-regles-communes` pose la règle « une phase ne démarre que sur la commande du demandeur ». Pour un test, installer les skills plutôt que faire lire le dépôt.

## Lieu d'écriture des livrables

Dès le premier message d'une phase, si le lieu n'est pas déjà connu, l'agent demande où écrire, puis note le choix dans la carte ou le brief. Recommandations :

| Plateforme | Lieu conseillé |
| --- | --- |
| Claude (Claude.ai, projets, Claude Code) | Un dossier du PC partagé avec le projet Claude, qui sert de stockage durable. Le placer dans le dossier Google Drive synchronisé du PC : Claude y écrit en local, les autres IA le lisent via Drive. Limite : le PC doit être allumé pendant les sessions Claude |
| Mistral Le Chat | Le même dossier Drive, lu via le connecteur Drive ; sinon la bibliothèque du projet |
| Codex, Copilot, Gemini CLI | Le dépôt Git du projet |
| Sans stockage | Un dossier partagé, où le demandeur dépose chaque livrable à la main |

**Stockage sans réécriture** (connecteur, par exemple Google Drive, qui crée des fichiers sans pouvoir modifier leur contenu) : écrire une nouvelle version par round validé, pas par modification, et déplacer la précédente dans `archives/` au même moment.

## Installer le chargeur seul

Au lieu d'installer chaque skill, installer seulement `cdc` : il lit le reste du kit sur le dépôt, à l'étiquette `stable`. Il lui faut un accès réseau à gitlab.com à chaque lancement. Les phases se lancent alors par `/cdc <phase>`, et aucun skill partagé n'est installé.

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
