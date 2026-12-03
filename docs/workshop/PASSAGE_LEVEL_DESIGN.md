# « Un passage à rétablir » — analyse de level design et plan de cartes

Date : 2 décembre 2026, mis à jour le 3 décembre 2026. Statut : **PARTIAL**. Plan de cartes fixé sur l'arbre FR réel. **Le chapitre est porté en `ee-pack/2` (`pack_v2.json`) : R, D, annexe et adaptateurs validés, appliqués, compilés en pak ; voir section 8.** Les sections 1 à 7 décrivent la passe `ee-pack/1` ; leurs écarts sont repris en section 8. Parcours complet, rythme et plaisir de jeu **NOT MEASURED** ; voir le statut de la recette ci-dessous.

Références : [PILOT_CHAPTER_SPEC.md](../architecture/PILOT_CHAPTER_SPEC.md), [ACT_STATES_AND_WORLD_GRAPH.md](../architecture/ACT_STATES_AND_WORLD_GRAPH.md), [charte](../EMERALD_EXTENDED_LEVEL_DESIGN.md), [CHAPTER_PASSAGE.md](CHAPTER_PASSAGE.md). Les chemins `data/…`, `include/…` et `src/…` cités désignent l'arbre de décompilation FR (copie de travail, Aube appliquée), pas ce dépôt.

**Statut actuel — PARTIAL.** FAIT : le pack final utilise l'option C par warp scripté, sans connexion de carte. Le chapitre n'est pas qualifié jouable avant recette console complète : le combat HUGO plante par SIGSEGV dans `BeginAnim` à son démarrage (retour du coordinateur, analyse en cours). Les sections 1 à 7 conservent le plan et les mesures historiques du pack `/1` ; la section 8 décrit le pack `/2` réalisé.

## 1. Graphe réel autour de Rosyères

Noms : **correction du 3 décembre** : `OldaleTown` = ROSYÈRES et Clémenti-Ville = `PetalburgCity` (`src/data/region_map/region_map_entries.h:10,16`) ; ce document écrivait « Clémenti » pour Oldale. Bourg-en-Vol = `LittlerootTown`, laboratoire de Seko = `LittlerootTown_ProfessorBirchsLab`.

| Carte | Taille | Connexions (fichier:ligne) | Warps utiles |
| --- | --- | --- | --- |
| OldaleTown | 20 x 20, General/Petalburg | haut Route 103, bas Route 101, gauche Route 102, décalage 0 (`data/maps/OldaleTown/map.json:15-29`) ; **droite libre** | Centre Pokémon (6,16), Boutique (14,6), 2 maisons |
| Route101 | 20 x 20 | haut Oldale, bas Littleroot, **gauche `MAP_EE_AUBE` décalage 6** (`data/maps/Route101/map.json:15-29`) ; droite libre | aucun |
| Route102 | 50 x 20 | gauche Petalburg (−10), droite Oldale (0) (`data/maps/Route102/map.json:15-24`) ; haut et bas libres | aucun |
| Route103 | 80 x 22 | bas Oldale (0), droite Route 110 (−60) (`data/maps/Route103/map.json:15-24`) | Grotte Altérée (45,6) |
| LittlerootTown | 20 x 20 | haut Route 101 seulement | laboratoire (7,16), maisons du joueur (5,8) et (14,8) (`data/maps/LittlerootTown/map.json:137-151`) |
| Laboratoire (H) | 13 x 13, Building/Lab | — | sortie (6,12)/(7,12) |
| Maison du joueur | `LittlerootTown_BrendansHouse_1F` ou `…_MaysHouse_1F` selon le personnage, 11 x 9, Building/BrendansMaysHouse | — | la mère est dans les deux |

**FAIT — incohérences de la spec.** (1) La Route 102 est la sortie **ouest** de Clémenti ; « sortie est, secteur route 102 » ne décrit aucun lieu réel. (2) Le laboratoire de Seko est à Bourg-en-Vol, pas à Clémenti ; la réplique de la mère du manifeste est corrigée (« au laboratoire »). (3) Le nom de dresseur « Bastien » est celui d'un champion en VF ; T1 devient « Mathis ».

### Bords, mesurés dans `map.bin` (`.` franchissable, `#` bloquant)

| Carte | Haut | Bas | Gauche | Droite |
| --- | --- | --- | --- | --- |
| Oldale | `########....########` (vers 103) | `####............####` (vers 101) | `##########..########` (vers 102) | `########....########` **sans connexion** |
| Route101 | `########....########` | `##########..########` | `####gg########gg####` (Aube, lignes 14–15) | `######........######` sans connexion |
| Route102 | arbres | `########################gggg....##################` sans connexion | `######....##########` | `##########..########` |
| Route103 | arbres + eau x 26–37 | arbres x 0–25, **eau x 26–43**, arbres ensuite, sans connexion | arbres | x 7–11 |

Le bord est de Rosyères porte, en vanilla, un **chemin de sable large de quatre cases (x=19, y=8..11) qui mène au bord de la carte et s'arrête** : seules les tuiles de bordure (arbres) bloquent. Au-dessus, la rivière de la Route 103 sort de la carte par le bas, entre x 26 et 43 de la Route 103, c'est-à-dire de 6 à 23 cases à l'est de Clémenti.

**HYPOTHÈSE (cohérence Hoenn).** Ce chemin sans issue et ce cours d'eau sortant vers le sud forment un site naturel pour « un passage à rétablir » sur un petit affluent drainé par un ouvrage ancien. Le relief vanilla ne le contredit pas : aucune falaise, aucune ville ni route n'occupe cette zone dans les données.

### Options de raccordement de l'accès C

| Option | Faisabilité physique | Accès avant la Ligue | Trajet original | Verdict |
| --- | --- | --- | --- | --- |
| A. Connexion sur le bord est d'Oldale (droite libre) | 4 tuiles communes mesurées ; aucun autre bord ni segment d'Oldale utilisé à droite | Connexion permanente en `/1` : accès possible. Exige une **connexion gardée** (moteur) | Intact : aucune tuile d'Oldale modifiée | Plan initial, abandonné pour le pack final |
| B. Warp de grotte révélé par `setmetatile` après la Ligue | Mécanisme vanilla éprouvé : `Route103_OnLoad` ouvre la Grotte Altérée avec `call_if_set FLAG_SYS_GAME_CLEAR` puis `setmetatile 45,5/45,6 METATILE_General_CaveEntrance_*` (`data/maps/Route103/scripts.inc:11-17`) | Aucun : tuile bloquée tant que le script ne l'ouvre pas | Intact | Écarté comme accès principal : Oldale n'a aucune paroi rocheuse (seulement arbres, bâtiments, chemin) ; une bouche de grotte dans une haie serait incohérente. Les parois de la Route 103 (x 38–50) sont loin de Rosyères. **Réutilisé pour l'entrée de D** |
| C. Déclencheur `coord_event` sur le chemin d'Oldale + warp scripté | Possible : précédent `OldaleTown` (0,10) `VAR_OLDALE_TOWN_STATE` | Déclencheur actif après invitation ; warp conditionné par la Ligue et l’acceptation | Intact | **RETENU dans le pack final** : le joueur « entre » dans la bordure d'arbres, visuellement moins lisible |
| D. Bord droit de la Route 101 | 8 tuiles libres (y 6–13) | Même besoin de garde | Route de l'Acte I (déclencheurs du sauvetage de Seko) | Écarté : loin de Rosyères, route d'ouverture sensible |
| E. Bas de la Route 102 (x 24–31) | Possible | Même besoin de garde | Intact | Écarté : la carte occuperait le sud-ouest, zone déjà prise par Aube (Aube = x −20..−1, y 26..45 en coordonnées d'Oldale) |
| F. Bas de la Route 103 (rivière) | Eau x 26–43 | **Accès par Surf dès l'Acte I** | — | Rejeté ; R ne doit jamais être connectée à la Route 103 |
| G. Bord gauche de la Route 101 (Aube) | Occupé | — | — | Interdit par la consigne |

**Mesure historique (option A, pack `/1`).** Oldale a trois connexions (haut, bas, gauche) ; la droite est libre. R est placée à x 20..49, y 0..19 en coordonnées d'Oldale : aucun recouvrement avec Aube (x −20..−1), la Route 101 (y 20..39) ni la Route 110 (x ≥ 80 par la Route 103). Après `ee apply` sur la copie, Oldale gagne la seule entrée `MAP_EE_PASSAGE, right, 0` et la Route 101 garde `MAP_EE_AUBE, left, 6` (contrôlé dans la copie).

**Exigence de conception historique.** Avant la Ligue et avant l’acceptation, l’accès ne doit ni charger R ni permettre d’y entrer (P-01). Le comportement du chargeur 3DS face aux voisins est **NOT MEASURED** ; le pack final utilise un warp scripté sans connexion.

## 2. Vérifications sur l'arbre

### Constantes (copie d'arbre, fichier:ligne)

| Constante | Preuve |
| --- | --- |
| `SPECIES_GRAVELER` 75, `SPECIES_MAGNETON` 82, `SPECIES_LINOONE` 289, `SPECIES_SWELLOW` 305, `SPECIES_PELIPPER` 310, `SPECIES_ROSELIA` 363 | `include/constants/species.h:79,86,295,311,316,369` |
| `TRAINER_CLASS_CAMPER` 0x1a, `TRAINER_CLASS_PICNICKER` 0x1b | `include/constants/trainers.h:314-315` |
| `TRAINER_PIC_CAMPER` 29, `TRAINER_PIC_PICNICKER` 30 | `include/constants/trainers.h:48-49` |
| `TRAINER_ENCOUNTER_MUSIC_MALE` 0, `…_GIRL` 2, `F_TRAINER_FEMALE` | `include/constants/trainers.h:355,357,370` ; usage vanilla de la Pique-niqueuse : `src/data/trainers.h:2611` |
| `OBJ_EVENT_GFX_WOMAN_2` 20, `CAMPER` 31, `PICNICKER` 32, `MAN_3` 33, `SCIENTIST_1` 46, `PROF_BIRCH` 64, `MOM` 215 | `include/constants/event_objects.h:27,38,39,40,53,71,222` |
| `MUS_ROUTE101` 359 (« also used in Routes 102 and 103 ») | `include/constants/songs.h:290` |
| `MAPSEC_OLDALE_TOWN` | `include/constants/region_map_sections.h:10` |
| `FLAG_SYS_GAME_CLEAR` | `include/constants/flags.h:1354` |
| `MAX_MAP_DATA_SIZE` 10240 | `include/fieldmap.h:10` |
| `METATILE_General_CaveEntrance_Bottom` 0x0A7, `_Top` 0x09F | `include/constants/metatile_labels.h:211-212` |
| `TRAINERS_COUNT` 856, `MAX_TRAINERS_COUNT` 864 | `include/constants/opponents.h:867-868` (Aube occupe 855 ; R prend 856–857 ; 6 places restent) |

Les espèces du manifeste `chapter.json` sont en numérotation nationale (264, 277, 315, 279) alors que les constantes internes valent 289, 305, 363, 310 : **à clarifier** dans le contrat des données (P2).

### Palette réutilisable (General + Petalburg), comportement lu dans `metatile_attributes.bin`

| Rôle | Metatiles | Comportement / collision vanilla |
| --- | --- | --- |
| Herbe, fleurs, berge | 1, 4, 2 | `MB_NORMAL`, col. 0, élév. 3 |
| Hautes herbes | 13 (454, 455 en bord) | `MB_TALL_GRASS` — **non utilisées** (pas de rencontre) |
| Arbre 2 x 2 | 468 469 / 476 477 (bords 470, 471, 484–487) | `MB_NORMAL`, col. 1 ; parité absolue des coordonnées |
| Chemin de sable | 473 (bords 464–466, 472, 474, 480–482) | `MB_NORMAL`, col. 0 |
| Eau de bassin | 161 centre, 176/177/178 haut, 184/186 côtés, 194 angle | `MB_POND_WATER`, élév. 1 ; mises **col. 1** dans R : ni Surf ni pêche |
| Eau de rivière | 368 centre, 393/394/400/402/410 berges | `MB_OCEAN_WATER` (rivière de la Route 103) |
| Paroi rocheuse | 113/115/116 crête, 123/124/125 parement, 121/145/122 pied | `MB_NORMAL` ou `MB_MOUNTAIN_TOP`, col. 1 (falaise de la Grotte Altérée) |
| Entrée d'ouvrage | 159 haut, 167 bas | 167 = `MB_NON_ANIMATED_DOOR` (entrée de grotte générique : Granite, Tunnel Mérazon…) |
| Corniches | 135 (sud), 133/149/165 (ouest), 134/150/166 (est), 213/214 | `MB_JUMP_*`, col. 1 en vanilla |
| Panneau | 3 | `MB_NORMAL`, col. 1 |
| Passerelle, pont, appareil moderne | aucun dans General/Petalburg | **NOT MEASURED** dans `gTileset_Cave` ; voir D |

Aucune flèche de warp vers l'est n'existe dans ces deux tilesets : seuls `MB_SOUTH_ARROW_WARP` (36), des portes et l'entrée de grotte 167 portent un warp. Une entrée par flèche de warp vers l’est n’est donc pas disponible dans ces tilesets ; le pack final utilise des déclencheurs de coordonnées et un warp scripté.

### Texte

Fenêtre de message : `.width = 27` tuiles, 2 lignes (`src/menu.c:93-111`), soit 216 px, identique sur 3DS (seul `tilemapTop` change). Largeurs mesurées par `ee_tree.line_width` (glyphes de `src/fonts.c`, charmap FR) : la ligne la plus large du pack fait **152 px** (« Avant, ce chemin menait droit »), 24 lignes, toutes ≤ 216 px. Le contrôle croisé d'`ee validate` signale une ligne vanilla à 250 px : limite connue de la mesure (codes de contrôle), sans effet sur le pack.

### Taille

R : `(30+15)*(20+14) = 1530 ≤ 10240`. D (24 x 14) : 1092 ; annexe (12 x 7) : 567.

## 3. Mesures de référence (modèle de déplacement statique)

Modèle : collision du `map.bin`, corniches à sens unique (saut de deux cases), changement d'élévation interdit sauf via 0/15. Temps : **hypothèse** de 16 images par case en marchant et 8 en courant, à 60 images/s ; aucun temps mesuré en jeu.

| Carte | Taille | Franchissable | Hautes herbes | Eau | Corniches | Dresseurs / objets | Traversée |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Route 101 | 20 x 20 | 237 (59 %) | 91 | 0 | 13 | 0 / 6 | — |
| Route 102 | 50 x 20 | 515 (51 %) | 143 | 26 | 17 | 4 / 9 | Petalburg → Clémenti : 54 pas, 14,4 s marche, 7,2 s course |
| Route 103 | 80 x 22 | 818 (46 %) | 92 | 343 | 24 | 9 / 20 | — |
| Route 114 | 40 x 80 | 1406 (43 %) | 88 | 388 | 51 | 13 / 27 | NOT MEASURED (le modèle ne simule ni Surf ni ponts) |
| Grotte Granite 1F | 42 x 15 | 205 (32 %) | 0 | 0 | 8 | 0 / 2 | entrée → warp intérieur le plus proche : 29 pas, 7,7 s |
| Clémenti-Ville | 20 x 20 | 239 (59 %) | 0 | 0 | 0 | 0 / 4 | — |
| **Route R** | 30 x 20 | 286 (47 %) | 0 | décor | 0 | 2 / 4 | entrée → bouche de D : 14 pas ; point le plus éloigné : 33 pas |

Lecture : R est plus courte que la Route 102 (14 pas jusqu'à l'ouvrage contre 54 pour la traversée) et sa densité franchissable (47 %) se situe entre les Routes 102 et 103. Deux dresseurs sur 600 cases correspond à la densité de la Route 102 (4 sur 1000). D est volontairement plus petit que la Grotte Granite 1F.

## 4. Plan de cartes initial (historique, voir réalisation en section 8)

### Accès C — variante d'Oldale, aucune nouvelle carte

```
Oldale x: 15 16 17 18 19 | R x: 0 1 2
y 7      ## ## ## ## ##  |      ## ## (arbres)
y 8       .  .  .  .  .  |       .  .  .
y 9       .  .  O  .  .  |       .  .  .     O = habitante Odile (visible si pilot_step >= 1)
y 10      .  .  .  .  .  |       .  .  .
y 11      .  .  .  .  .  |       .  .  .
y 12     ## ##  .  ## ## |      ## ##
```

Plan initial : aucune tuile d’Oldale ne change ; une connexion `right` gardée vers R était envisagée. Le pack final utilise des déclencheurs et un warp, sans connexion ; habitante dont le flag de masquage est posé par `OldaleTown_OnTransition` tant que la mission n'est pas acceptée (motif vanilla : ce script déplace déjà des objets selon des flags, `data/maps/OldaleTown/scripts.inc:5-11`). Une ancienne sauvegarde de l'Acte I passe par ce script avant l'apparition des objets : l'habitante reste cachée.

### Route R (`EePassage`, produite en `ee-pack/1`)

```
   x 0         1         2
     012345678901234567890123456789
y 0  ##########a~~~~~~~~d##########
  1  ##########a~~~~~~~~d##########
  2  ######....a~~~~~~~~d........##
  3  ######.A..a~~~~~~~~d.....3..##
  4  ######....a~~~~~~~~d........##
  5  ######....::::::::::........##
  6  ######..<rrrrrrrrrrrr>..######
  7  ######..[RRRRRKRRRRRR]..######
  8  ........{bbbbbkbbbbbb}..######
  9  ....n...........t.......######
 10  ............................##
 11  ............................##
 12  ##..P.....####..........,...##
 13  ##........####..............##
 14  ##..,.....####........####..##
 15  ##........####........####..##
 16  ##.................1........##
 17  ##........,.................##
 18  ##############################
 19  ##############################
```

Légende : `#` arbre 2 x 2 ; `.` herbe 1 ; `,` fleurs 4 ; `~` eau 161, `a`/`d` bords 184/186 (bloquants) ; `:` berge 2 ; `r` `<` `>` crête 113/115/116 ; `R` `[` `]` parement 124/123/125 ; `b` `{` `}` pied 145/121/122 ; `K`/`k` entrée de l'ouvrage 159/167 (fermée en `/1`, warp vers D en `/2`) ; `A` repère A (panneau 3, (7,3)) ; `P` panneau d'accès (4,12) ; `n` (4,9) assistante ; `t` (16,9) technicien ; `1` T1 Campeur Mathis (19,16), regard ouest, portée 4 ; `3` T3 Pique-niqueuse Solène (25,3), regard sud, portée 3. Rosyères est à gauche des lignes 8–11.

Parcours : entrée ouest (y 8–11) → technicien et bouche de D (14 pas) ; berge ouest → repère A (11 pas) ; berge est → alcôve de T3 (facultative, 29 pas) ; boucle sud autour du bosquet → T1 (facultatif, 23 pas). `ee validate --tree` : 286 cases atteintes, 286 avec retour vers la sortie, aucun PNJ, panneau ou dresseur inaccessible. Le bassin est lisible depuis les deux berges, la digue cache l'intérieur. Le rendu voxel est plat : la copie d'arbre n'a pas de relief pour cette nouvelle carte (`relief_fixes`), à traiter avant revue visuelle.

Le raccourci R → C de la spec devient inutile : C est à 14 pas de la bouche de D, sans sens unique. L'annexe garde une sortie propre (voir ci-dessous).

### Donjon D — ouvrage, deux salles et passerelle haute (General + Cave, `ee-pack/2`)

```
   x 0         1         2
     012345678901234567890123
y 0  ########################
  1  #HHHHbHHHHHHHHHHHcHHHHH#
  2  #HHHHHHHHHHTHHHHHHHHHHH#
  3  #H####################H#
  4  #s#~~~~~~~~~~~~~~~~~~#s#
  5  #.#~~~~~~~~~~~~~~~~~~#.#
  6  #..#~~~~~~~~~~~~~~~~#..#
  7  #...#~~~~~~~~~~~~~~#ABC#
  8  #....##############....#
  9  #......#        #.....L#
 10  #......#        #......#
 11  #..E...#        #......#
 12  #......#        #......#
 13  ###M####################
```

- Salle 1 (ouest, élév. 3) : arrivée `E` (3,11) ; sortie `M` (3,13) = warp vers la bouche de R (14,8). Sortie toujours libre, avant ou après l'énigme.
- Passerelle haute `H` (élév. 4, lignes 1–2) atteinte par les escaliers `s` (1,4) et (22,4) ; elle longe le canal sans le traverser, donc elle ne dépend ni de l'eau ni des vannes. Repères B `b` (5,0) et C `c` (17,0) lus depuis la ligne 1. T2 technicien Hugo `T` (11,2) : combat de contrôle obligatoire pour passer à l'est, jamais pour revenir à `M`.
- Canal `~` : eau décorative bloquante. Salle 2 (est) : vannes `A` `B` `C` (19..21,7), commandes lues depuis la ligne 8. Trappe `L` (22,9) : eau bloquante tant que `pilot_puzzle` n'a pas le bit de verrou ; `setmetatile` en échelle (`MB_LADDER`, metatile Cave 575 relevé dans `GraniteCave_1F`) au chargement quand le verrou est posé.
- Palette Cave relevée sur `GraniteCave_1F` : sol 529 (`MB_CAVE`, élév. 3), parois 528/530/537–551 (col. 1), corniche 571 (`MB_JUMP_EAST`), échelle 575. Passerelle d'élévation 4 et escaliers : metatiles à relever dans `GraniteCave_B1F` (**NOT MEASURED**). L'eau réutilise 161/184/186 de General (primaire commun).

### Annexe basse (12 x 7, General + Cave)

```
     012345678901
y 0  ############
  1  #....~~~~..#
  2  #.L..~~~~..#
  3  #....~~~~.M#
  4  #..........#
  5  #.....P....#
  6  ############
```

`L` (2,2) échelle de retour vers D (22,9) ; `P` (6,5) appareil de mesure (événement de fond, puis éventuel objet `OBJ_EVENT_GFX_*` à choisir après revue : aucun sprite d'appareil vérifié). `M` (10,3) : sortie de décharge, warp à sens unique vers R (2,10), juste à côté de C. Le relevé (`pilot_surveyed`) n'est donné qu'à l'inspection de `P`.

### Laboratoire H — adaptateur sur `LittlerootTown_ProfessorBirchsLab`

Aucune tuile ni nouveau bâtiment. Seko (objet vanilla) reçoit une branche de dialogue par `pilot_step` : briefing et acceptation (transaction), attente, rapport et récompense (transaction unique). La mère, dans `LittlerootTown_BrendansHouse_1F` ou `…_MaysHouse_1F` selon le personnage, reçoit l'invitation après les événements post-Ligue. Ces deux points touchent des scripts vanilla : patch moteur minimal, dialogue d'origine inchangé.

### Contrôles de conception

- Impasses et verrous : sortie de D toujours à pied (`M`), passerelle indépendante de l'eau, T2 jamais entre le joueur et la sortie, annexe avec deux sorties. Aucun Surf, Coupe, Force ou Flash requis ; l'eau est bloquante partout.
- Énigme : 3 vannes, état initial `000`, solution unique `A=0, B=1, C=1` (masque `0b110`, A = bit 0) après les trois observations ; toute combinaison revient à `000` en une à trois actions ; verrou stocké hors des bits de vannes.
- Niveaux : `min(100, R+3/4/5)`. Le pack `/1` fige R = 60 (63 et 65) faute de niveau relatif.

## 5. Primitives envisagées initialement (historique)

| Primitive | Contrat minimal | Utilisé par |
| --- | --- | --- |
| `maps[]` (plusieurs cartes par pack) | cartes R, D, annexe ; tilesets par carte ; numéros dans `gMapGroup_Extended` | R, D, annexe |
| Warps appariés | `{x, y, dest_map, dest_warp}` avec contrôle de réciprocité ; warp d'**arrivée seule** autorisé (sens unique documenté) | R↔D, D↔annexe, annexe→R |
| Accès C envisagé | Connexion gardée proposée initialement ; non retenue dans le pack final. Le comportement du chargeur 3DS face aux voisins reste NOT MEASURED | C (Oldale → R) |
| Correctifs de scripts vanilla | ajout d'un `map_script` `ON_LOAD`/`ON_TRANSITION` ou d'une branche, sans retouche de dialogue existant | Oldale (habitante), maison du joueur (mère), laboratoire (Seko) |
| `setmetatile` conditionnel au chargement | liste `{x, y, metatile, collision, if}` exécutée en `ON_LOAD` (précédent `Route103_OnLoad`) | bouche de D (fermée/ouverte), trappe de l'annexe, eau drainée |
| Visibilité conditionnelle | `visible_if` → flag de masquage posé en `ON_TRANSITION` | habitante, technicien, assistante selon l'étape |
| Scripts d'interaction | conditions, `setflag`/`setvar`, `msgbox` par variante, animation simple ; accès typé au sidecar | vannes, repères (masque d'observations), appareil, Seko |
| Niveaux relatifs | `level: {ref_offset: k}` → `min(100, difficulty_ref + k)` à la génération de l'équipe ou à l'entrée en combat ; jamais recalculé ensuite | T1, T2, T3 |
| Victoires durables | clé de victoire distincte du flag natif de dresseur ; pas de réinitialisation par acte | T1–T3 |
| Corniches | `ledge` doit produire `collision 1` dans `map.bin` (le moteur ne déclenche le saut que sur une tuile bloquante : `src/field_player_avatar.c:705,749`) tout en restant franchissable dans le sens indiqué pour la validation | futures cartes |
| Rencontres optionnelles | aucune table par défaut ; DexNav « aucune table » | R, D |
| `MAPSEC` propre | entrée `region_map_sections` et texte « Passage du drainage » | R |

## 6. Risques historiques du plan initial

| Niveau | Risque | Preuve / suite |
| --- | --- | --- |
| P1 | Connexion `/1` permanente : accès possible avant la Ligue si ce pack est appliqué à un arbre distribué | Garde moteur (section 5) avant toute intégration hors copie de travail ; repli : option C |
| P1 | `ee build` échoue à l'édition de liens (6 symboles `CtrVideo_*` non définis) | `make.log` de la copie ; définitions absentes de l'arbre et du `android_port` de cette branche : écart de versions de l'outillage, hypothèse à confirmer par l'agent moteur |
| P2 | Numérotation des espèces du manifeste (nationale) différente des constantes internes | Section 2 |
| P2 | Relief voxel absent pour R ; passerelle de D non relevée dans `gTileset_Cave` | Section 4 |
| P3 | Rendu de la digue (bords de crête) à juger par un relecteur distinct puis sur console | Image 2D de travail |

## 7. Vérification historique du pack `/1`

- Extraction locale des `map.json`, `map.bin` et attributs de metatiles d'une copie de l'arbre ; analyse des bords et mesures par script Python (modèle statique ci-dessus).
- `ee validate tools/workshop/examples/passage --tree <copie> --strict` : PASS (MAX_MAP_DATA_SIZE lu, fenêtre 216 px x 2, 4 tuiles d'arête communes avec Oldale, 286 cases atteintes et 286 avec retour, graphe d'actes).
- `ee apply` sur la copie : PASS (dresseurs natifs 856 et 857 ; Oldale reçoit `MAP_EE_PASSAGE right 0`, Route 101 garde Aube).
- `ee build` : **FAIL** (édition de liens, voir Risques).
- `ee render-2d` et `ee render-voxel` : PASS ; images conservées hors dépôt.
- `python3 -I -m unittest discover -s tools/workshop/tests` : 107 tests OK.

À cette étape historique : exécution en jeu, sauvegarde/reprise, console et relecture distincte non faites. Voir le statut actuel en tête de document.

## 8. Portage `ee-pack/2` (3 décembre 2026)

### Palette Cave relevée (secondaire `gTileset_Cave`, attributs lus dans `metatile_attributes.bin`)

| Rôle | Metatile | Collision / élévation (usage vanilla mesuré) | Comportement |
| --- | --- | --- | --- |
| Sol bas | 513 | 0 / 3 | `MB_CAVE` |
| Plateau haut | 529 | 0 / 4 (814 cases vanilla) ; 1 / 0 = roche | `MB_CAVE` |
| Escalier entre niveaux | 516 | 0 / 0 (ShoalCave_LowTideInnerRoom (6,6), VictoryRoad_1F (0,19..21)) | `MB_NORMAL` |
| Pont (passerelle) | 699 / 700 / 701, 707 / 708 / 709 | 0 / 4 aux bouts, 0 / 15 au milieu (VictoryRoad_1F y 17–18) | `MB_CAVE` |
| Falaise sous plateau | 536 / 537 / 538 / 540 | 1 / 0 | — |
| Échelle (warp) | 575 | 0 / 3 | `MB_LADDER` |
| Sortie flèche sud (warp) | 572 | 0 / 0 | `MB_SOUTH_ARROW_WARP` |
| Eau de grotte | 368 (General) | posée 1 / 1 : ni Surf ni pêche | `MB_OCEAN_WATER` |

`GraniteCave_B1F` ne contient **ni passerelle ni escalier** : seulement sol 513, roche 528–547, sol fissuré 559 et échelles 573–575 ; les niveaux de grotte d'Emerald passent par 516 (élév. 0) et les ponts 699–709 (Route Victoire). Le relevé « NOT MEASURED » de la section 4 est clos par ces mesures.

### Ouvrage D réalisé (24 × 14)

```
y 0  WWWWWWWWWWWWWWWWWWWWWWWW      W roche, F falaise, . sol (3), : plateau (4)
y 1  WWWWbWWWW~~~~~~WWWcWWWWW      < = > [ - ] passerelle (4 / 15 / 4)
y 2  W::::::::<=T==>::::::::W      S escalier (0), ~ eau, M sortie, l trappe
y 3  W::::::::[----]::::::::W      b c repères B C (lus depuis y 2), T HUGO (élév. 4)
y 4  WFSFFFFFF~~~~~~FFFABCSFW      A B C commandes en x 18–20 (lues depuis y 5)
y 5…12  W........~~~~~~........W   salle ouest | canal | salle est ; trappe l (22,10)
y 13 WWWMWWWWWWWWWWWWWWWWWWWW      M (3,13) ↔ bouche de R (14,8)
```

Validation (`ee validate --tree --strict`, modèle d'élévation ; chiffres inchangés après le passage à l'accès par warp) : avant drainage 174 cases atteintes, toutes avec retour ; la salle est n'est atteignable que par escaliers et passerelle (test négatif : passerelle coupée → salle est inaccessible) ; après drainage 187 cases (passage bas y 11–12 + trappe en échelle). Annexe : 38 cases, deux sorties. Route R : aucune connexion ; 287 cases atteintes depuis la bouche de D, toutes avec retour ; 4 warps d'entrée, tous sous `FLAG_SYS_GAME_CLEAR` + acceptation.

### Écarts au plan des sections 4–5

- La passerelle **traverse** le canal (pont de la Route Victoire) au lieu de le longer ; elle relie les deux salles comme dans la spec et reste indépendante de l'eau.
- Annexe : la sortie de décharge mène à la bouche de D (14,8), pas à (2,10) : un warp d'arrivée seule sur l'herbe exigerait une primitive de plus.
- Accès C : **option C retenue pour le pack final** : aucune connexion ; `coord_events` à Rosyères (19, 8..11) actifs si `invite = 1`, warp vers R (1, y) seulement si `FLAG_SYS_GAME_CLEAR` + mission acceptée ; retour par `coord_events` de R (0, 8..11). FAIT (retour du coordinateur) : la conclusion initiale « échec du verrou avant la Ligue » était un **FAUX positif** issu d’une sauvegarde bricolée retirée. Le comportement du chargeur 3DS face aux voisins reste **NOT MEASURED** ; aucune cause n’est établie.
- Seko : branche ajoutée par crochet d'objet (repli sur le script vanilla), pas par patch de dialogue.

### Vérification exécutée (copie dédiée, `android_port` cohérent `dbc3432f`)

- `ee validate pack_v2.json --tree --strict` : code 0, avant et après `apply` (2 avertissements : ligne vanilla 250 px, patch 0091 absent avant apply).
- `ee apply --patches` ×2 : PASS, empreinte des fichiers modifiés identique (idempotent) ; dresseurs natifs 856–858 ; niveaux 203/204/205 dans `trainer_parties.h`.
- `ee_ids.py verify` : PASS (109 flags, 20 vars libres).
- Vanilla intact : layouts Rosyères, Route 101, laboratoire ; cartes Routes 101–103 et Aube identiques à l'arbre source ; dans cette version historique, Rosyères changeait par la connexion, l’objet Odile et deux lignes d’en-tête ; Route 101 garde `MAP_EE_AUBE left 6`.
- `ee build` : PASS, pak vérifié (blockdata des 3 cartes + Aube, 42 textes du pack présents, aucun absent).
- `render-2d` / `render-voxel` des 3 cartes : PNG hors dépôt. Voxel : rendu plat, sans hauteur de passerelle (relief **NOT MEASURED**).

### Vérification après correction de l'accès (copie neuve)

- `ee validate --strict` : code 0 avant et après `apply` ; « accès par 4 warp(s) scripté(s), tous sous FLAG_SYS_GAME_CLEAR + accepted ; aucune connexion de carte ».
- `ee apply` ×2 : PASS, empreinte identique ; `ee_ids.py verify` : PASS.
- Connexions de Rosyères et des Routes 101–103 identiques à l'arbre source (Route 101 garde `MAP_EE_AUBE left 6`) ; `EePassage` : `connections: []` ; aucune `map.json` vanilla ne cite `MAP_EE_PASSAGE`. En-tête de Rosyères : seul le crochet `ON_TRANSITION` (Odile).
- `ee build` : PASS (pak, 3 cartes + Aube, 42 textes, aucun absent). `render-2d` de R : PASS.
