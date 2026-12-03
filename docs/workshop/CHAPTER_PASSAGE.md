# Chapitre pilote « Un passage à rétablir » — contenu atelier

Date : 3 décembre 2026. Statut : **PARTIAL**. Pack `ee-pack/2` complet, validé (`--strict`), appliqué deux fois à l'identique et compilé (pak) sur une copie d'arbre FR WSL. Jeu, sauvegarde/reprise, export et Thor : **NOT MEASURED**. Référence : [PILOT_CHAPTER_SPEC.md](../architecture/PILOT_CHAPTER_SPEC.md). Plan et mesures : [PASSAGE_LEVEL_DESIGN.md](PASSAGE_LEVEL_DESIGN.md).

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
| Accès C (Rosyères, bord est) | connexion `right` → `MAP_EE_PASSAGE`, **gardée** : haie 2 × 4 (x 0–1, y 8–11 de R) bloquante dans le layout ; R l'ouvre en `ON_LOAD` ; Rosyères l'ouvre dans sa grille (x 20–21, y 8–11, hors de ses 20 colonnes) par un crochet `ON_LOAD`, seulement si `FLAG_SYS_GAME_CLEAR` et mission acceptée. Habitante Odile (17,9) visible après acceptation |
| Route R `EePassage` 30 × 20 | technicien (variantes par étape), assistante (carnet), panneau (variante), repère A, T1 Campeur MATHIS (+3), T3 Pique-niqueuse SOLENE (+5), bouche de D (14,8) = warp |
| Ouvrage D `EeOuvrage` 24 × 14 | deux niveaux réels : sol bas (élév. 3), plateaux et passerelle haute (élév. 4, pont au milieu élév. 15), escaliers (élév. 0) ; T2 Expert HUGO (+4) sur la passerelle (objet élév. 4) ; repères B, C ; 3 commandes de vannes ; trappe (22,10) |
| Annexe `EeAnnexe` 12 × 7 | appareil (relevé unique, étape 4), échelle vers D, sortie de décharge à sens unique vers la bouche de D |
| Énigme | masque `vannes` (A bit 0) ; solution unique `110` après observations `111` ; verrou `drained` ; drainage : trappe en échelle + passage bas (y 11–12) |
| Journal | carnet (étapes 0–5) lu auprès de l'assistante |
| Récompense | `reward` unique gardée par `reported`, contenu = annotation de carnet « Relevé du passage » (`carnet_5`), aucun objet ni Pokémon |
| Clés | flags `0x0100–0x010A`, vars `0x0100–0x0101` (+ `difficulty_ref` = `var:0x0004`) ; aucun recouvrement avec `quest_demo` (`0x0150+`) |

## Primitives ajoutées à `ee-pack/2` (minimum nécessaire)

- `attach[].gated` : connexion vers une carte vanilla fermée par les tuiles de la `tile_rule` d'`access` ; contrôle d'atteignabilité : verrou fermé, **aucune** tuile du pack atteignable depuis la carte vanilla ; tuiles miroir hors des bornes vanilla (sinon refus) ; côté droit/bas de la carte vanilla seulement.
- `adapters[].object_hooks` : redirection du script d'un objet vanilla, condition exigeant `FLAG_SYS_GAME_CLEAR`, repli `goto` vers le script d'origine.
- Modèle d'élévation dans l'atteignabilité (`ee_quest.reach_z`, règles d'`IsElevationMismatchAt`).
- Objets : `elevation` optionnelle ; warps fermés ouverts par `tile_rules` ; `reward.annotation`.
- `ee render-2d|render-voxel --map` pour un pack à plusieurs cartes.
- Correctif : `hook_on_transition` collait la ligne suivante de l'en-tête (`\s*$`) ; corrigé, testé.

## NOT MEASURED / écarts

- Jeu sur console ou émulateur : ouverture effective de la haie, crochets `ON_LOAD`, passerelle (collisions par élévation, T2 sur le pont), animation de drainage, texte à l'écran.
- Sauvegarde/reprise par étape, transaction sidecar (non implémentée : état natif Gen III), export (P-11).
- Avant la Ligue, la carte R est chargée comme voisine de Rosyères (blocs copiés, aucun accès) : P-01 « aucun ID Extended chargé » n'est pas tenu au sens strict.
- Relief voxel : rendu plat (aucune entrée `relief_fixes` pour les nouvelles cartes) ; la passerelle n'a pas de hauteur visible en voxel.
- Visuel : le plateau haut de D réutilise la metatile de roche 529 (même image que les parois) ; lisibilité à juger.
