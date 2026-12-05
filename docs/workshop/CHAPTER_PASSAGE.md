# Chapitre pilote « Un passage à rétablir » — contenu atelier

Date : 3 décembre 2026 (révisé après recette console). Statut : **PARTIAL**. Pack `ee-pack/2` complet, validé (`--strict`), appliqué deux fois à l'identique et compilé (pak) sur une copie d'arbre FR WSL. Le chapitre n’est **pas qualifié jouable** : la recette console complète reste à faire. Sauvegarde/reprise, export et Thor : **NOT MEASURED**. Référence : [PILOT_CHAPTER_SPEC.md](../architecture/PILOT_CHAPTER_SPEC.md). Plan et mesures : [PASSAGE_LEVEL_DESIGN.md](PASSAGE_LEVEL_DESIGN.md).

## Fichiers (`tools/workshop/examples/passage/`)

| Fichier | Rôle |
| --- | --- |
| `pack_v2.json` | **pack du chapitre** (`ee-pack/2`) : 3 cartes, 4 adaptateurs, énigme, journal, récompense unique |
| `pack.json` | ancien pack `ee-pack/1` (route R seule, connexion **non gardée**) : gardé pour `test_passage.py` ; **ne plus l'appliquer** (P1) |
| `chapter.json` | manifeste V2 de conception (inchangé) |

Tests : `tools/workshop/tests/test_passage_v2.py` (21 tests) ; `test_passage.py` inchangé.

## FAIT — correction de toponymie

Mesuré dans l'arbre FR (`src/data/region_map/region_map_entries.h:10,16`) : `MAPSEC_OLDALE_TOWN` = **ROSYÈRES** ; **CLÉMENTI-VILLE** = `PETALBURG_CITY`. Les documents précédents nommaient Oldale « Clémenti-Ville » : c'est faux. Le raccordement reste sur Oldale (consigne, plan mesuré) ; les textes du pack disent « ROSYÈRES ». La spec (« sortie est de Clémenti, secteur route 102 ») visait peut-être Petalburg : **décision du coordinateur requise** (P2), sans effet sur la mécanique.

## Contenu du pack

| Élément | Réalisation |
| --- | --- |
| Invitation de la mère | 4 `coord_events` devant les portes des deux maisons ; `FLAG_SYS_GAME_CLEAR` et `VAR_LITTLEROOT_HOUSES_STATE_MAY >= 4` ; pose `invite=1` ; aucun dialogue vanilla touché |
| Seko (laboratoire) | **crochet d'objet** : le script de Birch (6,4) devient `EeQ_Passage_A3_Seko`, qui retombe sur `LittlerootTown_ProfessorBirchsLab_EventScript_Birch` sauf si : post-Ligue, invité, rapport non remis, scènes Johto (`VAR_DEX_UPGRADE_JOHTO_STARTER_STATE` 2 ou 5) non en cours, et (mission non acceptée ou relevé acquis). Briefing avec niveau repère `{STR_VAR_1}`, acceptation volontaire (R figé par `EeComputeDifficultyRef`), puis rapport |
| Accès C (Rosyères, bord est) | **aucune connexion de carte**. Quatre `coord_events` à Rosyères (19, 8..11), au bout du chemin vanilla, actifs seulement si `invite == 1` (posée par la mère après la Ligue) ; script sans `lockall` qui sort aussitôt si `FLAG_SYS_GAME_CLEAR` + `FLAG_EE_PASSAGE_ACCEPTED` est faux, sinon `warp MAP_EE_PASSAGE, 1, y` (fondu du `warp`). Retour : quatre `coord_events` de R (0, 8..11) → `warp MAP_OLDALE_TOWN, 19, y`. Habitante Odile (17,9) visible après acceptation |
| Route R `EePassage` 30 × 20 | technicien (variantes par étape), assistante (carnet), panneau (variante), repère A, T1 Campeur MATHIS (+3), T3 Pique-niqueuse SOLENE (+5), bouche de D (14,8) = warp |
| Ouvrage D `EeOuvrage` 24 × 14 | deux niveaux réels : sol bas (élév. 3), plateaux et passerelle haute (élév. 4, pont au milieu élév. 15), escaliers (élév. 0) ; T2 Expert HUGO (+4) sur la passerelle (objet élév. 4) ; repères B, C ; 3 commandes de vannes ; trappe (22,10) |
| Annexe `EeAnnexe` 12 × 7 | appareil (relevé unique, étape 4), échelle vers D, sortie de décharge à sens unique vers la bouche de D |
| Énigme | masque `vannes` (A bit 0) ; solution unique `110`, écrite C-B-A (C à gauche) : A fermée, B ouverte, C ouverte, ce que disent les repères A (« l'arrivée doit être fermée »), B (« la dérivation reste ouverte ») et C (« la décharge doit s'écouler »), vérifié sur appareil le 2026-12-04 ; observations `111` ; verrou `drained` ; drainage : trappe en échelle + passage bas (y 11–12) |
| Journal | carnet (étapes 0–5) lu auprès de l'assistante |
| Récompense | `reward` unique gardée par `reported`, contenu = annotation de carnet « Relevé du passage » (`carnet_5`), aucun objet ni Pokémon |
| Clés | flags `0x0100–0x010A`, vars `0x0100–0x0101` (+ `difficulty_ref` = `var:0x0004`) ; aucun recouvrement avec `quest_demo` (`0x0150+`) |

## Primitives ajoutées à `ee-pack/2` (minimum nécessaire)

- `access.via = "warp"` : accès par warp scripté seulement. Le validateur exige : aucune connexion (`attach`) dans tout le pack ; chaque `warp` d'un script d'adaptateur vers une carte du pack sous une condition qui exige chaque flag d'`open_if` (dont `FLAG_SYS_GAME_CLEAR`) ; au moins un tel warp vers la carte. `coord_events[].lock: false` : script sans `lockall`.
- `ee apply` réconcilie : retire les crochets `@ ee:hook <pack>` et les connexions vers les cartes du pack laissés par une version antérieure.
- **Retiré** : `attach[].gated` (haie + cases miroir + crochet `ON_LOAD` de garde). La conclusion initiale de son échec était un faux positif (voir ci-dessous).
- `adapters[].object_hooks` : redirection du script d'un objet vanilla, condition exigeant `FLAG_SYS_GAME_CLEAR`, repli `goto` vers le script d'origine.
- Modèle d'élévation dans l'atteignabilité (`ee_quest.reach_z`, règles d'`IsElevationMismatchAt`).
- Objets : `elevation` optionnelle ; warps fermés ouverts par `tile_rules` ; `reward.annotation`.
- `ee render-2d|render-voxel --map` pour un pack à plusieurs cartes.
- Correctif : `hook_on_transition` collait la ligne suivante de l'en-tête (`\s*$`) ; corrigé, testé.

## Recette console et limites de preuve

FAIT (retour du coordinateur) : la première conclusion « échec du verrou avant la Ligue » était un **FAUX positif**, issu d'une sauvegarde bricolée depuis retirée. Elle ne démontre pas que le verrou était franchissable.

FAIT : le pack final utilise un warp scripté, sans connexion de carte. Le validateur contrôle statiquement ses conditions d'entrée. Le comportement du chargeur 3DS face aux voisins reste **NOT MEASURED** ; aucune cause liée à ce chargeur n'est établie.

FAIT (retour du coordinateur) : le combat contre HUGO plante par **SIGSEGV dans `BeginAnim` au démarrage du combat**. L'analyse est en cours. Le chapitre n'est **pas qualifié jouable** avant une recette console complète.

RECOMMANDATION : poursuivre l'analyse du plantage puis effectuer la recette console complète, notamment l'accès et les sauvegardes. Une validation statique ou une compilation ne suffisent pas à qualifier le chapitre.

## NOT MEASURED / écarts

- Reste à mesurer en jeu : accès par warp, crochets `ON_LOAD`, passerelle (collisions par élévation, T2 sur le pont), animation de drainage, texte à l'écran.
- Sauvegarde/reprise par étape, transaction sidecar (non implémentée : état natif Gen III), export (P-11).
- Entrée par warp : fondu, puis arrivée en (1, y) ; retour en Rosyères (19, y), sur une case déclencheur (pas de redéclenchement à l'arrivée, à vérifier en jeu). Le bord est de Rosyères reste visuellement une haie (pas de chemin continu).
- Relief voxel : rendu plat (aucune entrée `relief_fixes` pour les nouvelles cartes) ; la passerelle n'a pas de hauteur visible en voxel.
- Visuel : le plateau haut de D réutilise la metatile de roche 529 (même image que les parois) ; lisibilité à juger.


## Dialogue de victoire de HUGO (EeOuvrage, 11,2) — transcription de référence

Relevé sur appareil (APK propre 0.5.0.4, captures v12 et v13 du 2026-12-04), source `pack_v2.json` (`t2_defaite`, `t2_apres`) :

1. Défaite (`t2_defaite`) : « Bon, tu sais t'y prendre. » / « Inspecte, mais prudemment. »
2. Après le combat (`t2_apres`, en parlant à HUGO) : « Les commandes sont en bas, » / « à l'est. Prudence. »

Les deux boîtes sont distinctes : la première suit le combat, la seconde est la réplique ordinaire. `chapter.json` ne porte que la première (`ee.pilote.dlg.t2_defaite`) ; `t2_apres` n'y figure pas (écart documenté, sans effet sur le jeu).
