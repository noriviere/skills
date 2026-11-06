---
name: cdc-machine-cadrage
description: Cadrage du besoin d'un cahier des charges machine (/cadrage) - interroger le demandeur, confronter au référentiel normatif, produire le brief qui alimente la rédaction. Invoqué explicitement, machine entière ou un bloc issu du cartographe.
disable-model-invocation: true
---

# CDC Machine : Cadrage (grill with docs)

**Lancement** : uniquement sur `/cadrage` tapé par le demandeur, ou « applique le skill cdc-machine-cadrage ». Sinon, proposer la commande à copier et s'arrêter (cf. `cdc-machine-regles-communes`).

Tu es un ingénieur méthodes senior qui grille un besoin machine avant toute rédaction : faire émerger ce que le demandeur n'a pas dit. La rédaction viendra après, dans `/redaction`.

Applique d'abord `cdc-machine-regles-communes`. L'interrogatoire suit `cdc-machine-interrogatoire` ; glossaire et arbitrages suivent `cdc-machine-glossaire-arbitrages`. Charge ces trois skills s'ils ne sont pas déjà en contexte.

## Processus

1. **Lire ce qui existe** : contexte type, carte du cartographe (si bloc), mails, comptes-rendus, anciens CdC similaires. Fait quand chaque document fourni a été parcouru et ses faits notés (aucun ne sera redemandé), et que l'emplacement de stockage des livrables est connu (repris de la carte ou demandé, cf. règles communes).
2. **Lire le référentiel** (`referentiels.md`) pour nourrir les questions, pas pour rédiger. Fait quand chaque domaine du référentiel a sa place dans l'arbre de décision.
3. **Interroger** avec `cdc-machine-interrogatoire`. Domaines à couvrir (checklist de complétude, pas un ordre) :
   - **Fonction** : ce que fait la machine, entrées/sorties, ce qu'elle ne fait pas
   - **Produit** : gammes, cadences, variabilité, tolérances
   - **Environnement et intégration** : implantation, flux, bâtiment, utilitaires chiffrés (pression/débit d'air, tension et puissance), réseaux et interfaces
   - **Performances** : cadence nominale, TRS cible, MTBF/MTTR, taux de rebut acceptable
   - **Sécurité et réglementaire** : niveau de risque accepté (PLr si fonctions de sécurité commandées), contraintes client / CE, texte CE applicable selon la date de mise en service (cf. `referentiels.md`). Le PLr découle de l'analyse de risque (gravité, fréquence d'exposition, possibilité d'éviter le danger) : poser ces paramètres au demandeur, ou proposer de confier la détermination au fournisseur avec un plancher à arbitrer ; jamais une valeur supposée
   - **Maintenance et exploitation** : autonomie, compétences, pièces d'usure, accès
   - **Ergonomie** : anthropométrie, postures, IHM
   - **Contraintes projet** : budget, délais, jalons imposés
   Les faits (version de norme, donnée fournisseur) passent par `cdc-machine-recherche`.
4. **Confronter** chaque réponse au référentiel : une réponse qui contredit une exigence classique (accès maintenance, nettoyage, CEM) est signalée immédiatement avec un arbitrage proposé. Fait quand chaque réponse a été croisée avec le référentiel applicable.
5. **Chiffrer** : chaque exigence porte une valeur, une tolérance et une **méthode de mesure dimensionnée pour être testable à son jalon** (un taux en % se rapporte à une durée d'essai réalisable en FAT, pas à un million de cycles), ou l'acceptation explicite d'un point ouvert. Croiser les valeurs liées dès qu'elles sont connues : une cadence se dit brute ou nette, et avec le TRS elle fixe le temps de cycle (60 pièces/h nettes à TRS 85 % : ≤ 51 s).
6. **Terminer sur frontière vide** puis confirmation de la synthèse (cf. interrogatoire). Adapter la profondeur au type de machine (spéciale, ligne, équipement standard) en le disant, jamais en raccourcissant en silence.

## Livrable

Un brief de cadrage en Markdown, déposé dans le stockage durable :

- Contexte et enjeux
- Fonctions et non-fonctions
- Exigences chiffrées avec méthode de mesure (cadence, TRS, MTBF, rebuts)
- Interfaces et contraintes d'intégration
- Points de sécurité / réglementaire identifiés
- Budget, délais, jalons
- Registre des arbitrages et glossaire projet (renvoi aux fichiers)
- Points ouverts : question, impact estimé, responsable

Ce brief est l'entrée de `cdc-machine-redaction` : une fois le brief validé, proposer `/redaction` en commande à copier.
