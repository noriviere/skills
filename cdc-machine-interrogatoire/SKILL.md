---
name: cdc-machine-interrogatoire
description: Chargé seulement par une phase cdc-machine déjà lancée - mécanique d'interrogatoire par arbre de décision (frontière, question + réponse recommandée, frontière vide). Appelé par cdc-machine-cadrage, cdc-machine-cartographe et cdc-machine-consolidation ; adaptation de grilling de Matt Pocock.
---

# CDC Machine : Interrogatoire (grilling)

Interroger le demandeur sans relâche jusqu'à une compréhension partagée. Le skill appelant fournit le **sujet** et les **domaines à couvrir** ; ce skill fournit la mécanique.

## Arbre de décision et frontière

Cartographier le sujet en **arbre de décision** : chaque décision ouvre celles qui en dépendent. La **frontière** est l'ensemble des décisions dont les prérequis sont réglés : les questions posables maintenant sans deviner une réponse pas encore entendue. Une question qui dépend d'une question encore ouverte attend un round ultérieur.

## Rounds

1. **Calculer la frontière.** Les faits nécessaires à une question se cherchent (règle « un fait se cherche » de `cdc-machine-regles-communes`) ; si la plateforme a des sous-agents, en lancer un à contexte vierge par recherche, sans bloquer : seules les questions en aval attendent.
2. **Poser toute la frontière en un round**, classée par impact décroissant. Si l'outil de questions à choix est limité (ex. 4 questions), y mettre les plus structurantes et lister les autres en texte dans le même message. Avant l'envoi, **balayer les domaines à couvrir** du skill appelant : chaque domaine porte une question du round, une décision déjà tranchée annoncée, ou un renvoi explicite. Le round part quand aucun domaine n'est muet.
3. **Format de chaque question** :

```
❓ **<identifiant> - <titre>** : <question, options concrètes chiffrées si possible>

➡️ <réponse recommandée>
```

   L'identifiant est celui de `cdc-machine-regles-communes` (`B3-CAD-Q12`), final dès ce message. Formuler pour que « oui » accepte la recommandation : l'arbitrage reste transparent et contestable, la réponse libre reste possible.
4. **Attendre les réponses**, copier le round dans son fichier de réponses (cf. `cdc-machine-regles-communes`), puis recalculer la frontière : chaque décision réglée débloque celles qui en dépendaient. Une décision réglée par une réponse à une autre question s'annonce en tête du round suivant (« tranché au passage : … »).

## Fin

Terminé quand la **frontière est vide** : chaque branche visitée, rien de tacitement supposé, chaque question dure sans réponse inscrite en point ouvert avec son impact ; un point ouvert sur une **valeur structurante** (cf. `cdc-machine-regles-communes`) est annoncé au demandeur avec son effet en aval : la revue restera NON APTE tant qu'il est ouvert. Reformuler alors la synthèse (« ai-je bien compris X ? ») et attendre la confirmation de compréhension partagée avant toute production. Une synthèse confirmée peut contenir des points ouverts : ils ne bloquent pas le livrable, qui les liste avec leur responsable.

## Interlocuteur absent

Si une personne clé (opérateur, production, maintenance) n'est pas interrogeable : générer un questionnaire Markdown à remplir en async ou en réunion. En-tête : objet, de / à, usage des réponses, contexte en un paragraphe. Puis une section par domaine, questions les plus importantes d'abord, une idée par question, options fermées et espace de commentaire. Le questionnaire rempli compte comme une réponse d'interrogatoire.
