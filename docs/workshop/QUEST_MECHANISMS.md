# Mécanismes Emerald réutilisés par l'atelier (ee-pack/2)

Date : 2 décembre 2026. Relevé sur l'arbre FR préparé (amont `76463dac`, patchs du dépôt appliqués). Les numéros de ligne valent pour cet arbre ; ils bougent si la série de patchs change. Principe : **aucune primitive inventée quand le moteur en a une** ; l'atelier compile des actions déclaratives vers ces macros et ne crée qu'un `special` C (patch 0091) pour la difficulté.

## Commandes de script (macros `asm/macros/event.inc`)

| Action atelier | Macro(s) Emerald | Définition |
|---|---|---|
| `set` / `clear` / `toggle` | `setflag`, `clearflag`, `goto_if_set` | `event.inc:298`, `:304`, `:1753` |
| `setvar` / `addvar` / `step` | `setvar`, `addvar` | `event.inc:148`, `:158` |
| conditions `flag`, `var`, `mask`, `all`, `any`, `not` | `goto_if_set/unset`, `goto_if_eq/ne/lt/ge/gt/le` | `event.inc:1748`, `:1753`, `:1782`, `:1794` |
| `call` (script nommé, sans boucle) | `call` / `return` | `event.inc:25`, `:20` |
| `msg`, `ask` | `msgbox` (`MSGBOX_NPC/SIGN/DEFAULT/YESNO/AUTOCLOSE`) | `event.inc:1896`, constantes `:1884-1888` |
| verrous de script | `lock`/`faceplayer`/`release`, `lockall`/`releaseall` | `event.inc:863`, `:873` |
| `setmetatile`, `refresh_tiles`, `redraw` | `setmetatile` + `special DrawWholeMapView` | `event.inc:1305` ; `data/specials.inc:157` ; `src/fieldmap.c:964` (`MapGridSetMetatileIdAt`), `src/field_camera.c:183` |
| `sound` | `playse` + `waitse` | `event.inc:334`, `:340` |
| `reward` | `giveitem` (+ `Common_EventScript_ShowBagIsFull` si sac plein), `addmoney` | `event.inc:1905`, `data/event_scripts.s:696`, `event.inc:1180` |
| `battle` (scénarisé) | `trainerbattle_single …, event_script` (continue après victoire ou si déjà battu) | `event.inc:748` |
| `warp` | `warp` + `waitstate` | `event.inc:432` |
| `buffer_number`, `buffer_text`, `difficulty_preview` | `buffernumberstring`, `bufferstring` (`STR_VAR_1..3` = `charmap.txt:339-341`) | `event.inc:1090`, `:1104` |
| `hide` / `show` / `move_object` | `removeobject`/`addobject` + flag de masquage, `setobjectxy`/`setobjectxyperm` | `event.inc:630`, `:644`, `:656`, `:822` |
| `difficulty_freeze` | `special EeComputeDifficultyRef` + `copyvar` | patch 0091 ; `event.inc:172` |

## Scripts de carte et déclencheurs

- En-tête `map_script TYPE, script` et tables `map_script_2 var, valeur, script` : `asm/macros/map.inc:10`, `:16` ; types `MAP_SCRIPT_ON_LOAD=1`, `ON_FRAME_TABLE=2`, `ON_TRANSITION=3` (`include/constants/map_scripts.h:39-41`). Exécution : `src/script.c:295` (recherche de la première entrée du type), `:361` (ON_LOAD), `:366` (ON_TRANSITION), `:386` (ON_FRAME).
- **ON_LOAD** : l'atelier y pose `call <Carte>_EventScript_EeTiles`, qui rejoue les `tile_rules` (les `setmetatile` ne sont pas sauvegardés, l'état vient des flags). Précédent vanilla : `data/maps/LittlerootTown_BrendansHouse_1F/scripts.inc` (ON_LOAD + `setmetatile` des cartons), `data/maps/Route103/scripts.inc:12` (ouverture conditionnée par `FLAG_SYS_GAME_CLEAR`).
- **ON_TRANSITION** : visibilité des objets (`visible_if`) par `setflag/clearflag` du flag de masquage avant l'apparition des objets ; les objets dont le flag est posé ne sont pas créés (`src/event_object_movement.c:1831`, `:1934`).
- **ON_FRAME_TABLE non utilisé** : un script ON_FRAME dont la condition reste vraie se relance à chaque image (`src/field_control_avatar.c:158`) ; l'atelier lui préfère les déclencheurs de coordonnées.
- **coord_event** : `asm/macros/map.inc:68`, déclenché à l'entrée sur la tuile si `var == valeur` (`src/field_control_avatar.c:513`, `:921`). L'atelier prend `VAR_TEMP_1 == 0` dans ses cartes, et une var du pack dans les adaptateurs (jamais une var vanilla). Précédent vanilla dans la maison : déclencheur sur la porte `(8,8)` de `LittlerootTown_BrendansHouse_1F/map.json`.

## Progression post-Ligue (primitive a)

- `FLAG_SYS_GAME_CLEAR` = `SYSTEM_FLAGS + 0x4` (`include/constants/flags.h:1354`) ; posé par `special GameClear` à la fin du Panthéon (`data/maps/EverGrandeCity_HallOfFame/scripts.inc:45-54`, `data/specials.inc:287`). C'est le flag lu par le jeu pour tout le post-game (`data/scripts/prof_birch.inc:3`, `data/maps/Route103/scripts.inc:12`, `data/maps/SlateportCity_Harbor/scripts.inc:9`). `FLAG_IS_CHAMPION` (`flags.h:1387`, posé `data/scripts/hall_of_fame.inc:3`) est commenté « lié au link » : non retenu.
- Fin des événements post-Ligue d'origine : `VAR_LITTLEROOT_HOUSES_STATE_MAY` passe à 3 au Panthéon (`hall_of_fame.inc:44`), à 4 après la scène Passe Bateau / reportage Latias-Latios (`data/scripts/players_house.inc:478`), à 5 en sortant (`data/maps/LittlerootTown/scripts.inc:43`, `:69`). L'invitation de la mère attend `>= 4` : elle ne coupe ni ne remplace ces scènes ni leurs textes.
- **Invitation additive** : quatre `coord_event` ajoutés devant les portes des deux maisons (`(8,7)`, `(9,7)` et `(1,7)`, `(2,7)`, tuiles libres mesurées), gardés par une var du pack ; aucun dialogue vanilla modifié.
- **Verrou d'acte réel** : tuiles bloquantes dans le layout de la nouvelle carte (vestibule puis barrière) et `setmetatile` à la charge de carte (ON_LOAD) seulement si `open_if` est vrai (`FLAG_SYS_GAME_CLEAR` + acceptation). Choix : sûr par défaut (sans script, c'est fermé), aucune carte vanilla touchée, même mécanisme que le jeu. Un warp masqué exigerait une tuile de porte dans une carte vanilla et un crochet ON_LOAD sur celle-ci. Limite : le vestibule de la nouvelle carte reste visitable avant la Ligue (bandeau de nom affiché) ; la zone, elle, ne l'est pas (vérifié statiquement).

## Adaptateur de lieu vanilla (primitive e)

- Ajouts seulement dans `map.json` (objets à `local_id` `LOCALID_EE_<PACK>_*`, panneaux, déclencheurs), retirés puis remis à l'identique à chaque `apply`.
- Visibilité conditionnelle sur une carte vanilla : la ligne `map_script MAP_SCRIPT_ON_TRANSITION, X` est redirigée vers une enveloppe `call <partie atelier>` puis `goto X` (le script d'origine finit par `end`, il ne peut pas être appelé par `call`). Marqueur `@ ee:hook <pack> orig=X` pour la ré-application. Laboratoire de Seko : `data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc:2`.

## Dresseurs, flags de victoire et difficulté

- Flag de victoire natif = `TRAINER_FLAGS_START + id` (`src/battle_setup.c:1248`, `:1289`) ; 9 emplacements libres après `TRAINERS_COUNT` (`include/constants/opponents.h:863-868`). Chaque dresseur du pack reçoit un ID neuf, donc une clé de victoire distincte des dresseurs vanilla.
- Niveau relatif `min(100, R+k)` : patch `patches/pokeemerald/0091-ee-relative-trainer-levels.patch` (niveau ≥ 200 = relatif ; lecteurs `src/battle_main.c` création d'équipe, `src/battle_script_commands.c` prime, `src/battle_setup.c` somme des niveaux de transition) ; `special EeComputeDifficultyRef` (médiane des trois plus hauts niveaux non-œufs ; deux membres : moyenne arrondie au supérieur ; aucun : 0 → refus). R est figé dans `VAR_EE_DIFFICULTY_REF` (var native `0x409B`) à l'acceptation, jamais recalculé.

## Patchs du dépôt pris en compte

- `0016-repel-prompt.patch:50-51` : `VAR_LAST_REPEL` = `0x404E` (exclu).
- `0006-quick-ball.patch:44` : `VAR_QUICK_BALL_LAST` = `0x40F7` (exclu).
- `0005-port-hooks.patch:10689-10690` : boîte de texte 27 × 4 tuiles, mesurée aussi dans `src/menu.c:93` (216 px, 2 lignes) par `ee validate --tree`.
- `0090-android-clang.patch:688-692` : accès des vars via `gSaveBlock1Ptr->vars[id - VARS_START]` ; aucune var hors `VARS_END` n'est utilisée.

## Ce qui n'existe pas nativement (écarts déclarés)

- Opérations binaires sur une var : absentes des scripts ; un « masque » est un groupe de flags (bit i = i-ème flag).
- Journal persistant : pas d'écran natif ; l'atelier compile un script « carnet » lu sur un objet, alimenté par l'étape (var) et les flags. Le sidecar de `SAVE_MIGRATIONS.md` (transaction save + progression) **n'est pas implémenté** : l'état vit dans la sauvegarde Gen III native (flags/vars inutilisés), écrit par la sauvegarde normale du jeu, sans transaction multi-fichiers ni historique.
