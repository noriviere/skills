# Structure type du cahier des charges machine

Adapter selon destinataire (fournisseur vs interne) et type de machine. Sections recommandées :

1. **Objet et domaine d'application** — périmètre couvert / non couvert, définitions
2. **Contexte projet** — acteurs, jalons contractuels, budget, délais
3. **Description du produit et de l'environnement** — gammes, dimensions, variabilité ; implantation, utilitaires disponibles (élec, air, fluide), conditions d'environnement
4. **Exigences fonctionnelles** — fonctions à remplir (EXI-xxx), modes de marche/arrêt, recettes, interfaces amont/aval, communication (PROFINET, Modbus...), données à produire
5. **Exigences de performance** — cadence, TRS, MTBF/MTTR, taux de rebut, consommation, temps de changement de format
6. **Exigences de maintenance et d'exploitation** — accessibilité, pièces d'usure, documentation attendue, formation, outillage
7. **Ergonomie et exploitation** — postes, HMI, efforts, nettoyage
8. **Sécurité et réglementaire** — analyse de risque attendue du fournisseur, protections, consignation, niveau PLr si défini ; **références normatives citées ici, une seule fois**
9. **Qualité et réception** — jalons de validation, FAT/SAT, critères de réception, pénalités/garanties si contractualisées
10. **Livraison et mise en service** — emballage, transport, montage, essais, DAQ
11. **Exigences documentaires** — plans, nomenclature, notice CE, DTR, schémas, code automate commenté
12. **Annexes** — contenu type, à adapter au projet :

- A1 : catalogue des produits ou références à traiter (dessins de définition, tolérances)
- A2 : tolérances d'entrée des matières et sous-ensembles
- A3 : plan d'implantation (emprise, raccordements)
- A4 : matrice de traçabilité exigences / jalons de validation (cf. classeur de validation)
- A5 : glossaire projet (issu du cadrage, mis à jour si des termes évoluent)
- A6 : registre des arbitrages (issu du cadrage, complété des arbitrages de rédaction)

## Gabarit d'une exigence

Source unique de la forme, lue par la rédaction, la consolidation et la mise en page.

```markdown
#### EXI-012 · Couple de serrage

Le poste serre chaque vis à 6 N·m ± 10 %.

- **FAT** (essai) : 30 vissages consécutifs dans la tolérance
- **SAT** (essai) : 30 vissages consécutifs dans la tolérance, opérateur du client
```

- Titre de niveau 4 : identifiant, ` · `, titre. Identifiant `EXI-<n>` pour un projet en une session, `EXI-<bloc>-<n>` pour un projet par blocs.
- Une ligne par jalon de la matrice : `- **<code du jalon>** (<méthode>) : <critère>`. Méthodes : essai, inspection, calcul, revue.
- Codes de jalon : `Offre` (réponse du fournisseur), `ET` (études), `FAB` (fabrication), `FAT`, `SAT` (et mise en service), `RD` (réception définitive). Adapter au contrat ; un jalon ajouté prend un code court, écrit de la même façon.
- Solution imposée assumée : le titre finit par ` *(choix assumé : <raison>)*`.

## Classeur de validation

Une feuille par jalon, nommée par son code. Colonnes : ID exigence | Exigence (réf. CdC) | Critère d'acceptation | Méthode de vérification | Statut | Commentaire | Date | Vérifié par. Statuts : À faire (à la création), Conforme, Réserve, Non conforme, N.A. Format `.xlsx` si la plateforme en produit, sinon CSV, à convertir avant `/mise-en-page`.

## Règle d'or des références normatives

Chapitre 8 (ou section "Références") contient la liste complète, chaque norme citée une fois avec sa version. Ailleurs dans le document : formulation en exigence pure ("la machine doit se consigner en toute sécurité depuis le pupitre") sans rappeler le numéro.