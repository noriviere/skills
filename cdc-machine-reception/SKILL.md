---
name: |
  cdc-machine-reception
description: |
  Load this skill when preparing or running an on-site machine reception (SAT, QAO, levée de réserves). Generates a step-by-step interactive reception guide from the validation workbook, with expected results and failure branches, feeding the validation statuses.
---

# CDC Machine : Guide de réception (wizard)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/reception`). Ne jamais démarrer de son propre chef.

## Rôle

Générer un **guide de réception pas-à-pas** pour la personne physiquement devant la machine, à partir du document de validation du jalon concerné (SAT/QAO, levée de réserves). Le guide transforme le PV rempli de mémoire en séquence guidée sur le terrain.

## Processus

1. **Lire le jalon concerné** dans le classeur de validation : chaque ligne d'essai devient une étape.
2. **Ordonner la séquence** selon la logique de terrain, pas l'ordre du tableau :
   - Vérifications préalables (raccordements, utilitaires, consignation vérifiable)
   - Essais sécurité (arrêts d'urgence, protections)
   - Essais fonctionnels, puis performances (cadence, TRS)
   - Contrôles qualité, données, ergonomie
3. **Formater chaque étape** :
   - L'action à faire (une phrase, observable)
   - Le résultat attendu (chiffré si l'exigence l'est)
   - Le branchement en cas d'échec ("si non conforme → consigner en réserve avec photo/preuve, noter la référence exigence, continuer si non bloquant")
   - La ligne du classeur de validation à renseigner (EXI-xxx, statut)
4. **Produire le guide** en un document léger : Markdown imprimable ou canvas consultable sur téléphone, une section par séquence, un espace pour les relevés.
5. **Après la réception** : reporter les statuts dans le classeur de validation et lister les réserves ouvertes avec photo/preuve et responsable. Fait quand **chaque ligne du jalon a un statut** et que chaque réserve a une preuve et un responsable.

## Règles

- Toute étape renvoie à une exigence EXI du CdC : pas d'étape sans référence de validation.
- Un échec d'étape ne bloque la suite que si l'étape est elle-même bloquante (sécurité, ou dépendance technique) : le branchement l'indique explicitement.
- Ne jamais inventer un seuil : le résultat attendu reprend le critère d'acceptation du CdC, ou renvoie à l'annexe.
- Le guide reste un document jetable de terrain : il ne remplace pas le PV officiel, il l'alimente.
