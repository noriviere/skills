# Checklist de revue d'un cahier des charges machine

Source unique du standard de rédaction : la rédaction le lit avant d'écrire, le relecteur B l'applique ligne à ligne.

## Vérifiabilité
- [ ] Chaque exigence a un ID unique (EXI-xxx)
- [ ] Chaque exigence est chiffrée ou explicitement qualitative avec critère d'acceptation
- [ ] Chaque exigence a une méthode de vérification (essai, inspection, calcul, revue)
- [ ] Chaque valeur chiffrée validée en cadrage figure bien en exigence (EXI), pas seulement dans une section descriptive
- [ ] Chaque valeur chiffrée porte sa méthode de mesure, réalisable au jalon qui la vérifie (durée d'essai FAT, pas un million de cycles)
- [ ] Chaque valeur du brief est soit en EXI, soit en note « renvoi consolidation » (valeur de niveau machine) ; aucune perdue
- [ ] Tout critère renvoyant à une annexe : l'annexe existe ou un prérequis contractuel est posé
- [ ] Toute bande/fenêtre d'acceptation de contrôle est corrélée à une exigence fonctionnelle chiffrée, avec démonstration à un jalon
- [ ] Chaque durée chronométrée a un début et une fin ; chaque stock ou contenant a une capacité ; chaque issue de repli (« ou refuser ») est bornée par un taux
- [ ] Aucun "doit être adapté", "de qualité suffisante", "dans les règles de l'art" sans définition

## Cohérence interne
- [ ] Cadence / TRS / temps de cycle / nombre de postes cohérents entre eux
- [ ] Jalons, délais et durées de validation réalistes et non contradictoires
- [ ] Périmètre couvert / non couvert sans recouvrement
- [ ] Interfaces amont/aval compatibles avec la description produit
- [ ] Document fournisseur sans mention du process de rédaction (skills, rounds, numéros de question) ; la liste des valeurs à confirmer et les renvois consolidation sont attendus, seul le statut de rédaction (« projet à relire ») sort de la version envoyée
- [ ] Projet par blocs : chaque interface déclarée au découpage est une exigence du bloc
- [ ] Projet par blocs, **revue groupée seulement** (le relecteur B y reçoit B0) : aucune règle de B0 n'est recopiée ni reformulée dans un bloc ; une exigence de bloc qui complète une règle B0 cite son numéro

## Complétude (thèmes fréquemment oubliés)
- [ ] Nettoyage / hygiène (selon secteur)
- [ ] CEM et qualité de l'énergie (variateurs, mises à la terre)
- [ ] Consignation / énergies résiduelles / LOTO
- [ ] Bruit, éclairage, température du poste
- [ ] Accès maintenance et pièces d'usure
- [ ] Reprise des données (traçabilité, MES)
- [ ] Cybersécurité si la machine est connectée (réseau, accès distant, supports amovibles, mises à jour) : accès, protection des logiciels et données de sécurité, traces des interventions
- [ ] Moyens d'essai et outillage fournis par qui ?
- [ ] Formation, documentation et langues de livraison
- [ ] Sujets transverses : transport, manutention, montage sur site, rebuts générés

## Sécurité et réglementaire
- [ ] Analyse de risque exigée du fournisseur (méthode et livrable)
- [ ] Liste normative présente, citée une seule fois, versions en vigueur
- [ ] Niveau de sécurité requis défini (PLr ou équivalent) si applicable
- [ ] Arrêts d'urgence, modes de dépannage, accès en production normale traités

## Contractuel et traçabilité
- [ ] Chaque exigence reprise dans au moins un document de validation d'étape
- [ ] Chaque ligne de validation renvoie à un ID d'exigence du CdC et porte le critère vérifiable à son jalon
- [ ] Critères de réception FAT/SAT définis et démontrables
- [ ] Exigences provisoires ("à confirmer") listées, avec responsable et échéance
- [ ] Garanties, pénalités et limites de responsabilité si contractualisées

## Sur-spécification (coûts inutiles)
- [ ] Aucune solution imposée là où une exigence fonctionnelle suffit (sauf choix assumé)
- [ ] Aucune exigence invérifiable à un jalon raisonnable
