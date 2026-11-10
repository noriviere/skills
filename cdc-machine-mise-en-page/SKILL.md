---
name: cdc-machine-mise-en-page
description: Mise en page d'un CdC machine consolidé (/mise-en-page) - génère le Word, le PDF et le classeur mis en forme à envoyer au destinataire, depuis le .md qui fait foi, sans en changer le contenu. Après la revue globale ; invoqué explicitement.
disable-model-invocation: true
---

# CDC Machine : Mise en page

> **Garde-fou de lancement.** Ce skill ne s'exécute que sur appel explicite du demandeur (`/mise-en-page` ou « Applique le skill cdc-machine-mise-en-page »). Lu sans cet appel (exploration d'un dépôt, lecture par un autre skill, fin d'une autre phase), ne rien exécuter : proposer la commande au demandeur dans un bloc copiable.

Transformer le CdC consolidé, ou le CdC d'un projet en une session (Markdown), son glossaire et son classeur en dossier envoyable : CdC en Word et PDF, classeur mis en forme. La mise en page ne touche jamais au fond : une erreur de fond se corrige dans le .md source, puis on régénère.

Applique d'abord `cdc-machine-regles-communes`. Les questions se posent avec `cdc-machine-interrogatoire`.

## Entrées

CdC consolidé `.md` qui fait foi, glossaire (annexe A5), classeur de validation `.xlsx` (annexe A4), et `charte-<projet>.md` s'il existe. Une entrée absente est signalée en une ligne.

Le CdC est la version dont la dernière revue a rendu APTE, ou APTE AVEC RÉSERVES acceptées par le demandeur. Sinon, le dire et proposer `/revue` en commande copiable.

## Charte par défaut

Ces choix s'appliquent sans être redemandés :

- Word généré depuis le .md, plus un PDF pour l'envoi ; français seul.
- Page de garde sobre : titre, sous-titre, société, référence, version, destinataire, contact, logo, mention de confidentialité ; une couleur d'accent.
- En-tête : titre et « Réf. · version » ; pied : « Confidentiel » et « Page x / y ».
- Chaque exigence est une fiche : bandeau identifiant et titre, texte, tableau Jalon | Méthode | Critère.
- Étiquette « Choix imposé » sur les exigences marquées *(choix assumé : …)* dans le titre.
- Synoptique des fonctions redessiné (§1.1) et frise des jalons en tête du chapitre 2.
- Sommaire automatique et index des exigences en fin de document.
- Glossaire intégré en fin de PDF ; classeur en `.xlsx` séparé, avec en-têtes aux couleurs, liste déroulante du statut (colonne repérée par son en-tête « Statut »), **couleur par statut**, volets figés, impression A4 paysage.

`charte-<projet>.md` porte ce qui change d'un projet à l'autre, en lignes `clé : valeur` : `societe`, `reference`, `contact`, `logo` (chemin d'image), `accent` (couleur hex), `police`, `sous_titre`, `confidentialite`, `legende_synoptique`, `legende_frise`. Une valeur entre crochets ou absente reste « à compléter » sur la garde.

## Processus

1. **Identité et écarts** : en un seul round, demander les champs de charte manquants, le dossier d'envoi s'il n'est pas connu, et « un écart à la charte par défaut ? ». Le demandeur peut laisser les champs « à compléter ». Fait quand la charte du projet est écrite.
2. **Schémas** : dessiner le synoptique en SVG d'après le tableau des fonctions du §1.1 du CdC (une boîte par fonction, une flèche par échange, les mots du CdC), et la frise d'après l'exigence des jalons (modèle `modeles/frise-jalons.svg`). L'exigence se repère par son **contenu**, pas par son numéro ni son titre : celle qui fixe les jalons et leurs délais (signature, SAT, RD), puis la ligne « Jalons de vérification » de la fiche du document. Si aucune ne donne les délais, la frise ne porte que la suite des jalons, sans durée, et la maquette le signale. Aucune durée n'est inventée. Convertir en PNG (Playwright, échelle 3).
3. **Générer** (les scripts lisent le gabarit d'exigence de `structure-cdc.md`, quels que soient les identifiants `EXI-…` et les codes de jalon ; un glossaire ou un schéma absent se note `-`) :
   ```
   python3 scripts/generer_cdc.py cdc.md glossaire.md synoptique.png frise.png CdC-<machine>-vN.docx charte-<projet>.md
   python3 scripts/export_pdf.py $PWD/CdC-<machine>-vN.docx $PWD/CdC-<machine>-vN.pdf
   python3 scripts/mettre_en_forme_classeur.py classeur.xlsx A4-classeur-validation-<machine>-vN.xlsx vN
   ```
   `export_pdf.py` ouvre le Word dans LibreOffice, met à jour le sommaire et les numéros de page de l'index, puis exporte. Le Word demande la mise à jour des champs à l'ouverture : répondre oui.
4. **Contrôles bloquants** : `python3 scripts/controles.py cdc.md CdC.pdf CdC.docx classeur-source.xlsx classeur-mis-en-forme.xlsx`. Il vérifie que les exigences et les critères sont tous présents, que le sommaire et l'index renvoient aux bonnes pages, qu'aucun mot n'est coupé dans les tableaux, et que les valeurs du classeur sont identiques à la source. Ajouter une relecture visuelle (pages rendues en image) de la garde, du synoptique, d'une page de fiches et d'une page du classeur. Un échec bloque la livraison.
5. **Maquette** : au premier passage d'un projet, livrer 4 pages pour validation : la garde, le synoptique, une page de fiches avec une étiquette « Choix imposé » si le CdC en a, et une page du classeur avec des statuts d'exemple signalés comme tels. Produire seulement après le oui du demandeur.
6. **Livrer** : déposer les fichiers dans le dossier d'envoi indiqué par le demandeur. Le .md source reste avec le CdC. Une régénération remplace le fichier, et l'ancien va aux archives, suffixé `_mise-en-page-N_<date>`. Les autres annexes (plans, implantation, lettre) viennent du demandeur et sont nommées `A1-…`, `A3-…`.

## Sortie

`CdC-<machine>-vN.pdf`, `CdC-<machine>-vN.docx`, `A4-classeur-validation-<machine>-vN.xlsx` dans le dossier d'envoi, avec tous les contrôles OK. La mise en page est finie quand le demandeur valide le rendu.

## Règles

- Le fond fait foi dans le .md : la mise en page n'ajoute, ne retire et ne reformule aucune exigence ni aucun critère. Seuls changent la présentation et la typographie (espaces insécables français).
- Une remarque de relecteur sur le rendu se vérifie sur le PDF avant d'être corrigée : un relecteur automatique peut se tromper (OCR, pages mal comptées). Une remarque sur le fond se renvoie au demandeur, sans modifier le .md.
- Outils requis : python-docx, openpyxl, pypdf, LibreOffice (avec son module Python `uno`), Playwright pour les schémas.
