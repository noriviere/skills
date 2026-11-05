---
name: |
  cdc-machine-cartographe
description: |
  Load this skill when a machine project is too big or too undecided to go straight to cadrage, with many open decisions (make or buy, technology, layout, budget), or when the CdC must be split into functional blocks for a per-block workflow. Builds a shared map of decisions, splits the scope into blocks with declared interfaces, resolved one at a time until the way is clear.
---

# CDC Machine : Cartographe (avant le cadrage)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/cartographe`). Ne jamais démarrer de son propre chef.

## Rôle

Pour un projet machine trop gros ou trop indécis pour entrer directement en cadrage : cartographier le projet, trancher les décisions une à une, et **découper le CdC en blocs fonctionnels** qui seront traités par la boucle du workflow (`/workflow`), un bloc par session.

## Processus

1. **Cartographier en largeur d'abord** : lister toutes les décisions bloquantes (typiquement : make or buy, procédé/technologie, niveau d'automatisation, implantation, budget enveloppe, phasage), en balayant tout le périmètre avant de creuser un fil. Chaque décision est un ticket : intitulé, options connues, ce qu'elle bloque, qui peut trancher. La carte est un **index, pas un stock** : chaque décision tranchée vit à un seul endroit (registre des arbitrages du brief ou du CdC) ; la carte gist et renvoie.
2. **Marquer le brouillard et le hors périmètre** :
   - **Brouillard** : les décisions pressenties mais pas encore formulables (prérequis manquants). Le brouillard se liste, il ne se prédécoupe pas : ne pas inventer d'options tant qu'une décision ne peut pas être posée nettement.
   - **Hors périmètre** : ce que le projet ne couvrira pas, dit explicitement à l'utilisateur pour validation. Le hors périmètre déclaré protège le CdC des attentes implicites.
3. **Ordonner** : classer par impact descendant ; une décision qui en débloque plusieurs passe devant.
4. **Résoudre une à une** : pour chaque ticket, présenter les options et leurs conséquences (coût, risque, délai), interroger avec `ask_user_question` (avec réponse recommandée ❓ / ➡️ comme au cadrage), trancher. Chaque décision tranchée est inscrite au **registre des arbitrages** (format ADR aux 3 conditions : dur à inverser, surprenant sans contexte, vrai arbitrage). Un ticket est fermé quand sa décision est inscrite au registre.
5. **Découper en blocs fonctionnels** une fois les questions posées et tranchées :
   - Chaque bloc est un ensemble fonctionnel cohérent (ex. alimentation, poste d'assemblage, contrôle, évacuation, supervision)
   - Chaque bloc déclare ses **interfaces** : ce qu'il reçoit des autres et ce qu'il leur livre (flux produit, signaux, utilitaires, données)
   - Les chapitres **transversaux** (sécurité, réglementaire, documentation, jalons) ne sont pas découpables : ils appartiennent à chaque bloc ET à la consolidation finale
6. **Rappeler le filet de sécurité** : le découpage organise le travail, mais la structure de CdC classique (`structure-cdc.md` du skill rédaction) reste la référence vérifiée à chaque projet ; le découpage ne doit jamais faire perdre un chapitre.
7. **Terminer** : produire la carte finale (décisions tranchées + blocs + interfaces), qui sert d'entrée au `/cadrage` du premier bloc.

## Règles

- Ne jamais trancher seul : le cartographe structure et recommande, l'utilisateur décide (règle "jamais supposer").
- Une décision tranchée n'est rouverte que si une information nouvelle la contredit, avec validation explicite.
- Ne pas sur-découper : si un bloc tient en une demi-session de cadrage + rédaction, il est trop petit ; fusionner.
- Ne pas sous-découper : si un bloc exige plus qu'une session, le scinder.
- Toute interface entre blocs doit être déclarée dès le découpage : une interface découverte en rédaction est un défaut de cartographie.
