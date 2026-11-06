---
name: redaction-pour-agents
description: |
  Load this skill when creating or editing any document an agent consumes: a SKILL.md of the cdc-machine kit, a support file (referentiels.md, structure-cdc.md, checklist-revue.md), the contexte type, a passation, or any pointer naming such a doc. Reference for wording, hierarchy, completion criteria, leading words and pruning. French adaptation of Matt Pocock's writing-for-agents.
---

# Rédaction pour agents (writing-for-agents)

Référence pour rédiger tout document qu'un agent consomme : un `SKILL.md` du kit cdc-machine, un fichier support (`referentiels.md`, `structure-cdc.md`, `checklist-revue.md`), le contexte type, une passation, ou tout document désigné par un pointeur. L'emballage diffère ; la rédaction non : les mêmes leviers rendent chacun prévisible, parce que l'agent suit le même **processus** à chaque exécution plutôt qu'il ne produit le même résultat.

Quand le document rédigé est un skill : frontmatter au format Agent Skills (`name` en minuscules et tirets, identique au nom du dossier, sur une ligne ; `description` qui sert de pointeur) ; `disable-model-invocation: true` pour un skill de phase invoqué par l'utilisateur, jamais pour un skill partagé qu'un autre skill appelle. Vocabulaire neutre de plateforme (cf. `ADAPTATION.md`).

## Pointeurs de contexte

Un **pointeur de contexte** est une référence tenue dans le contexte de l'agent qui nomme un document hors contexte et encode la condition d'y accéder. La description d'un skill en est un ; une ligne d'une passation qui nomme un livrable en est un autre ; une ligne "Contexte de reprise" aussi. C'est la **formulation** du pointeur, pas sa cible, qui décide quand l'agent atteint le document, et avec quelle fiabilité. Un document indispensable derrière un pointeur mal formulé est un bug de variance : aiguiser la formulation d'abord, et intégrer le contenu au fichier seulement si l'aiguisage échoue.

Un pointeur fait deux travaux : dire ce qu'est le document, et lister les **branches** qui doivent déclencher l'accès (une branche est un cas distinct que le document traite ; des exécutions différentes suivent des chemins différents dedans). Chaque mot d'un pointeur toujours chargé coûte à chaque tour, donc il mérite une taille encore plus sévère que le corps :

- **Mot-guide en tête** : le pointeur travaille là où il déclenche ; le mot décisif vient en premier.
- **Un déclencheur par branche.** Des synonymes qui renomment une même branche écrivent la branche deux fois ; les fusionner et ne garder que les branches réellement distinctes.
- **Couper l'identité que le corps porte déjà** (le nom du skill, son thème : le corps la charge à chaque exécution).

## Les deux charges

Chaque document et chaque pointeur ajouté dépense l'un de deux budgets :

- La **charge de contexte** est le coût du matériel toujours chargé dans la fenêtre de l'agent : une ligne de contexte type, une description de skill, tout ce qui siège en contexte à chaque tour, dépensant tokens et attention, qu'il déclenche ou non.
- La **charge cognitive** est le coût pour l'humain : quels documents existent, et quand atteindre lequel. L'humain est l'index. Ce n'est pas un coût à minimiser : c'est le prix de son agentivité ; le dépenser là où son jugement compte, le retirer là où il ne compte pas.

Un document atteint seulement via un pointeur échappe à la charge de contexte au prix de la ligne du pointeur ; un document sans pointeur du tout repose entièrement sur la charge cognitive.

## Hiérarchie de l'information

Un document est construit sur deux types de contenu : des **étapes** (les actions ordonnées que l'agent exécute) et de la **référence** (définitions, règles, faits consultés à la demande). Les deux se mélangent librement : tout étapes (une recette), tout référence (les règles d'une revue, ce skill), ou les deux. La décision centrale est la position de chaque élément sur la **hiérarchie de l'information**, une échelle classée par l'immédiateté du besoin :

1. **Étape en fichier** : le palier primaire ; ce que l'agent fait, dans l'ordre.
2. **Référence en fichier** : consultée à la demande. Souvent un ensemble plat légitime (toutes les règles de la revue sur le même palier : `checklist-revue.md` chargé en tête de revue), ce qui est une bonne disposition, pas une odeur.
3. **Référence divulguée** : poussée dans un fichier séparé, atteinte par un pointeur de contexte, chargée seulement quand le pointeur déclenche. Va d'un fichier frère dans le même dossier (`referentiels.md` à côté du SKILL.md de cadrage) jusqu'à la référence pleinement externe, que tout document peut désigner.

Pousser trop peu vers le bas et le sommet bloat ; pousser trop et on cache un matériel dont l'agent a besoin. Cette tension est toute la décision.

La **divulgation progressive** est le mouvement vers le bas de l'échelle (hors du fichier principal, derrière un pointeur) pour garder le sommet lisible. Pas d'abord une optimisation de tokens : c'est ainsi que la hiérarchie est protégée. Le branchement est le test de divulgation le plus propre : intégrer ce dont chaque branche a besoin, et pousser derrière un pointeur ce que seules certaines branches atteignent. Quand un document a des étapes, une référence en fichier qui devrait être divulguée les enterre et transforme l'attention en loterie : un levier de variance, pas seulement de lisibilité.

La **co-localisation** est le compagnon intra-fichier : là où l'échelle décide *jusqu'où descendre* un élément, la co-localisation décide *ce qui est à côté* une fois là. Garder la définition d'un concept, ses règles et ses mises en garde sous un seul titre plutôt que dispersées, pour que lire une partie emporte ses voisines. Le test : le document doit se lire comme une documentation écrite pour l'agent. (À distinguer de la duplication, qui répète un même sens en deux lieux ; la dispersion fragmente un même sens à travers plusieurs.)

La **dispersion** (sprawl) est le mode d'échec ici : un document simplement trop long, même si chaque ligne est vivante et unique. L'attention s'amincit sur l'excès, et chaque ligne en plus est une de plus à garder pertinente. Le remède est l'échelle : divulguer la référence derrière des pointeurs, et découper par branche ou par séquence pour que chaque chemin ne porte que ce qu'il lui faut.

## Étapes et critères de complétion

Chaque étape se termine sur un **critère de complétion**, la condition qui dit à l'agent que le travail est fini. Deux propriétés en font un levier :

- **La clarté** : l'agent peut-il distinguer fait de pas-fait ? Une borne vague (« compréhension partagée atteinte » sans reformulation) invite la **complétion prématurée** : terminer l'étape avant qu'elle soit réellement finie, l'attention glissant vers *être fini*. Les étapes encore visibles en aval (les **étapes post-complétion**) fournissent l'attraction ; la clarté de la borne est la résistance. Défendre dans l'ordre : **aiguiser la borne d'abord** (local et bon marché) ; seulement si elle est irréductiblement floue *et* que la précipitation s'observe, masquer les étapes suivantes en découpant la séquence. Le masquage ne fonctionne qu'à travers une vraie frontière de contexte (une passation, une session de bloc ; un appel interne laisse les étapes suivantes en contexte et ne libère rien).
- **L'exigence** (demand) : ce qu'elle réclame. « Chaque fait du brief comparé à sa reprise dans le CdC » force un travail complet là où « vérifier la couverture » ne le force pas. L'exigence entraîne le **travail de fond** (le creusement que l'agent fait dans le travail, latent dans la formulation plutôt qu'écrit comme une étape à part), et elle n'est pas liée aux étapes : « chaque règle de la checklist appliquée » lie un corpus de référence plat exactement comme « chaque étape faite » lie une séquence ; c'est ainsi qu'un document tout-référence porte quand même une barre d'exhaustivité.

Les critères les plus forts sont à la fois vérifiables et exhaustifs.

## Quand découper

Découper un document en deux dépense l'une des deux charges, donc découper seulement quand la coupe le mérite :

- **Par séquence** : découper une suite d'étapes quand les étapes post-complétion tentent l'agent de bâcler celle devant elles. Les tenir hors de vue pousse plus de travail de fond sur la tâche en cours. Dans notre kit, la **passation** est la vraie frontière de contexte : une session de bloc ne voit pas la revue qui viendra. Se méfier de l'inverse : fusionner des séquences expose chaque étape à celles qui suivent, et invite la complétion prématurée.
- **Par invocation** : voir le skill `cdc-machine-workflow` (un skill par phase, jamais un méga-skill, pour que chaque phase charge uniquement son contexte).

## Mots-guides

Un **mot-guide** est un concept compact déjà présent dans le pré-entraînement du modèle, avec lequel l'agent pense en exécutant le document (frontière, brouillard, balayage, filet de sécurité, fenêtre efficace). Répété comme un token, jamais comme une phrase, il accumule une définition distribuée et ancre toute une région de comportement en un minimum de tokens, en recrutant des acquis que le modèle détient déjà. Frapper le sien fonctionne si la définition est claire, mais un mot inventé ne recrute rien : on paie en tokens de définition ce qu'un mot pré-entraîné donne gratis ; chercher le mot existant d'abord.

Il ancre deux fois. Dans le corps, l'**exécution** : l'agent atteint le même comportement chaque fois que le mot apparaît, et dans la référence plate il concentre l'attention sur une classe de choses à chercher. Dans un pointeur, l'**invocation** : quand le même mot vit dans les prompts, les documents et les livrables, l'agent relie cette langue partagée au matériel et l'atteint plus fiablement.

Chasser les occasions de refactoriser avec des mots-guides. Une triade épelée sur trois sites, un pointeur qui dépense une phrase pour gesticuler une seule idée : chaque est un passage qui supplie de s'effondrer en un token :

- « questions posées seulement quand leurs prérequis sont réglés » → **frontière**
- « décisions pressenties mais pas encore formulables » → **brouillard**
- « vérifier tous les chapitres de la structure à chaque bloc » → **balayage**

Double gain : moins de tokens, et un crochet plus net où accrocher la pensée. Supposer que tout document porte des reformulations que des mots-guides peuvent retirer. Aller les chercher.

**La négation** est le mode d'échec voisin de ce levier : piloter par interdit traîne le comportement interdit dans le contexte et le rend *plus* disponible, pas moins. « Ne pas penser à un éléphant », et l'éléphant occupe tout ; la négation est un modificateur faible que le concept fortement activé écrase, donc l'interdit se lit à moitié comme l'ordre de faire la chose. Énoncer la **cible positive** (« toute information absente devient une question explicite ») pour que l'interdit ne soit jamais prononcé. Une interdiction mérite sa place seulement comme garde-fou dur impossible à formuler positivement ; même là, l'appairer à sa cible positive pour que l'attention atterrisse sur ce qu'il faut faire. Nos gardes-fous durs : « jamais supposer » et « jamais de push sans validation » gardent leur interdit, apparié à leur cible.

## Élagage

- Garder chaque sens dans une **source de vérité unique** : un lieu autoritaire, pour que changer le comportement soit une édition en un seul endroit. La **duplication** (le même sens en plusieurs lieux) coûte maintenance et tokens, et gonfle la proéminence d'un sens sur l'échelle au-delà de son rang réel. (L'inverse accidentel du mot-guide, qui répète volontairement le token, jamais le sens.)
- L'**environnement** est une source de vérité aussi (la structure du dépôt, les fichiers support, la table des phases du skill workflow), et un document qui la reprend est un **cache** : une copie d'une consultation, qui ne mérite sa charge que si la consultation est coûteuse. Mettre en cache ce que l'agent ne peut pas trouver en regardant : la convention non écrite, la raison derrière un choix, le piège qu'aucun fichier n'avoue. Laisser les consultations à un fichier, une commande, à l'environnement, où elles ne peuvent pas moisir.
- Vérifier chaque ligne pour sa **pertinence** : porte-t-elle encore sur ce que fait le document ? Une ligne perd sa pertinence en n'ayant jamais porté sur la tâche (pure exposition, ou branche qui devrait être divulguée) ou en se périssant à mesure que le comportement ou le monde qu'elle décrit change. Sans discipline d'élagage, le destin par défaut est le **sédiment** : des couches périmées qui se déposent parce qu'ajouter paraît sûr et retirer risqué, jusqu'à devoir carotter à travers elles pour trouver ce qui vit encore. C'est la rétrospective qui cure le sédiment, à chaque run.
- Chasser les **no-ops** phrase par phrase : une instruction que le modèle obéit déjà par défaut paie une charge pour ne rien dire. Le test (change-t-elle le comportement par rapport au défaut ?) est relatif au modèle, pas au lecteur : deux personnes qui divergent sur un no-op divergent sur le défaut, et le règlent en exécutant le document, pas en débattant. Quand une phrase échoue, supprimer la phrase entière plutôt que rogner ses mots. Le test note aussi les mots-guides : un mot trop faible pour battre le défaut (« sois exhaustif » quand l'agent est déjà exhaustif-ish) est un no-op, et le remède est un mot plus fort, pas une technique différente.

## Application au kit cdc-machine

- Les descriptions de skills (frontmatter) sont des pointeurs : mot-clé métier en tête (cadrage, revue, passation...), branches distinctes, pas de synonymes.
- Les fichiers support sont la référence divulguée : chargés seulement par la phase qui les utilise.
- **Composer, ne pas recopier** : une mécanique utilisée par plusieurs phases (règles communes, interrogatoire, glossaire et arbitrages, recherche) vit dans un skill partagé que les phases appellent ; une phase n'en garde que son spécifique métier.
- Les mots-guides du kit (frontière, brouillard, balayage, filet de sécurité, fenêtre efficace) vivent une seule fois chacun, dans le skill qui les définit ; les autres skills les utilisent sans les redéfinir.
- Les interdits collaboratifs (jamais supposer, jamais de push sans validation) restent des gardes-fous durs, chacun apparié à sa cible positive.
- Toute modification de skill passe par ce skill puis par la validation push (`cdc-machine-retrospective` l'intègre comme passe permanente).
