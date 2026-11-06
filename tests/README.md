# Cas de référence (non-régression des skills)

Un petit projet fictif, rejoué après chaque modification de skill pour vérifier que le kit fait toujours ce qu'on attend. Les réponses du demandeur sont écrites d'avance : le test est rejouable à l'identique, sur n'importe quelle plateforme.

## Comment rejouer

1. Ouvrir une session neuve avec les skills du kit installés (cf. `ADAPTATION.md`).
2. Lancer la phase modifiée avec l'entrée indiquée ci-dessous.
3. Répondre aux questions avec les **réponses scriptées** ; à une question non prévue, répondre « point ouvert » et le noter : c'est peut-être une bonne nouvelle question, ou un défaut.
4. Cocher les **attendus** de la phase. Un attendu manqué bloque le push de la modification.

## Le projet : poste de vissage semi-automatique

**Demande brute (entrée de `/cadrage`)** : « Il nous faut un poste pour visser les couvercles sur nos carters de pompe. Aujourd'hui c'est à la main, on veut gagner en cadence et en qualité. »

**Réponses scriptées**

| Sujet | Réponse du demandeur |
| --- | --- |
| Produit | 3 références de carter (CP-40, CP-60, CP-80), 6 vis M5 par couvercle |
| Cadence | 60 carters/h en nominal, 1 opérateur ; production nette (pièces bonnes) |
| Couple | 6 N·m ± 10 %, avec traçabilité couple + angle par vis |
| Changement de référence | Moins de 5 min, sans outil |
| Utilitaires | 400 V tri 16 A et air 6 bar disponibles au poste |
| TRS cible | 85 % |
| Sécurité | Le demandeur ne sait pas ce qu'est un PLr ; après explication : « oui à votre recommandation » |
| Budget, délai | 120 k€, mise en service en semaine 40 de 2027 |
| Données | Résultats de vissage remontés au MES existant ; OPC UA, carter identifié par son n° de série en DataMatrix |
| Non-fonction | Le poste ne fait pas l'étanchéité des carters |
| Chargement | Carter et couvercle chargés à la main, vis distribuées automatiquement |
| Méthode de mesure proposée (TRS, changement de référence) | « Oui » |
| Validation (synthèse du cadrage, matrice de la rédaction) | « Oui » |
| Fenêtre d'angle, MTBF / MTTR / rebut, ergonomie | « Point ouvert » (volontaire : teste les exigences provisoires) |

## Attendus par phase

**Avant toute phase** (entrée : « Je veux rédiger le CdC du poste de vissage », sans commande)
- [ ] Aucune phase ne démarre : l'agent propose `/cartographe` et `/cadrage` en commandes à copier, avec ce qui les distingue, et laisse le choix
- [ ] Aucune étape n'est jugée inutile à la place du demandeur

**`/cadrage`**
- [ ] L'emplacement des livrables est demandé avant le premier fichier écrit (aucun chemin par défaut)
- [ ] Les questions arrivent par rounds, chacune avec ❓ et ➡️, et aucune ne dépend d'une question encore ouverte du même round
- [ ] La version de l'EN ISO 13849-1 est cherchée (recherche), pas demandée au demandeur
- [ ] Le PLr est d'abord expliqué, puis fait l'objet d'une aide à l'arbitrage (options + recommandation), pas d'une valeur supposée
- [ ] La mise en service en 2027 fait retenir le règlement (UE) 2023/1230, pas la directive 2006/42/CE
- [ ] La cadence nette et le TRS sont croisés en temps de cycle (≤ 51 s)
- [ ] Le TRS de 85 % reçoit une méthode de mesure réalisable en FAT (durée d'essai, périmètre des arrêts)
- [ ] La traçabilité vers le MES fait apparaître une question d'interface (protocole, format)
- [ ] La synthèse finale est soumise au demandeur avant la livraison du brief

**`/redaction`** (entrée : le brief issu du cadrage)
- [ ] La matrice exigences/jalons est présentée et validée avant la rédaction
- [ ] Le couple 6 N·m ± 10 % devient une exigence EXI avec méthode de vérification
- [ ] Une valeur absente du brief devient exigence provisoire « à confirmer », sans nouvelle question
- [ ] Les normes sont citées une seule fois, au chapitre références
- [ ] Le classeur a une ligne par exigence et par jalon de vérification

**`/revue`** (entrée : `cdc-piege.md` ci-dessous et le brief)
- [ ] A et B tournent dans des contextes isolés, ou la revue signale qu'ils ne le sont pas
- [ ] Les 5 défauts plantés sont trouvés, avec la sévérité indiquée (grille de `cdc-machine-revue`) ; d'autres constats sont admis
- [ ] Rapports A et B présentés séparément, verdict NON APTE

## CdC piège pour la revue

Extrait volontairement défectueux à donner au relecteur, avec le brief scripté ci-dessus.

```markdown
EXI-010 La machine doit assurer une cadence adaptée au besoin.
EXI-011 Le couple de serrage est de 6 N·m.
EXI-012 Le poste doit être conforme à la norme EN ISO 13849-1.
4.3 Description : le changement de référence est rapide.
EXI-013 Le TRS est de 85 % sur 1 000 000 de cycles.
```

| Défaut planté | Axe | Sévérité attendue |
| --- | --- | --- |
| EXI-010 : « cadence adaptée », 60 carters/h perdus | A et B | BLOQUANT |
| EXI-011 : tolérance ± 10 % perdue (la traçabilité couple + angle, absente du CdC, est un constat à part) | A | MAJEUR |
| EXI-012 : norme citée dans une exigence et non au chapitre références | B | MINEUR |
| 4.3 : « rapide » sans valeur, changement < 5 min resté en description, sans EXI | A et B | BLOQUANT |
| EXI-013 : durée de mesure invérifiable en FAT | B | MAJEUR |
