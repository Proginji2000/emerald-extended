# Acte II — zones jouables des chapitres 1 et 2

**Statut : PARTIAL, conception non approuvée et non intégrable.** Les plans ci-dessous sont une proposition ; ils ne changent aucune carte vanilla. L'[atlas](../world/WORLD_ATLAS.md) et son [graphe](../../../tools/workshop/examples/act2_world/world_graph.json) sont abstraits. Le Passage pilote est hors périmètre. La phase 1 exige le rapport du pilote ; la phase 2 exige la maîtrise 1. L'Anse exige aussi Surf. Ces conditions portent sur la mission, pas sur la libre circulation vanilla.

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

## Chapitre 1 — relevé des chemins

**Objectif.** Après `pilot_reported`, un responsable à Clémenti demande de comparer trois bornes de cheminement. Les bornes figurent sur les routes 102, 103 et 104. Les trois observations peuvent être recueillies dans n'importe quel ordre. Le joueur remet le relevé à Clémenti, puis rencontre Norman pour l'épreuve de maîtrise 1. La nature précise de l'épreuve et les règles d'attribution de la maîtrise restent à concevoir ; le badge vanilla ne change pas.

**Parcours.** 1A : A et B représentent les deux accès généraux du secteur Route 102, sans prétendre en fixer les coordonnées ; Clémenti est à l'ouest, Rosyères à l'est. Visiter C et P, puis sortir par A ou B. À Rosyères, rejoindre librement 1B (Route 103) ; observer C. Revenir et rejoindre 1C (Route 104) par le trajet vanilla après Clémenti ; observer C. Revenir à Clémenti et résoudre le relevé. Les bords A/B schématiques de 1B et 1C ne sont pas des promesses de connexions physiques. Aucun trajet direct Route 103 → Route 104 n'est ajouté. Un raccourci facultatif dans le secteur de 1A suit le sentier de la maquette 24 × 14 ci-dessous ; son raccordement à la Route 102 reste à trouver, et non au bas de la route déjà écarté par l'analyse du Passage en raison du conflit spatial possible avec Aube.

| Secteur | Indice C et point P | Dresseur T et ligne de vue proposée | Objet O | Branche et rythme |
| --- | --- | --- | --- | --- |
| 1A | C (5,2) : triangle ; P (11,2) : carnet d'entretien et vue vers Clémenti. | Promeneur Mathis (9,5), regarde ouest sur 3 cases `(8,5)–(6,5)` ; 2 Pokémon, Linoone et Nirondelle, niveaux à équilibrer. | Potion Max (3,6), une fois. | Poche d'herbe au sud, retour par le même sentier. Détour sans CS. |
| 1B | C (10,2) : cercle ; P (11,6) : observation du méandre. | Pique-niqueuse Léa (6,5), ouest sur 3 cases `(5,5)–(3,5)` ; Roselia et Nirondelle proposés. | Repousse Max (3,2), une fois. | Vue sur l'eau ; ne pas raccorder cette rivière au Passage. Respecter l'ouverture vanilla de la Grotte Altérée. |
| 1C | C (4,2) : carré ; P (7,2) : halte à la lisière. | Marin Loïc (10,5), ouest sur 3 cases `(9,5)–(7,5)` ; Goélise et Machopeur proposés. | Huile (12,6), une fois. | Explorer l'accotement côtier et revenir ; aucun obstacle posé sur la traversée vanilla. |

**Énigme — classer le relevé.** À Clémenti, un panneau de consultation propose trois emplacements numérotés et les formes triangle, cercle, carré. Sur chaque borne, une phrase originale indique le numéro et la forme : 1 triangle sur 102, 2 cercle sur 103, 3 carré sur 104. Le joueur place ces formes dans cet ordre. Une réponse incorrecte conserve les observations et permet de recommencer ; le panneau rappelle les trois lieux déjà visités. Après les trois observations, un second indice explicite l'ordre si demandé. Aucun objet consommable ni capture ne sert de clé. Le rapport final est idempotent : la maîtrise 1 n'est attribuée qu'après l'épreuve de Norman, et la remise ne réattribue rien.

## Chapitre 2 — les balises maritimes

**Objectif.** Une fois `badge_1` obtenu, étudier les repères des chenaux et l'ancien plan conservé près de la Grotte Granite. Myokara sert de lieu de repos envisagé. L'Anse des Balises (`location:0x0200`, clé logique de l'atlas) est accessible après maîtrise 1 et Surf ; sa sortie reste gratuite et inconditionnelle après l'entrée. Les chenaux 105 à 109 restent soumis aux accès vanilla réels, à mesurer. Les trois relevés sont facultatifs quant à leur ordre ; ils ne changent pas la topologie des chenaux.

| Secteur | Indice C et point P | Dresseur T et ligne de vue proposée | Objet O | Branche et rythme |
| --- | --- | --- | --- | --- |
| 2A — 105–106 | C (4,2) : flèche nord ; P (7,2) : halte d'observation de Myokara. | Nageur Émile (9,5), ouest sur 3 cases `(8,5)–(6,5)` ; Goélise et Tentacool proposés. | Super Ball (11,6), une fois. | Îlot latéral, retour par la même rive ; l'accès réel et l'emplacement de Surf restent à vérifier. |
| 2B — 107–108 | C (10,2) : flèche est ; P (11,6) : vue sur une silhouette au large. | Nageuse Élise (6,5), ouest sur 3 cases `(5,5)–(3,5)` ; Tentacool et Wailmer proposés. | Rappel (3,6), une fois. | Point de vue facultatif ; aucune modification d'épave ou d'accès vanilla n'est prévue. |
| 2C — 109 | C (5,2) : flèche sud ; P (11,2) : poste de plage et indication de retour. | Marin Yann (9,5), ouest sur 3 cases `(8,5)–(6,5)` ; Machopeur et Goélise proposés. | Eau Fraîche (3,6), une fois. | Bord de plage optionnel ; accès exact depuis Poivressel à relever. |
| 2D — Anse | C (4,2) : rappel des trois directions relevées ; P (10,2) : pupitre des balises. | Marin Noé (10,5), ouest sur 3 cases `(9,5)–(7,5)` ; Pélipper et Machopeur proposés. | Perle (3,6), une fois. | Entrée A et repli permanent par A ; B est un point de vue interne, pas une sortie de monde. Aucun courant forcé. |

**Grotte Granite revisitée.** Depuis Myokara, entrer par l'accès vanilla et consulter un carnet original dans une zone éclairée proche de l'entrée, sans masquer les événements existants. Le carnet donne l'ordre géographique « 105–106, puis 107–108, puis 109 » ; il ne réclame ni Flash ni vélo. Une galerie facultative est esquissée dans la maquette 2 ci-dessous : elle n'est pas encore raccordée. Elle contient un observateur, un panneau et un court embranchement. Les emplacements réels, l'éclairage, les collisions, les éventuels événements et les accès de Granite restent à relever dans l'arbre moteur.

**Énigme — aligner les balises.** À l'Anse, trois sélecteurs indépendants A, B, C prennent chacun les valeurs nord, est ou sud. Le carnet de Granite donne l'ordre ; les trois relevés donnent les valeurs. Solution : A=nord, B=est, C=sud. Chaque interaction fait défiler les trois valeurs et affiche aussi le nom écrit de la direction. Le panneau peut rappeler les indices déjà lus ; les choix restent modifiables. Une réponse incorrecte ne modifie ni l'eau ni le trajet de retour. Le succès enregistre un relevé persistant, puis l'épreuve de Bastien peut être proposée à Myokara. Sa conception précise et l'attribution de maîtrise 2 restent ouvertes. Les îlots C ne sont pas rendus inaccessibles après lecture ; aucune marée ni limite de temps n'est supposée.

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
| Maîtrise 1, sans Surf | La mission maritime peut être expliquée ; l'Anse n'est pas accessible ; aucune obligation d'y entrer. | Exigence ; vérifier toute variante de moyen de transport vanilla. |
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
