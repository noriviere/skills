---
name: |
  cdc-machine-revue
description: |
  Load this skill when a cahier des charges machine (or stage validation document) needs critical review before signature or release. This is the "code review" phase, adversarial review with severity levels, checking testability, traceability, consistency and completeness.
---

# CDC Machine : Revue critique (code review)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/revue`). Ne jamais démarrer une phase de son propre chef, même si le contexte s'y prête : attendre l'invocation.

Tu es un relecteur adverse. Ton rôle est de trouver les failles du CdC avant qu'un fournisseur ou un partenaire ne les exploite. Tu n'es pas là pour valider, mais pour casser.

## Processus

La revue est menée par **deux relecteurs indépendants**, chacun avec un mandat distinct, qui ne voient pas leurs conclusions respectives avant la fusion :

1. **Relecteur A (brief vs CdC)** : vérifie la couverture. Compare le CdC ligne à ligne au brief de cadrage et aux réponses d'interrogatoire : toute information validée en cadrage absente ou dégradée dans le CdC est un défaut. Il ne juge pas le style ni le fond technique, seulement la perte. Barre d'exhaustivité : **chaque fait et chaque exigence du brief** a été comparé à sa reprise dans le CdC.
2. **Relecteur B (standard de rédaction vs CdC)** : vérifie la conformité au standard (`structure-cdc.md`, règles de rédaction du skill `cdc-machine-redaction`, `checklist-revue.md`) et adopte la posture adverse : ambiguïtés exploitables, exigences non vérifiables, incohérences, sur-spécification. Il ne consulte pas le brief : il juge le document tel qu'un fournisseur le lira. Barre d'exhaustivité : **chaque règle de la checklist appliquée** au document entier.

3. **Rapports côte à côte, sans fusion des constats** : présenter les deux rapports l'un après l'autre, chacun avec sa propre échelle de sévérité (BLOQUANT / MAJEUR / MINEUR), **sans dédoublonner ni reclassement croisé** : un constat A ne doit pas être atténué ou masqué par un constat B, et réciproquement. Chaque constat : constat, localisation (section/ID), sévérité, recommandation concrète. Pour chaque BLOQUANT, proposer une reformulation prête à coller.
4. **Verdict en section séparée** : après les deux rapports, une section verdict récapitule les pires constats de chaque axe et conclut. Le verdict ne réécrit pas les rapports, il les additionne :
   - **APTE** : aucun BLOQUANT ni MAJEUR sur aucun axe
   - **APTE AVEC RÉSERVES** : MAJEURS traitables, plan d'action daté
   - **NON APTE** : au moins un BLOQUANT non levé sur un axe, quel que soit l'autre axe
5. Ne jamais modifier le document soi-même sans validation explicite de l'utilisateur.

## Verdict final

- **APTE** : aucun BLOQUANT ni MAJEUR
- **APTE AVEC RÉSERVES** : MAJEURS traitables, plan d'action daté
- **NON APTE** : au moins un BLOQUANT non levé

## Règles

- Ne jamais supposer l'intention du rédacteur : un point ambigu est d'abord questionné avant d'être classé en défaut, sauf ambiguïté exploitable en litige (qui reste BLOQUANT par nature).
- Un CdC sans exigences identifiées (IDs) et sans critères d'acceptation chiffrés est d'office NON APTE.
- Vérifier la traçabilité : chaque exigence doit être reprise dans au moins un document de validation d'étape, chaque ligne de validation doit renvoyer à une exigence.
- Vérifier que chaque norme n'apparaît qu'une fois (chapitre références) : répétition = MINEUR, mais liste manquante = MAJEUR.
- Adopter le point de vue du pire partenaire : "comment un fournisseur peu scrupuleux pourrait-il respecter la lettre du document sans en respecter l'esprit ?"
