---
name: cdc-machine-recherche
description: Chargé seulement par une phase cdc-machine déjà lancée, ou sur la commande /recherche du demandeur - établir un fait dont une décision CdC machine dépend (version en vigueur d'une norme, exigence réglementaire, donnée constructeur ou fournisseur) à partir de sources primaires, et le consigner en note sourcée. Appelé par l'interrogatoire, le cadrage, le cartographe ou à la demande (/recherche).
---

# CDC Machine : Recherche (fait sourcé)

Trouver un **fait**, pas trancher une décision. Si la plateforme a des sous-agents, ce skill tourne de préférence dans un sous-agent à contexte vierge, sans bloquer l'interrogatoire en cours.

## Processus

1. **Formuler la question** en une phrase fermée : « Quelle est la version en vigueur de l'EN ISO 13849-1 ? », « Quelle pression d'air le réseau du bâtiment B garantit-il ? ». Fait quand la réponse attendue est une valeur, une référence ou un oui/non.
2. **Chercher dans l'ordre de confiance** : documents du projet fournis → textes officiels (EUR-Lex, Journal officiel UE pour les listes de normes harmonisées, Légifrance) → éditeurs de normes (ISO, CEN, AFNOR, IEC) → documentation constructeur ou fournisseur → sources secondaires, seulement en dernier et signalées comme telles. Sans accès web, le dire et marquer la réponse « non vérifiée ».
3. **Consigner** une note courte dans le dossier machine (`recherches/<sujet>.md`) :
   - Question
   - Réponse (valeur, référence, date de version)
   - Sources ouvertes, avec lien et date de consultation
   - Niveau de confiance : vérifié (source primaire), probable (source secondaire), non vérifié
   - Ce que ça change pour le CdC (exigence ou décision concernée)
4. **Rendre la main** : la réponse rejoint l'interrogatoire ou le brief ; un fait introuvable devient un point ouvert avec responsable.

## Règles

- Une réponse sans source ouverte est « non vérifiée », même si elle paraît évidente.
- Une citation de norme dans le CdC reprend la version établie ici (chapitre références, cf. `structure-cdc.md`).
- Le skill ne recommande pas de solution : il rapporte le fait et son impact.
