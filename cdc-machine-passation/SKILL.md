---
name: cdc-machine-passation
description: Passation d'une session CdC machine vers une autre session, un autre agent ou un collègue (/passation) - phase en cours, version qui fait foi, points ouverts, prochaines étapes, skills suggérés. Frontière de session du workflow par blocs ; adaptation de handoff de Matt Pocock.
disable-model-invocation: true
---

# CDC Machine : Passation

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/passation` ou « Applique le skill cdc-machine-passation »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

## Rôle

Compacter l'état d'un projet CdC machine en un document de passation, pour reprendre dans une autre session, avec un autre agent, ou transmettre à un collègue. Dans le workflow par blocs, c'est la **frontière de session** : la session maîtresse produit une passation par bloc, la session de bloc produit une passation retour.

Applique d'abord `cdc-machine-regles-communes`.

## Contenu du document de passation

1. **Phase en cours** : cartographie / cadrage / rédaction / revue / rétrospective, et où on en est dedans
2. **Bloc concerné** (si workflow par blocs) : quel bloc, ses interfaces déclarées, les blocs voisins
3. **Décisions actées** : renvoyer au registre des arbitrages et aux fichiers de `reponses/` par leurs identifiants, ne pas les recopier
4. **Livrables existants** : brief, CdC, classeur de validation, avec leur statut (draft, relu, signé) et **la version qui fait foi** de chacun ; toute passation nomme la version qui fait foi, le flou de version est un défaut
5. **Modifications de skills validées en session** : chaque skill et fichier modifié, l'essence du changement, et l'état du push sur le dépôt GitLab du kit (fait ou en attente) ; une passation retour muette sur ce point est un défaut de frontière, les modifications non poussées se perdent avec la session
6. **Taille** (passation retour d'un bloc) : rounds et questions réels du cadrage face à l'estimation du cartographe
7. **Points ouverts** : liste avec responsable et impact, telle quelle depuis le brief ou la dernière revue
8. **Prochaines étapes** : la prochaine action concrète, puis les suivantes
9. **Contexte de reprise** : le lieu d'écriture des livrables choisi par le demandeur, puis ce que le nouvel agent doit lire en premier (contexte type, brief, glossaire)
10. **Skills suggérés** : les skills que la session de reprise doit invoquer, dans l'ordre (ex. `/cadrage` puis `/redaction` puis `/revue`), avec pour chacun la raison et ce qu'il faut lui donner en entrée. Nommer les skills explicitement, sous forme de commandes à copier dans un bloc de code : la session neuve ne devine pas et ne lance rien d'elle-même. Toujours inclure `cdc-machine-regles-communes`.

## Règles

- La passation cite et pointe, elle ne duplique pas : le document fait référence aux livrables, il ne les réécrit pas.
- **Critère de complétion** : la passation est terminée quand un nouvel agent peut reprendre **sans relire la session d'origine** : phase localisée, prochains pas concrets, entrées de lecture et skills suggérés nommés.
- Si un point ouvert a bougé depuis le brief, la passation prime.
- Format Markdown court, une page maximum ; déposé dans le stockage durable du projet. Jamais de secret (mot de passe, accès) dans une passation.
