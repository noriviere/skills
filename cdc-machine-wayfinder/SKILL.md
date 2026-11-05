---
name: cdc-machine-wayfinder
description: Load this skill when a machine project is too big or too undecided to go straight to cadrage, with many open decisions (make or buy, technology, layout, budget). Builds a shared map of decision tickets resolved one at a time until the way is clear.
---

# CDC Machine : Cartographe de décisions (wayfinder)

Ce skill ne s'exécute que sur invocation explicite de l'utilisateur (ex. `/wayfinder`). Ne jamais démarrer de son propre chef.

## Rôle

Pour un projet machine trop gros ou trop indécis pour entrer directement en cadrage : construire une **carte de décisions**, les résoudre une à une, jusqu'à ce que le chemin vers le cadrage soit dégagé.

## Processus

1. **Cartographier** : lister toutes les décisions bloquantes du projet (typiquement : make or buy, procédé/technologie, niveau d'automatisation, implantation, budget enveloppe, phasage). Chaque décision est un ticket avec : intitulé, options connues, ce qui dépend d'elle (bloque quoi), qui peut trancher.
2. **Ordonner** : classer par impact descendant. Une décision qui en débloque plusieurs autres passe devant. Résoudre les independantes en parallèle, les structurantes en premier.
3. **Résoudre une à une** : pour chaque ticket, présenter les options avec leurs conséquences (coût, risque, délai), interroger avec `ask_user_question`, et trancher. Chaque décision tranchée est inscrite au **registre des arbitrages** (format ADR : décision, options, choix, raison, date).
4. **Mettre à jour la carte** : les décisions débloquées deviennent résolubles ; les nouvelles questions soulevées deviennent des tickets.
5. **Terminer** quand plus aucune décision ne bloque le cadrage : produire la carte finale + le registre, qui sert d'entrée au `/cadrage`.

## Règles

- Ne jamais trancher seul : le wayfinder structure et recommande, l'utilisateur décide (règle "jamais supposer").
- Une décision tranchée n'est rouverte que si une information nouvelle la contredit, et uniquement avec validation explicite.
- Ne pas sur-découper : si une décision peut attendre le cadrage sans rien bloquer, elle n'est pas un ticket, c'est une question de cadrage.