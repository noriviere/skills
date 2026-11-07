# État du kit reconstitué (7 novembre 2026)

## D'où vient cette version

- Le dépôt GitHub `noriviere/skills` est illisible (compte suspendu), donc rien n'a pu en être repris.
- Point de départ : `skills-cdc-machine.zip` du dossier partagé. Je l'ai comparé au patch `ameliorations-portabilite.patch` : le zip est exactement l'état **après la PR #1**. Il ne contient **ni la PR #2, ni la PR #3, ni la PR #4**.
- Ces trois PR ont été **réécrites** à partir de ce qui a été dit dans les fils du projet et du rapport `test-vissage/00-RAPPORT-test-vissage.md`. Ce n'est pas une copie du texte fusionné sur GitHub : le fond est le même, la formulation peut différer.

## Ce qui a été réappliqué

**PR #2 (corrections du test vissage)**
- K1 : grille de sévérité dans `/revue` (BLOQUANT = sans valeur ou mot proscrit ; MAJEUR = valeur dégradée ; MINEUR = forme) ; la règle trop large « ambigu exploitable = BLOQUANT » est retirée. Le test passe le défaut 4.3 en BLOQUANT.
- K2 : notion inconnue (« je ne sais pas ce qu'est un PLr ») = expliquer puis aider à l'arbitrage ; le PLr découle de l'analyse de risque (gravité, fréquence, possibilité d'éviter).
- K3 : `referentiels.md` : règlement (UE) 2023/1230 ajouté (applicable au 20/01/2027) ; loi 2019-773 retirée (remplacée par le Code du travail L4121-1) ; EN 982/983, EN ISO 14118 et EN/IEC 61131 corrigées.
- K4 : croisement cadence brute/nette, TRS et temps de cycle au cadrage.
- K5 : limite « chapitre entier manquant » précisée ; budget et délais au chapitre 2 pour un projet en une session.
- Script de test complété (9 réponses ajoutées, 2 attendus de cadrage ajoutés).

**PR #3** : `redaction-pour-agents/mecanique-skill.md` (en-tête, skill de phase ou partagé, rôle de `/workflow`) ; description du skill sur une ligne et en français (elle était encore en `description: |`, en anglais).

**PR #4**
- Règles communes : aucune phase ne démarre sans la commande du demandeur ; la phase suivante est proposée dans un bloc copiable ; l'agent ne juge jamais seul qu'une étape est inutile.
- Lieu d'écriture demandé avant le premier livrable, puis noté pour ne plus le redemander.
- Garde-fou de lancement écrit en tête des 9 skills de phase.
- `ADAPTATION.md` : termes neutres « lancement explicite » et « lieu d'écriture », et recommandation (dossier du PC partagé avec le projet Claude, placé dans le Drive synchronisé).
- Workflow, cartographe, cadrage, passation et test alignés.

## Les fichiers

- `skills-cdc-machine-complet.zip` : le kit entier (14 skills, README, ADAPTATION, tests), avec `disable-model-invocation: true` sur les phases. C'est la version à mettre sur un nouveau dépôt ou dans Claude Code.
- `claude-ai/<skill>.zip` : un zip par skill, prêt à importer sur claude.ai.
- `reconstitution-pr2-pr3-pr4.patch` : le détail de ce que j'ai changé par rapport au zip d'origine.

## Ce qui manque ou reste à vérifier

1. **Texte exact des PR #2, #3 et #4** : perdu avec GitHub. Si tu as un clone local récent du dépôt, il fait foi ; envoie-le et je compare.
2. **Zips claude.ai sans `disable-model-invocation`** : le validateur de skills de claude.ai n'accepte que `name`, `description`, `license`, `allowed-tools`, `metadata` et `compatibility`. J'ai donc retiré ce champ des zips claude.ai pour que l'import ne soit pas refusé. Le blocage du lancement repose alors sur le garde-fou écrit et les règles communes. Le zip complet garde le champ.
3. **Les zips claude.ai par skill ne contiennent pas `ADAPTATION.md`** (fichier racine du kit) : les skills y renvoient, mais il ne sert qu'à l'installation.
4. **Non rejoué** : le cas de test vissage n'a pas été rejoué sur cette version reconstituée.
5. **Version Mistral** : celle importée sur Mistral est antérieure à toutes ces corrections ; à remplacer.
