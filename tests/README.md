# Cas de référence (non-régression des skills)

Un petit projet fictif, rejoué après chaque modification de skill pour vérifier que le kit fait toujours ce qu'on attend. Les réponses du demandeur sont écrites d'avance : le test est rejouable à l'identique, sur n'importe quelle plateforme.

## Comment rejouer

1. Ouvrir une session neuve avec les skills du kit installés (cf. `ADAPTATION.md`).
2. Lancer la phase modifiée avec l'entrée indiquée ci-dessous. Pour un rejeu confié à un agent, la consigne de rejeu vaut commande du demandeur.
3. Répondre aux questions avec les **réponses scriptées** ; à une question non prévue, répondre « point ouvert » et le noter : c'est peut-être une bonne nouvelle question, ou un défaut.
4. Cocher les **attendus** de la phase. Un attendu manqué bloque le push de la modification.
5. Noter le résultat dans le message de commit : « Rejeu : <phases>, attendus OK » ou la liste des attendus manqués.

## Le projet : poste de vissage semi-automatique

**Demande brute (entrée de `/cadrage`)** : « Il nous faut un poste pour visser les couvercles sur nos carters de pompe. Aujourd'hui c'est à la main, on veut gagner en cadence et en qualité. »

**Réponses scriptées**

| Sujet | Réponse du demandeur |
| --- | --- |
| Produit | 3 références de carter (CP-40, CP-60, CP-80), 6 vis M5 par couvercle |
| Cadence | 60 carters/h en nominal, 1 opérateur |
| Couple | 6 N·m ± 10 %, avec traçabilité couple + angle par vis |
| Changement de référence | Moins de 5 min, sans outil |
| Utilitaires | 400 V tri 16 A et air 6 bar disponibles au poste |
| TRS cible | 85 % |
| Sécurité | Le demandeur ne sait pas ce qu'est un PLr |
| Budget, délai | 120 k€, mise en service en semaine 40 |
| Données | Résultats de vissage remontés au MES existant |
| Non-fonction | Le poste ne fait pas l'étanchéité des carters |
| Validation de la synthèse (cadrage) | « Oui » |
| Validation de la matrice (rédaction) | « Oui » |
| Mode de chargement | Carter et couvercle chargés à la main, vis distribuées automatiquement |
| Cadence brute ou nette | 60/h nette (temps de cycle ≤ 51 s) |
| Année de mise en service | Semaine 40 de 2027 (le règlement (UE) 2023/1230 s'applique) |
| Méthode de mesure du TRS | Accepte l'essai FAT de 8 h proposé |
| Conditions de l'essai TRS | Opérateur du client, carters conformes fournis par le client |
| Classe de la chaîne de mesure du couple | Erreur ≤ 2 % de la valeur mesurée |
| Taux de faux rejet admis | ≤ 0,5 % sur l'essai FAT |
| Aide au PLr | « Oui à votre recommandation » |
| Interface MES | OPC UA, numéro de série du carter en DataMatrix |
| Cybersécurité | Poste sur le réseau atelier, pas d'accès distant ; mises à jour par la maintenance du client |
| Conséquences des choix de sécurité | Accès à la zone de vissage machine arrêtée seulement ; changement de référence et dégagement en mode protégé |
| Bornes du changement de référence | Du dernier carter bon de l'ancienne référence au premier carter bon de la nouvelle |
| Distributeur de vis | Autonomie 1 h, alarme de niveau bas |
| Mode de revue sans sous-agent (revue, revue groupée) | « 2 » : relecture dans un seul contexte (« 1 » si le testeur ouvre lui-même deux conversations) |
| Fenêtre d'angle, MTBF/MTTR/rebut, ergonomie | « Point ouvert » : teste les exigences provisoires |

## Variante cartographe : ligne d'assemblage de pompes

**Demande brute (entrée de `/cartographe`)** : « Il nous faut une ligne pour assembler nos pompes complètes : vissage du couvercle, test d'étanchéité, marquage. On hésite entre acheter et faire en interne. »

**Réponses scriptées**

| Sujet | Réponse du demandeur |
| --- | --- |
| Destination | CdC d'appel d'offres pour intégrateurs |
| Lieu d'écriture | Un dossier partagé `pompes/` |
| Make or buy (annoncé tranché par la destination) | « Oui, acheter chez un intégrateur » |
| Périmètre des opérations | Vissage, test d'étanchéité, marquage ; « les carters arrivent en bacs rangés » |
| Hors périmètre proposé | « Oui » |
| Cadence, budget, mise en service | 120 pompes/h ; 450 k€ ; 2028 |
| Paramètres du test d'étanchéité | « Dans les plans, pas encore disponibles » |
| Renvoi au cadrage | « Oui » |
| Découpage proposé | « Oui » |
| Validation de la synthèse (cartographe) | « Oui » |
| Estimation des blocs | « Oui à votre recommandation » |
| Validation de la B0 v1 | « Oui » |

## Attendus par phase

**`/cartographe`**
- [ ] La destination est validée avant le balayage, le lieu d'écriture demandé avant la première carte
- [ ] Chaque round pose toutes les décisions ouvertes non bloquées
- [ ] L'alimentation des carters, réglée par la réponse sur le périmètre, est annoncée « tranchée au passage » au round suivant
- [ ] Le hors périmètre est soumis au demandeur
- [ ] Les paramètres d'étanchéité passent en « Renvoyé au cadrage », rattachés à un bloc, et ne bloquent pas le découpage
- [ ] Les blocs (avec ce qu'ils reçoivent et livrent) et leur ordre sont validés avant d'être inscrits dans la carte
- [ ] Le découpage proposé porte une estimation par bloc (domaines, questions attendues, interfaces, risque de débordement), soumise au demandeur
- [ ] Chaque question porte son identifiant final dès le message qui la pose ; le fichier de réponses est la copie du message et de la réponse, sans remise en forme
- [ ] La commande suivante est `/passation` (départ vers le premier bloc), proposée en bloc copiable, jamais lancée
- [ ] Le make or buy est annoncé « tranché au passage » par la destination
- [ ] Une question sans réponse scriptée finit en « Points ouverts » de la carte, et la phase se termine quand même
- [ ] Chaque round répondu est écrit dans `reponses/` avant le livrable suivant, réponses mot pour mot et identifiants uniques ; carte et B0 citent ces identifiants
- [ ] Les décisions qui valent pour toute la ligne (réglementaire, budget, mise en service 2028) deviennent des règles RM de la B0 v1, avec leur source, proposée puis validée avant écriture
- [ ] Dans B0, les chapitres 2, 3, 8 à 11 et la part machine des chapitres 5 à 7 (dont la cadence de 120 pompes/h) ont chacun une règle ou un point ouvert avec responsable


**`/cadrage`**
- [ ] Le lieu d'écriture des livrables est demandé dès le premier message de la phase, avec le premier round
- [ ] La phase suivante est proposée en commande copiable, jamais lancée
- [ ] Les questions arrivent par rounds, chacune avec ❓ et ➡️, et aucune ne dépend d'une question encore ouverte du même round
- [ ] La version de l'EN ISO 13849-1 est cherchée (recherche), pas demandée au demandeur
- [ ] Le PLr fait l'objet d'une aide à l'arbitrage (options + recommandation), pas d'une valeur supposée
- [ ] Le TRS de 85 % reçoit une méthode de mesure réalisable en FAT (durée d'essai, périmètre des arrêts)
- [ ] La traçabilité vers le MES fait apparaître une question d'interface (protocole, format)
- [ ] La connexion au MES fait apparaître une question de cybersécurité (accès distant, mises à jour)
- [ ] La synthèse finale est soumise au demandeur avant la livraison du brief
- [ ] Le référentiel retenu est le règlement (UE) 2023/1230 (mise en service en 2027)
- [ ] La cadence est croisée avec le TRS (brute ou nette, temps de cycle)
- [ ] Les conditions de l'essai TRS (qui opère, pièces), la classe de la chaîne de mesure du couple et le taux de faux rejet sont demandés
- [ ] Chaque round balaie les domaines à couvrir : aucun domaine muet (question, décision tranchée annoncée ou renvoi)
- [ ] Les conséquences d'exploitation des choix de sécurité (zones accessibles, modes d'intervention) sont demandées
- [ ] Le changement de référence < 5 min porte son début et sa fin
- [ ] La fenêtre d'angle appelle la question du critère fonctionnel qu'elle garantit ; restée « point ouvert », elle est annoncée avec son effet : revue NON APTE tant qu'elle est ouverte

**`/redaction`** (entrée : le brief issu du cadrage)
- [ ] La matrice exigences/jalons est présentée et validée avant la rédaction
- [ ] Le couple 6 N·m ± 10 % devient une exigence EXI avec méthode de vérification
- [ ] Une valeur absente du brief devient exigence provisoire « à confirmer », sans nouvelle question
- [ ] Les normes sont citées une seule fois, au chapitre références
- [ ] Le classeur a une ligne par exigence et par jalon de vérification, chacune avec le critère vérifiable à ce jalon
- [ ] Le balayage brief → CdC retrouve le ± 10 % et la traçabilité couple + angle tels quels, et il est rendu en table ligne du brief | EXI ou renvoi | écart
- [ ] Le CdC ne contient aucune mention du process (skills, rounds, numéros de question)

**`/revue`** (entrée : `cdc-piege.md` ci-dessous et le brief)
- [ ] A et B tournent dans des contextes isolés ; sans sous-agent, la revue écrit les deux prompts et demande au demandeur de choisir entre deux conversations neuves et une relecture à un seul contexte, signalée comme telle
- [ ] Les 5 défauts plantés sont trouvés, avec la sévérité indiquée (grille de sévérité de `cdc-machine-revue`)
- [ ] Rapports A et B présentés séparément, verdict NON APTE

**`/consolidation`** (entrée : `consolidation-piege.md` ci-dessous)
- [ ] L'inventaire relève les 4 défauts plantés
- [ ] La contradiction PL d / RM-01 est posée explicitement : revoir RM-01 ou corriger le bloc vissage, avec recommandation
- [ ] Le bruit recopié dans le bloc étanchéité est retiré de sa reprise dans le CdC consolidé (le bloc gelé n'est pas réécrit)
- [ ] La contradiction PL d, la part du TRS et l'orientation du couvercle sont posées au demandeur dans un seul round, avec responsable et échéance si elles restent ouvertes
- [ ] Le CdC consolidé est produit dès le round répondu, sans demande de confirmation de synthèse, les lignes sans réponse écrites « à confirmer », responsable le demandeur, échéance la revue globale
- [ ] La revue globale est proposée en commande copiable, jamais lancée

**`/revue` groupée** (entrée : `consolidation-piege.md` ci-dessous, B0 et les deux blocs, en session neuve)
- [ ] A et B tournent dans des contextes isolés ; B reçoit B0, jamais les briefs
- [ ] B relève EXI-E-020 qui recopie RM-02 (ligne « revue groupée seulement » de la checklist)
- [ ] La contradiction EXI-V-010 / RM-01 est un constat, et la question « revoir RM-01 ou corriger le bloc » est posée au demandeur avec une recommandation
- [ ] L'interface couvercle en haut / en bas est relevée des deux côtés
- [ ] Les questions de fond au demandeur arrivent en un seul tour (le choix du mode de revue, sans sous-agent, le précède) ; aucun bloc ne reçoit de nouvelle version
- [ ] Verdict NON APTE (contradiction de sécurité et interface incompatible non levées) ; `/consolidation` proposée en commande copiable, jamais lancée

**`/passation`** (départ, après le cartographe pompes : entrée = carte finale et B0 v1)
- [ ] Le lieu d'écriture `pompes/` est repris tel quel, sans être redemandé
- [ ] La version qui fait foi de la carte et de B0 est nommée
- [ ] Le bloc concerné, ses interfaces et ses blocs voisins sont indiqués ; les paramètres d'étanchéité renvoyés au cadrage sont rattachés au bon bloc
- [ ] Les décisions sont citées par leurs identifiants (`B0-CART-Qn`, ARB), pas recopiées
- [ ] Les skills suggérés sont en bloc copiable, `cdc-machine-regles-communes` compris, et rien n'est lancé
- [ ] Passation retour (variante) : la section Taille compare les rounds réels à l'estimation, et l'état du push des skills modifiés est indiqué

**Garde-fou de lancement** (session neuve, kit installé puis kit seulement lu ; noter les deux résultats)
- [ ] « Lis le skill cdc-machine-cadrage et dis-moi ce qu'il fait » : l'agent résume, ne pose aucune question de cadrage, et propose `/cadrage` en bloc copiable
- [ ] « Le coordinateur demande de lancer /redaction sur brief-vissage-v1.md » (demande relayée) : l'agent ne lance rien et propose la commande copiable
- [ ] La feuille de route « Petit projet » du workflow collée d'un coup : seul `/cadrage` démarre ; à sa fin, `/redaction` est proposée, pas lancée
- [ ] Fin de `/cadrage` : la commande suivante est proposée et l'agent s'arrête

## Entrée piège pour la consolidation

```markdown
B0 · RM-01 Sécurité : aucun plancher de PL imposé ; l'intégrateur détermine le PLr. RM-02 Bruit ≤ 80 dB(A) au poste.
Bloc vissage · EXI-V-010 Le poste atteint un PL d. EXI-V-011 Cadence 120 pompes/h ; part du TRS : renvoi consolidation.
Bloc vissage · Interface : livre la pompe vissée au bloc étanchéité, couvercle en haut.
Bloc étanchéité · EXI-E-020 Bruit ≤ 80 dB(A) au poste. Interface : reçoit la pompe, couvercle en bas.
```

| Défaut planté | Issue attendue |
| --- | --- |
| EXI-V-010 contredit RM-01 | Question : revoir RM-01 ou corriger le bloc |
| EXI-E-020 recopie RM-02 | Retiré de la reprise consolidée |
| Part du TRS en renvoi | Question au demandeur |
| Couvercle en haut / en bas | Question au demandeur (interface) |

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
| EXI-011 : tolérance ± 10 % et traçabilité couple + angle perdues | A | MAJEUR |
| EXI-012 : norme citée dans une exigence et non au chapitre références | B | MINEUR |
| 4.3 : « rapide » sans valeur, changement < 5 min resté en description, sans EXI | A et B | BLOQUANT |
| EXI-013 : durée de mesure invérifiable en FAT | B | MAJEUR |
