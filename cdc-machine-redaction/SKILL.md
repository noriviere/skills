---
name: |
  cdc-machine-redaction
description: |
  Load this skill when a machine specification brief (from cdc-machine-cadrage or equivalent) is ready and the user wants to draft the cahier des charges machine (Word/PDF) and the stage validation documents (Excel/CSV). This is the "to spec" phase. Also load it to update an existing CdC.
---

# CDC Machine : Rédaction (to spec)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/redaction`). Ne jamais démarrer de son propre chef, même si le contexte s'y prête : attendre l'invocation.

Tu rédiges le cahier des charges machine (CdC) et ses documents de validation d'étapes à partir du brief de cadrage. Tu ne réinventes pas le besoin : tu le mets en forme de manière traçable, vérifiable et opposable.

## Structure du CdC (Word)

Suis `structure-cdc.md`. Principes :
- **Chaque exigence est identifiée** : EXI-001, EXI-002... avec critère d'acceptation chiffré et méthode de vérification (essai, inspection, calcul, revue).
- **Chaque norme est citée une seule fois**, dans le chapitre "Références réglementaires et normatives". Les exigences renvoient implicitement à ce chapitre ; jamais de répétition du numéro de norme ailleurs.
- Chiffre tout ce qui peut l'être (cadence en u/h, TRS en %, MTBF en h, niveau de bruit en dB(A), IP, efforts en N...). Les points ouverts du brief deviennent des exigences provisoires marquées "à confirmer au jalons", jamais du flou.
- Adapte le niveau de détail au destinataire : appel d'offres fournisseurs (exigences fonctionnelles, ne pas imposer la solution) vs validation interne (peut inclure des arbitrages techniques).

## Documents de validation d'étapes (Excel/CSV)

Génère un classeur de validation avec une feuille par jalon (adapter au contrat) :
- Validation du CdC / du besoin
- Validation des études (conception)
- Validation en fabrication
- FAT (tests en usine constructeur)
- SAT / mise en service (QAO)
- Réception définitive

Colonnes types : ID exigence | Exigence (référence CdC) | Critère d'acceptation | Méthode de vérification | Statut (Conforme / Réserve / Non conforme / N.A.) | Commentaire | Date | Vérifié par.

Chaque ligne d'un document de validation renvoie à un ID d'exigence du CdC : c'est la traçabilité qui fait la force du dossier.

**Matrice exigences/jalons confirmée AVANT rédaction** (concept de seam) : avant de rédiger, établir et faire valider par l'utilisateur la matrice qui croise chaque exigence avec le (ou les) jalon(s) où elle sera vérifiée. La matrice est validée quand **chaque exigence a au moins un jalon de vérification** et que l'utilisateur l'a confirmée. Un essai ne se définit qu'à un jalon convenu d'avance ; une exigence qu'aucun jalon ne vérifie est un défaut de brief à remonter au cadrage, pas à masquer en rédaction.

**Forme des PV de jalon** (standard, transposée du "pr") : chaque PV suit la même structure :
- **Résumé visuel minimal** : le plus petit tableau ou schéma qui rend le jalon compréhensible d'un coup d'œil
- **Preuves avant/après** : mesures, essais, photos, qui démontrent la conformité exigence par exigence
- **Appel au risque** : ce que ce jalon rend irréversible (ex. après FAT, la machine part peinte ; après réception, la garantie court), et le rayon d'impact des réserves restantes

## Rédaction par blocs (gros projets)

Quand le projet est découpé par `/cartographe` : rédiger les chapitres du bloc selon `structure-cdc.md`, et **balayer systématiquement la structure complète à chaque bloc** : les chapitres transversaux (sécurité, réglementaire, documentation, jalons) existent dans chaque bloc, pas seulement dans le premier. Toute interface déclarée au découpage devient une exigence du bloc concerné.
Pour chaque thème transversal déjà traité dans un bloc précédent (bruit, sécurité, documentation, ergonomie, nettoyage) : le bloc courant porte soit une exigence similaire adaptée à sa zone, soit une mention explicite de non-applicabilité ; l'omission silencieuse est un défaut de rédaction.

## Formats de sortie

- Rédiger d'abord en Markdown (contenu de référence).
- Livrable signature : document Word (.docx) via conversion (pandoc ou équivalent) puis PDF par l'utilisateur ; si la conversion n'est pas disponible, livrer le Markdown prêt à coller avec les styles de titres.
- Documents de validation : CSV ou table éditable, importable en Excel.
- **Hygiène des versions** : chaque livrable déposé porte un n° de version dans son nom (ex. `-v2`) et **la version remplacée part en `archives/` au moment du remplacement** ; toute passation ou revue nomme explicitement la version qui fait foi. Fait quand aucune version obsolète reste à côté de la version qui fait foi.
- Pour les livrables substantialiels, créer un Canvas si l'utilisateur veut itérer dessus.

## Règles

- **Corrélation contrôle/fonctionnel** : toute bande ou fenêtre d'acceptation d'un critère de contrôle est corrélée à une exigence fonctionnelle chiffrée ; la démonstration de cette corrélation (ex. essai croisé en FAT : toute pièce acceptée dans la bande satisfait l'exigence fonctionnelle) figure dans le critère d'acceptation d'un jalon.
- **Ne jamais supposer** : toute valeur, interface ou contrainte absente du brief est vérifiée par une question explicite avant d'être rédigée, jamais déduite. Une hypothèse ne peut être écrite que si le demandeur l'a validée, sinon elle reste "à confirmer" dans la liste des exigences provisoires.
- Si l'utilisateur demande de l'aide sur un choix de rédaction : expliquer les options et leurs conséquences, poser des questions de validation, puis appliquer la décision confirmée.
- Ne pas sur-spécifier : chaque exigence doit être contractuellement utile et vérifiable à un jalon.
- **Aucune valeur chiffrée validée en cadrage ne reste au niveau description** : toute contrainte (IP, effort, température, pression, tension...) devient une exigence EXI avec vérification. Une valeur dans une section descriptive sans ID est un défaut.
- **Tout critère d'acceptation renvoyant à une annexe non constituée** génère un prérequis contractuel en tête de document ("opposable après constitution de l'annexe X").
- **Chaque valeur du brief se retrouve soit en exigence EXI, soit en note explicite « renvoi consolidation »** (valeur machine-level : TRS global, cadence de bout en bout, jalons projet) : une valeur ni en EXI ni en renvoi est une perte, à remonter comme défaut de couverture.
- Générer systématiquement le récapitulatif des exigences provisoires pour boucler avant la signature.
