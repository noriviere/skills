# Skills CdC machine

Kit de skills pour écrire des cahiers des charges machine avec un agent IA, construit sur la base conceptuelle des skills de [Matt Pocock](https://github.com/mattpocock/skills) (grilling, wayfinder, domain-modeling, code-review, handoff…) appliquée au métier. Format ouvert Agent Skills : utilisable avec Claude, Codex, Copilot, Gemini, Mistral ou tout agent capable de lire un `SKILL.md`. Voir [ADAPTATION.md](ADAPTATION.md) pour installer et adapter.

## Phases (invoquées par l'utilisateur)

Aucune phase ne se lance seule : l'agent propose la commande suivante à copier, et demande où écrire les documents dès le premier message de la phase s'il ne le sait pas encore.


- `cdc-machine-workflow` : mode d'emploi, ordre des phases, prompt copiable (/workflow)
- `cdc-machine-cartographe` : carte des décisions et découpage en blocs fonctionnels (/cartographe)
- `cdc-machine-cadrage` : interrogatoire du besoin et brief (/cadrage)
- `cdc-machine-redaction` : rédaction du CdC et du classeur de validation (/redaction)
- `cdc-machine-revue` : revue à deux relecteurs isolés et verdict (/revue)
- `cdc-machine-consolidation` : CdC unique à partir du bloc global B0 et des blocs gelés (/consolidation)
- `cdc-machine-mise-en-page` : CdC Word et PDF et classeur mis en forme, prêts à envoyer (/mise-en-page)
- `cdc-machine-retrospective` : rétrospective et itération des skills (/retrospective)
- `cdc-machine-passation` : frontière de session, document de passation (/passation)
- `cdc-machine-reception` : guide de réception pas-à-pas sur site (/reception)
- `cdc-machine-jai-pas-compris` : re-pitch avec le contexte manquant (/jai-pas-compris)

## Skills partagés (appelés par les phases)

- `cdc-machine-regles-communes` : règles valables dans toutes les phases et sessions
- `cdc-machine-interrogatoire` : mécanique d'interrogatoire par frontière (grilling)
- `cdc-machine-glossaire-arbitrages` : glossaire projet et registre des arbitrages (domain-modeling)
- `cdc-machine-recherche` : établir un fait sourcé (/recherche)
- `redaction-pour-agents` : comment écrire et modifier ces skills (writing-for-agents)

## Chargeur et version

`cdc` est le chargeur : installé seul, il lit la phase demandée (`/cdc cadrage`) dans ce dépôt, à l'étiquette `stable`, et annonce la version lue. `VERSION` porte le numéro du kit (`année.mois.jour-rang`), mis à jour à chaque push. L'étiquette `stable` se déplace sur un commit après un rejeu de test réussi.

## Tester une modification

[tests/README.md](tests/README.md) contient un cas de référence rejouable (poste de vissage) avec les attendus de chaque phase. Le rejouer avant de pousser une modification de skill.
