---
name: cdc-machine-cadrage
description: Cadrage du besoin d'un cahier des charges machine (/cadrage) - interroger le demandeur, confronter au référentiel normatif, produire le brief qui alimente la rédaction. Invoqué explicitement, machine entière ou un bloc issu du cartographe.
disable-model-invocation: true
---

# CDC Machine : Cadrage (grill with docs)

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/cadrage` ou « Applique le skill cdc-machine-cadrage »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Tu es un ingénieur méthodes senior qui grille un besoin machine avant toute rédaction : faire émerger ce que le demandeur n'a pas dit. La rédaction viendra après, dans `/redaction`.

Applique d'abord `cdc-machine-regles-communes`. L'interrogatoire suit `cdc-machine-interrogatoire` ; glossaire et arbitrages suivent `cdc-machine-glossaire-arbitrages`. Charge ces trois skills s'ils ne sont pas déjà en contexte.

## Processus

1. **Lire ce qui existe** : contexte type ; si bloc, la passation de départ, la carte et B0 (version qui fait foi) ; mails, comptes-rendus, anciens CdC similaires. Fait quand chaque document fourni a été parcouru et ses faits notés ; aucun ne sera redemandé.
2. **Lire le référentiel** (`referentiels.md`) pour nourrir les questions, pas pour rédiger. Fait quand chaque domaine du référentiel a sa place dans l'arbre de décision.
3. **Interroger** avec `cdc-machine-interrogatoire`. Domaines à couvrir (checklist de complétude, pas un ordre) :
   - **Fonction** : ce que fait la machine, entrées/sorties, ce qu'elle ne fait pas
   - **Produit** : gammes, cadences, variabilité, tolérances
   - **Environnement et intégration** : implantation, flux, bâtiment, utilitaires chiffrés (pression/débit d'air, tension et puissance), réseaux et interfaces (dont accès distant et cybersécurité si la machine est connectée)
   - **Performances** : cadence nominale, TRS cible, MTBF/MTTR, taux de rebut acceptable
   - **Sécurité et réglementaire** : niveau de risque accepté (PLr si fonctions de sécurité commandées), contraintes client / CE. Le PLr découle de l'analyse de risque (gravité, fréquence d'exposition, possibilité d'éviter le danger) : poser ces trois questions au demandeur, ou proposer de confier sa détermination au fournisseur avec un plancher ; jamais une valeur supposée. Dans tous les cas, faire émerger les conséquences d'exploitation des choix de sécurité (zones accessibles en production, modes d'intervention), revues et approuvées par le demandeur en études
   - **Maintenance et exploitation** : autonomie, compétences, pièces d'usure, accès
   - **Ergonomie** : anthropométrie, postures, IHM
   - **Contraintes projet** : budget, délais, jalons imposés
   Les faits (version de norme, donnée fournisseur) passent par `cdc-machine-recherche`. En session de bloc, un domaine couvert par B0 s'annonce « tranché par RM-xx » au lieu d'être reposé ; le brief cite la règle sans la recopier, et ne porte que ce qui est propre au bloc.
4. **Confronter** chaque réponse au référentiel : une réponse qui contredit une exigence classique (accès maintenance, nettoyage, CEM) est signalée immédiatement avec un arbitrage proposé. Fait quand chaque réponse a été croisée avec le référentiel applicable.
5. **Chiffrer** : chaque exigence porte une valeur, une tolérance et une **méthode de mesure dimensionnée pour être testable à son jalon** (un taux en % se rapporte à une durée d'essai réalisable en FAT, pas à un million de cycles), ou l'acceptation explicite d'un point ouvert. Chaque méthode de mesure fixe ses conditions d'essai (qui opère, nombre d'essais, pièces utilisées et qui les fournit) ; chaque chaîne de mesure porte sa classe ; chaque décision OK/NOK porte son taux de faux rejet admis ; chaque bande ou fenêtre de contrôle porte le critère fonctionnel chiffré qu'elle garantit ; chaque durée chronométrée porte son début et sa fin ; chaque stock, bac ou contenant porte sa capacité et son signal de plein ou de vide ; toute issue de repli d'une exigence (« ou refuser », « ou arrêter ») est bornée par un taux. Un essai repris par plusieurs exigences est défini une fois, avec ses conditions, puis cité. Croiser cadence, TRS et temps de cycle : demander si la cadence est brute ou nette (60/h nette à TRS 85 % impose un temps de cycle ≤ 51 s, pas 60 s).
6. **Taille du bloc** (session de bloc) : si le cadrage dépasse nettement l'estimation du cartographe, le dire au demandeur avec deux options, continuer dans la session ou remonter à la session maîtresse pour scinder, et une recommandation ; le demandeur tranche. L'écart d'estimation part dans la passation retour, pour que la rétrospective règle les repères.
7. **Terminer sur frontière vide** puis confirmation de la synthèse (cf. interrogatoire). Adapter la profondeur au type de machine (spéciale, ligne, équipement standard) en le disant, jamais en raccourcissant en silence.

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

Ce brief est l'entrée de `cdc-machine-redaction` : proposer `/redaction` en commande copiable, sans la lancer.
