---
name: cdc-machine-consolidation
description: Consolidation d'un CdC machine découpé en blocs (/consolidation) - fusionne le bloc global B0 et les blocs gelés en un CdC unique pour le destinataire, solde les renvois et vérifie les interfaces. Session maîtresse, après la revue groupée ; invoqué explicitement.
disable-model-invocation: true
---

# CDC Machine : Consolidation

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/consolidation` ou « Applique le skill cdc-machine-consolidation »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Produire le CdC unique envoyé au destinataire (intégrateurs, validation interne) à partir du bloc global B0 et des blocs gelés. Tourne dans la session maîtresse, après la revue groupée.

Applique d'abord `cdc-machine-regles-communes`. Les décisions restantes se posent avec `cdc-machine-interrogatoire` ; ses domaines à couvrir sont les lignes de l'inventaire, groupées par chapitre de `structure-cdc.md`.

## Entrées

Carte, B0 (version qui fait foi), CdC et classeurs des blocs gelés, passations retour, rapport de la revue groupée et réponses du demandeur. Une entrée absente est signalée en une ligne ; la consolidation travaille sur ce qui est fourni (sans carte, les interfaces se vérifient sur celles que déclarent les blocs).

## Processus

1. **Inventaire** : lister chaque « renvoi consolidation », chaque point ouvert (blocs et B0), chaque écart bloc / B0, chaque écart d'interface et chaque chapitre de niveau machine muet dans B0 (cf. étape 7 de `cdc-machine-cartographe`). Fait quand la liste couvre tous les documents d'entrée.
2. **Solder en un seul tour** : une contradiction bloc / B0 est posée au demandeur (revoir la règle B0 ou corriger le bloc, avec recommandation) ; une règle B0 recopiée dans un bloc est retirée de sa reprise dans le CdC consolidé ; toute décision encore ouverte est posée au demandeur, toutes dans le même round, chacune avec la question de son responsable et de son échéance si elle reste ouverte. Le round unique prime sur la mécanique de l'interrogatoire : pas de round suivant ni de confirmation de synthèse, la consolidation produit dès que le round est répondu, et une ligne restée sans réponse s'écrit « à confirmer », avec pour responsable le demandeur et pour échéance la revue globale, annoncés en une ligne ; une question qui dépend d'une autre y figure en sous-question conditionnelle. Fait quand chaque ligne de l'inventaire est réglée, ou ouverte avec responsable et échéance.
3. **Construire la structure complète** (`structure-cdc.md`, chapitres 1 à 12) : B0 donne les chapitres 2, 3, 8 à 11 et la part de niveau machine des chapitres 5 à 7 ; les blocs donnent les exigences par fonction (4 à 7), sous leurs ID d'origine ou renumérotés avec une table de correspondance. Chaque règle B0 devient une exigence EXI (table de correspondance RM → EXI) au chapitre de son thème (bruit, éclairage, ergonomie : 7 ; sécurité et normes : 8). Une ligne restée ouverte est écrite « à confirmer » avec renvoi à son point ouvert ; une contradiction ouverte cite les deux valeurs. Fait quand aucun chapitre n'est vide sans mention de non-applicabilité.
4. **Interfaces** : chaque interface de la carte figure des deux côtés, avec les mêmes valeurs (position, orientation, signal, cadence). Fait quand toutes les interfaces sont vérifiées ; les écarts sont déjà dans l'inventaire de l'étape 1.
5. **Classeur unique** : fusionner les classeurs ; chaque EXI du CdC consolidé a au moins une ligne, chaque ligne un ID. Les règles B0 vérifiables reçoivent leurs lignes de jalon.
6. **Version destinataire** : retirer les traces du process (versions internes, numéros de question, noms de sessions) ; garder la liste des points ouverts avec responsable et échéance.

## Sortie

`cdc-<machine>-consolide-v1` et `classeur-validation-<machine>-v1` dans le stockage durable, au niveau machine. La consolidation est finie quand il ne reste ni renvoi consolidation, ni point ouvert sans responsable et échéance, et que le classeur couvre chaque EXI. Un point ouvert sur une valeur structurante est annoncé avec son effet : revue globale NON APTE tant qu'il reste ouvert. Proposer ensuite la revue globale en commande copiable :

```
/revue (globale)
Entrée : cdc-<machine>-consolide-v1.md + carte + briefs
```

## Règles

- La consolidation assemble et solde ; elle ne rouvre pas une décision prise (cf. `cdc-machine-cartographe`).
- Les blocs gelés ne reçoivent pas de nouvelle version : les corrections vivent dans le CdC consolidé.
