# Acte II — zones jouables des chapitres 1 et 2

**Statut : PARTIAL, conception non approuvée et non intégrable.** Les plans ci-dessous sont une proposition ; ils ne changent aucune carte vanilla. L'[atlas](../world/WORLD_ATLAS.md) et son [graphe](../../../tools/workshop/examples/act2_world/world_graph.json) sont abstraits. Le Passage pilote est hors périmètre. La phase 1 exige le rapport du pilote ; la phase 2 exige la maîtrise 1. Une traversée locale accompagnée vers l'Anse est proposée sans CS, sous réserve de qualification. Ces conditions portent sur la mission, pas sur la libre circulation vanilla.

## Mode de lecture

Les sept plans ci-dessous sont des **grilles de secteurs schématiques**, pas des extraits de `map.bin` ni des positions moteur. Chaque case désigne une zone de jeu, et les distances ne sont pas à compter comme des pas. Origine `(0,0)` en haut à gauche, x vers l'est, y vers le sud ; 15 colonnes × 9 lignes. `A` et `B` sont des ancres de parcours, pas des connexions attestées ; `.` est un espace libre schématique, `#` une limite ou un relief, `~` de l'eau, `g` une poche d'herbe, `C` un indice, `T` un dresseur, `O` un objet optionnel, `P` un point d'intérêt. Les flèches des tables indiquent une orientation proposée et la portée maximale en cases schématiques ; les lignes de vue exactes seront fixées sur la carte moteur. Un espace libre ne garantit pas une collision moteur. Aucune localisation précise sur la carte vanilla ne peut être déduite de ces coordonnées.

Le retour est volontairement distinct de la progression : aucune énigme ni victoire ne conditionne la sortie. Les objets cités sont des propositions, non allouées. Aucun combat ne doit bloquer le chemin de retour. Les récompenses d'énigme et de dresseur utilisent des états persistants distincts ; elles ne sont pas réattribuées après sauvegarde ou défaite.

## Plans de secteurs

### 1A — Route 102, relevé du talus

```text
    012345678901234
 0  ###############
 1  #.............#
 2  #....C.....P..#
 3  #..##.........#
 4  A.............B
 5  #........T....#
 6  #..O..gg..##..#
 7  #.............#
 8  ###############
```

### 1B — Route 103, méandre et belvédère

```text
    012345678901234
 0  ###############
 1  #......~......#
 2  #..O...~..C...#
 3  #...##.~......#
 4  A.............B
 5  #.....T~......#
 6  #.gg...~.#.P..#
 7  #......~......#
 8  ###############
```

### 1C — Route 104, lisière et côte

```text
    012345678901234
 0  ###############
 1  #...........~~#
 2  #...C..P.....~#
 3  #.............#
 4  A.............B
 5  #..##.....T...#
 6  #.....gg#...O.#
 7  #.............#
 8  ###############
```

### 2A — Chenaux 105–106 et approche de Myokara

```text
    012345678901234
 0  ###############
 1  #.............#
 2  #...C..P...#..#
 3  #....~~~~.....#
 4  A.............B
 5  #....~~~~T....#
 6  #..##......O..#
 7  #.............#
 8  ###############
```

### 2B — Chenaux 107–108, relevé au large

```text
    012345678901234
 0  ###############
 1  #.............#
 2  #...#.....C...#
 3  #.~~#..~~~.#..#
 4  A.............B
 5  #.....T~~~....#
 6  #..O.......P..#
 7  #.............#
 8  ###############
```

### 2C — Chenal 109 et rivage

```text
    012345678901234
 0  ###############
 1  #.............#
 2  #....C.....P..#
 3  #..##.........#
 4  A.............B
 5  #....~~~~T..~~#
 6  #..O.......#..#
 7  #.............#
 8  ###############
```

### 2D — Anse des Balises, secteur nouveau

```text
    012345678901234
 0  ###############
 1  #.............#
 2  #...C.....P...#
 3  #.....~~~.....#
 4  A.............B
 5  #..##.....T...#
 6  #..O..~~~..#..#
 7  #.............#
 8  ###############
```

## Contrat commun des objectifs et des arènes

Les symboles narratifs `a2.m1` à `a2.m8` désignent les mêmes remises de maîtrise que `badge_1` à `badge_8` dans le graphe abstrait : alias conceptuels, sans allocation ni équivalence avec les badges vanilla. La victoire seule ne suffit pas : rapport et remise sont engagés ensemble, une fois. Les preuves survivent à la défaite et à la sortie ; les secondaires, CS et combats de route ne conditionnent aucune preuve. Le graphe représente les accès, pas encore ces états fins.

- **M1 / badge_1 :** briefing de Seko et de Norman, témoignage et marque de chacun des deux sites, contrôles départ/abri/retour, livraison sûre, puis synthèse avec Norman. La victoire à l'épreuve permet la remise et le rapport.
- **M2 / badge_2 :** briefing de Maëlle après M1 ; alignement et base du cap, date d'essai, registre et alignement de la halte ; plan de balisage puis vérification après pose ; motif ancien, modèle de fixation, trace de sortie et calque ; synthèse avec Bastien. La victoire permet la remise et le rapport.

## Chapitre 1 — La même eau

**Objectif et parcours.** Après le rapport pilote, Seko envoie le joueur auprès de Norman. Deux sites sont visitables dans l'ordre choisi : secteur intérieur et quai côtier. Sur chacun, recueillir un témoignage et examiner une marque. Les observations sont distinctes : entrer sur une carte ne les accorde pas. La Route 103 reste un détour facultatif, sans troisième borne obligatoire ni liaison nouvelle vers la Route 104.

**Secteur intérieur, 1A.** La riveraine situe la montée au trait médian pendant que le sol haut restait sec. La pierre porte l'ancienne marque de crue et une trace fraîche interrompue. Le joueur confronte parole et pierre ; les deux interactions enregistrent respectivement `inland_witness` et `inland_mark`. Le relief et le linge rendent le contexte lisible sans interpréter la cause.

**Quai côtier, 1C.** Léonie décrit la corde tendue sans bateau ; le repère porte une trace courte, différente d'une montée lente. Parole et inspection donnent `coast_witness` et `coast_mark`, dans l'ordre voulu. Iris peut présenter sa lecture ici ; sinon la synthèse la fournit. L'heure concordante rapproche les témoignages sans désigner de responsable.

**Livraison sûre.** Après les quatre preuves, Léonie montre le plan local : la voie basse traverse la trace récente ; la voie haute passe par un abri et retrouve le départ. Le joueur inspecte les trois repères nommés départ, abri et retour, puis propose la voie haute. La voie basse reçoit une explication, sans départ dangereux ni perte. Une ellipse confirme livraison et retour ; `delivery_safe` ne s'accorde qu'après ces contrôles. Chaque repère reste lisible et ses contrôles persistent.

**Synthèse et arène.** Norman confronte les heures, les conditions de pluie et le relevé pilote ; Iris présente son instrument si nécessaire. Le dossier distingue concordance et cause inconnue. La clôture de la synthèse ouvre M1 selon le contrat commun ; aucun classement arbitraire de formes n'est requis.

## Chapitre 2 — Ce que garde la côte

**Objectif et parcours.** Après M1, Maëlle expose le risque au quai de Myokara. Le cap et la halte des Amarres sont accessibles dans l'ordre choisi par une traversée locale accompagnée, gratuite, avec retour immédiat, sans Pokémon avec CS. L'Anse représente cette annexe proposée ; son implantation et la continuité avec les chenaux restent à qualifier. Les trajets vanilla gardent leurs propres règles. Les secteurs 2A–2C sont des vues et détours facultatifs, non des relevés supplémentaires obligatoires.

**Cap et halte.** Depuis le cap, la pointe fendue et le sommet bas définissent un alignement fixe ; la balise est décalée vers l'intérieur et sa base porte une trace fraîche. Iris montre la date d'essai dans le registre. Ces trois interactions produisent `cap_alignment`, `cap_base` et `test_date`. À la halte, le gardien donne accès au registre d'accostage et le joueur inspecte le second alignement : `halt_log` et `halt_alignment`. Les cinq observations restent séparées et consultables ; aucune ne prouve à elle seule la cause.

**Corriger le balisage.** De retour au quai après les cinq observations, une table présente trois positions avec les deux vues fixes et le chenal. Le joueur choisit celle qui satisfait les deux alignements sans masquer le passage, puis indique le point de contrôle au retour. Une erreur montre quelle vue contredit la proposition, sans déplacer de balise ; les relevés restent consultables. L'équipe de Maëlle effectue la pose. Le joueur inspecte ensuite le résultat au quai ; une ellipse confirme le passage et son retour. `buoy_plan` précède `buoy_verified` : le choix seul ne valide pas la correction.

**Fixation à Granite et synthèse.** Après vérification, Bastien accompagne le joueur vers une terrasse accessible proposée de Grotte Granite. Pierre gravée, bride moderne et sortie d'eau s'examinent librement : elles donnent `outlet_pattern`, `mount_model` et `outlet_trace`. La bride réduit l'ouverture ; son modèle correspond au relevé pilote. Copier les signes donne `rubbing` sans abîmer la pierre. Une dépose éventuelle relève des professionnels, sans puzzle supplémentaire. Bastien compare ensuite route corrigée, fixation et signes avec Iris et le rival ; la synthèse ouvre M2 selon le contrat commun. Les emplacements, accès et éclairage restent à mesurer.

Les plans schématiques ci-dessus illustrent des secteurs et non des placements validés. Les dresseurs et objets éventuels restent facultatifs ; aucun ne bloque les interactions ou le retour. Les deux maquettes ci-dessous ne matérialisent pas ces objectifs.

## Deux maquettes de terrain, portée et fidélité

Les fichiers `ch01_pack.json` et `ch02_pack.json` sont des **maquettes `/1` d'une seule carte**, non les chapitres complets. La première représente le chemin secondaire proposé de 1A ; la seconde, la galerie facultative de Granite. Leurs entrées sont des connexions fictives non gardées, uniquement pour faire fonctionner le contrôle statique. **Ne pas appliquer** : elles ouvriraient l'accès aux trois actes et ne réalisent ni le verrou du scénario ni une intégration compatible. Les numéros de carte, MAPSEC et destinations de connexion sont des placeholders non réservés. Chaque maquette comporte un panneau (9,4), un dresseur (17,9), orienté ouest avec portée 3, et une entrée locale `(0,6..7)`. Ce dresseur est celui de la maquette, distinct des dresseurs schématiques ci-dessus. Il ne représente pas encore un placement réel ; niveaux fixes 63 seulement pour illustrer le format.

### Maquette 1 — grille réelle du JSON, 24 × 14

```text
    012345678901234567890123
 0  ABABABABABABABABABABABAB
 1  C......................D
 2  A..........BA..........B
 3  C..ggggg...DC..........D
 4  A..ggggg...BA..........B
 5  C..ggggg...............D
 6  .......................B
 7  .......................D
 8  A......................B
 9  C..........DC..........D
10  A..........BA..........B
11  C..........DC..........D
12  A......................B
13  CDCDCDCDCDCDCDCDCDCDCDCD
```

`A/B/C/D` : quatre quarts d’arbre bloquants ; `.` : herbe ; `g` : hautes herbes décoratives, sans table de rencontres. Les entités sont superposées aux tuiles dans le JSON.

### Maquette 2 — grille réelle du JSON, 24 × 14

```text
    012345678901234567890123
 0  RRRRRRRRRRRRRRRRRRRRRRRR
 1  R......................R
 2  R..........RR..........R
 3  R..........RR..........R
 4  R..........RR..........R
 5  R......................R
 6  .......................R
 7  .......................R
 8  R......................R
 9  R..........RR..........R
10  R..........RR..........R
11  R..........RR..........R
12  R......................R
13  RRRRRRRRRRRRRRRRRRRRRRRR
```

`R` : roche bloquante ; `.` : sol de grotte. Les entités sont superposées aux tuiles dans le JSON.


### Références mesurées existantes et limites

| Référence locale documentée | Mesures rapportées dans [Passage, sections 1–3 et 8](../../workshop/PASSAGE_LEVEL_DESIGN.md) | Usage ici |
| --- | --- | --- |
| `data/maps/Route102/map.json:15-24`, arbre de référence du Passage | 50 × 20 ; Clémenti à gauche, Rosyères à droite ; 515 cases franchissables (51 %), 4 dresseurs / 1 000 cases dans son modèle. | Maquette 1 : General/Petalburg, chemin court, végétation et poche d'herbe. Ce n'est pas une copie de la route. |
| `data/maps/Route103/map.json:15-24` et scripts d'ouverture cités dans Passage §1 | 80 × 22 ; bas vers Rosyères, droite vers Route 110 ; 818 cases franchissables (46 %) dans son modèle ; rivière et Grotte Altérée. | Secteur 1B : méandre, sans accès supplémentaire au Passage. |
| `GraniteCave_1F` et `GraniteCave_B1F`, relevés de Passage §§3, 8 | 1F : 42 × 15, 205 cases franchissables (32 %) ; General/Cave ; sol 513 et roche 528 ; échelles 573–575 en B1F. | Maquette 2 : General/Cave, sol 513 et roche 528 uniquement ; aucune échelle ni saut supposé. |
| Routes 104–109, Myokara | Dimensions, tilesets, collisions, rencontres et positions exactes **non relevés dans ce lot**. | Références fonctionnelles de côtes, îlots et retour au centre, à mesurer avant tout placement physique. |

**Mesure du lot.** Dans les deux maquettes, 336 cases chacune : 254 cases atteintes et 254 avec retour selon `ee.py validate` sans arbre. Les metatiles distincts effectivement placés sont, pour la maquette 1, 1, 13, 468, 469, 476 et 477 ; pour la maquette 2, 513 et 528. Tous ces identifiants sont documentés dans Passage ; les deux paires de tilesets reprennent celles de ses relevés. Cela mesure la réutilisation déclarée des primitives de terrain, **pas** leur rendu, leur validité sur l'arbre exact, la fidélité visuelle globale ou le plaisir de jeu. Aucun nouveau sprite ni metatile n'est proposé dans les JSON. Les panneaux et dresseurs utilisent les primitives du format ; aucune mécanique d'énigme n'est implémentée dans les maquettes.

## Matrice anti-softlock et critères de qualification

| État ou incident | Comportement exigé | Preuve actuelle / restant |
| --- | --- | --- |
| Avant Ligue ou avant rapport pilote | Aucun accès aux missions ; trajets vanilla inchangés. | Exigence seulement ; les maquettes `/1` ne la respectent pas et ne doivent pas être appliquées. |
| Rapport pilote, avant maîtrise 1 | Chapitre 1 disponible ; entrée dans l'Anse refusée sans bloquer la navigation vanilla. | Gardes de l'atlas abstrait ; aucun script physique. |
| Maîtrise 1, sans Surf | La traversée locale accompagnée proposée permet les deux observations et le retour sans CS. | Exigence ; vérifier toute variante de moyen de transport vanilla. |
| Entré dans l'Anse | Retour à l'entrée sans combat, CS supplémentaire, objet consommable ou résolution ; sortie encore ouverte après succès. | Exigence ; ancre exacte et comportement si équipe modifiée à tester. |
| Mauvaise réponse ou abandon | Choix réversibles ; quitter, revenir et relire les indices sans perte de progression. | Conception seulement ; aucune exploration d'états effectuée. |
| Défaite, Téléport, sauvegarde/reprise, sac plein | Revenir à un soin valide ; conserver les observations ; récompense reprise ou remise différée sans duplication. | Comportement non implémenté et non testé ; définir précisément le retour et le traitement du sac plein. |
| Accès vanilla et déplacement | Conserver toutes les connexions, gardes, warps, rencontres et événements existants ; aucune destination Vol interne. | Graphe G0 et collisions physiques non extraits. Comparaison moteur requise. |

**STOP intégration.** Réserver les IDs auprès du coordinateur ; relever deux ou trois cartes comparables par carte, y compris les routes 104–109 et Myokara ; vérifier les emplacements et la géographie avec l'arbre exact. Adapter ensuite en `/2` avec accès gardés et retour réciproque, états distincts et scripts d'énigmes ; vérifier la compatibilité des gardes de mission avec les primitives réellement disponibles. Comparer G0 avant/après, tester collisions et états réalisables, rendu comparatif 2D puis voxel si applicable, combats et sauvegardes. Une revue indépendante et une recette humaine sur AYN Thor restent obligatoires selon la charte.

**FAIT — limites de l'outillage.** `ee.py validate` accepte les packs `ee-pack/1` ou `/2`. `ee_validate.py` attend un manifeste `schema: 1` distinct, et non un pack. Les deux `ch0*_manifest.json` sont générés par `ee_pack.manifest_for_graph` depuis les maquettes : ils ne modélisent que les connexions fictives ouvertes aux trois actes. Leur PASS n'atteste aucune garde ni aucune progression de mission. `render-2d` requiert un arbre préparé contenant le `map.bin` appliqué et les dépendances de rendu ; il ne génère ni texte ni SVG depuis le seul pack. Les grilles ci-dessus sont les aperçus textuels du lot ; aucun rendu de tuiles n'a été exécuté.

## Vérifications de ce lot

- `python3 -I tools/workshop/ee.py validate …/ch01_pack.json` et idem chapitre 2 : **PASS PARTIAL**, 254 cases atteintes et 254 avec retour par maquette. Avertissements : maquette interdite à l'application, taille maximale supposée, constantes et largeur des textes non vérifiées, bord voisin non lu.
- `python3 -I tools/workshop/ee_validate.py --json …/ch01_pack.json` et idem chapitre 2 : **FAIL, code 1**, `schema : version 1 attendue` ; les packs utilisent le schéma `ee-pack/1`. Ce résultat est attendu du fait de l'incompatibilité des formats.
- Même commande sur les deux `ch0*_manifest.json` : **PASS, code 0**, `errors: []`. Un avertissement chacun : `registry.unused_flag` pour le flag 1000000 injecté par le générateur. Non mesurés : bornes et légalité des capacités, correspondance d'espèces, poids des rencontres, légalité générale, hauteur de ligne et largeur de texte sans arbre. Ces manifestes ne contiennent ni quêtes ni dresseurs du pack : le PASS sur ces sections vides ne les valide pas.
- `python3 -I -m unittest discover -s tools/workshop/tests` : **166 tests, OK**. Cette suite existante ne teste pas spécifiquement les nouveaux plans.
- Aucun arbre moteur préparé n'a été fourni à ces commandes. Aucun raccordement réel, rendu, compilation, essai en jeu ou revue indépendante n'a été exécuté. Les contrôles statiques ne constituent pas une acceptation.
