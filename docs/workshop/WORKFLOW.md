# Atelier Extended : flux de travail des agents

Statut : tranche verticale mesurée le 2026-11-30 sur l'arbre FR (`BPEF`) de la machine WSL `p21-ubuntu`. Seule la carte pilote `aube` (route fictive à une carte) a été produite. Rien n'est testé sur Thor, 3DS ou émulateur : **NOT MEASURED**.

## Outil `ee` (`tools/workshop/ee.py`, Python 3 stdlib)

| Commande | Effet | Où |
|---|---|---|
| `ee new-map ID --out DIR [--tree T]` | crée `DIR/ID/pack.json` depuis le gabarit « route » ; avec `--tree`, calcule le décalage de connexion contre la carte voisine | partout |
| `ee validate PACK [--tree T] [--strict]` | contrôles du pack ; sans arbre, les contrôles qui lisent le moteur sont signalés `NOT MEASURED` (code 2 avec `--strict`) | partout |
| `ee prepare-tree --src BUILT --dst COPY` | copie de travail (mtimes conservés) + marqueur `.ee-workcopy` | WSL |
| `ee apply PACK --tree COPY` | écrit les données moteur dans la copie et lance `mapjson`/`jsonproc` de l'arbre | WSL |
| `ee build --tree COPY --repo REPO` | `android.mk romfs-data` (compile, lie, génère romfs, voxel) puis `staging.py pak` ; vérifie le pak | WSL |
| `ee render-2d PACK --tree COPY --out PNG` | aperçu 2D avec `voxel_art.Pair` (l'outil du projet), tuiles lues dans le `map.bin` de l'arbre | WSL |
| `ee render-voxel PACK --tree COPY --out PNG` | compile `voxel_mesh_dump` puis `voxel_scene.py view LAYOUT X,Y` | WSL |

`tools/workshop/ee_wsl.sh PACK_DIR 'COMMANDE' [--with-repo]` exécute une commande dans WSL via `tools/p21/wsl_run.sh` (variables `$PY $EE $PACK $TREE $REPO`). La copie de travail est `~/ee-work/tree`, créée au premier appel depuis `~/projects/emerald-android-dev/build/release-fr` (lecture seule). Exemple complet :

```sh
tools/workshop/ee_wsl.sh tools/workshop/examples/aube '$PY -I $EE validate $PACK --tree $TREE && $PY -I $EE apply $PACK --tree $TREE'
tools/workshop/ee_wsl.sh tools/workshop/examples/aube '$PY -I $EE build --tree $TREE --repo $REPO --out $HOME/ee-work/out --python $PY -j 16' --with-repo
tools/workshop/ee_wsl.sh tools/workshop/examples/aube '$PY -I $EE render-2d $PACK --tree $TREE --out $HOME/ee-work/out/aube-2d.png --python $PY; $PY -I $EE render-voxel $PACK --tree $TREE --out $HOME/ee-work/out/aube-voxel.png --python $PY'
```

## Format du pack (`ee-pack/1`)

Un dossier avec `pack.json` : `map` (nom `EeXxx`, id `MAP_EE_XXX`, layout en lignes ASCII + `legend` caractère vers metatile/collision/élévation), `attach` (carte voisine vanilla, direction relative à la nouvelle carte, décalage), `npcs`, `signs`, `trainers` (équipe, classe, textes), `warps`, `encounters.land` (12 emplacements), `dialogues` (pages de 2 lignes FR maximum) et `acts` (I, II, III). Les tuiles viennent des tilesets vanilla de l'arbre ; aucun asset nouveau.

## Ce que fait `ee validate` (mesuré)

- Structure, ids, plages, doublons, tuiles occupées, dialogues référencés.
- Taille de carte : `(w+15)*(h+14) <= MAX_MAP_DATA_SIZE` lu dans `include/fieldmap.h` (10240).
- Texte : largeur de la fenêtre de message lue dans `src/menu.c` (`sStandardTextBox_WindowTemplates` : 27 tuiles = 216 px, 4 tuiles = 2 lignes), largeurs de glyphes de `src/fonts.c`, encodage par `charmap.txt` FR ; tout caractère hors charmap est refusé.
- Constantes (espèce, sprite, classe, musique, MAPSEC) cherchées dans `include/`.
- Raccord de connexion : au moins une tuile franchissable commune avec la carte voisine, lue dans son `map.bin`.
- Accessibilité tuile par tuile depuis les entrées (graphe orienté, corniches à sens unique), retour vers une sortie depuis toute tuile atteinte (softlock), PNJ, panneaux, dresseurs, warps et hautes herbes atteignables ; puis le graphe d'actes I/II/III de `ee_validate.py`.

Limites : pas de simulation des capacités (Surf, Coupe), des flags, ni des comportements de tuile (eau, corniche réelle lue des attributs) ; le verrouillage par acte (`open: false`) est refusé car non implémenté.

## Intégration dans le moteur (`ee apply`)

Écrit, dans la copie : `data/layouts/<Nom>/{map,border}.bin` et `layouts.json` ; `data/maps/<Nom>/{map.json,scripts.inc}` ; `data/maps/map_groups.json` (groupe réservé `gMapGroup_Extended` = groupe 34, les groupes vanilla vont de 0 à 33) ; une ligne `.include` dans `data/event_scripts.s` ; dresseurs (`opponents.h`, `trainers.h`, `trainer_parties.h`) ; `src/data/wild_encounters.json` ; la connexion réciproque dans la carte voisine (ici `Route101/map.json`). Les textes sont encodés par la charmap en `.byte`, comme l'arbre le fait déjà. Puis `mapjson layouts|groups|map|event_constants` et `jsonproc` régénèrent les inclusions. L'application est idempotente (blocs `ee:begin/ee:end`, remplacement par id).

Plages natives réservées, vérifiées dans l'arbre : dresseurs 855 à 863 (`TRAINERS_COUNT` 855, `MAX_TRAINERS_COUNT` 864 ; le commentaire de `opponents.h` indique 9 emplacements avant débordement des flags de dresseurs) ; flags et variables `*_UNUSED_0x…` dont le seul mention dans `src/ data/ include/ 3ds_port/src` est leur `#define` (non utilisés par le pilote). Le registre (`<copie>/.ee/registry.json`) garde l'allocation, les ids virtuels de `DATA_CONTRACTS.md` et n'a pas de tombstone : **à ajouter avant tout usage multi-agents durable**.

## Règles de branche et de revue

- Une branche `work/ee-<sujet>-<date>` par lot, un worktree par branche ; un seul écrivain par pack.
- Le pack (`pack.json`) est la source versionnée ; la copie d'arbre, les paks, les PNG et toute donnée dérivée de la ROM restent dans WSL `~/ee-work` et ne sont jamais commités. La ROM n'est ni copiée ni exposée.
- Avant revue : `python3 -I -m unittest discover -s tools/workshop/tests` ; `ee validate --tree` sans erreur ni `NOT MEASURED` non justifié ; `apply` + `build` + `render-2d` réussis, rapport avec les sorties réelles.
- Relecture par un agent différent du concepteur (charte `EMERALD_EXTENDED_LEVEL_DESIGN.md`), puis qualification Thor ; une compilation réussie ne valide pas le level design.
- GitHub uniquement par le coordinateur (broker) ; les agents ne poussent pas.

## Limites connues (voir aussi TOOLING_AUDIT.md)

- Le pak produit est un pak de **développement** : la recette (`gen_recipe.py`) du chemin de distribution reconstruit les données depuis la ROM du joueur, qui ne contient pas la nouvelle carte ; l'ajout de contenu neuf à la recette n'est pas essayé (NOT MEASURED).
- Le nom affiché de la carte réutilise un `MAPSEC` vanilla (`MAPSEC_ROUTE_101`) ; un nouveau nom FR demande une entrée `region_map_sections` et ses tables de textes.
- Ni sauvegarde, ni exécution du jeu, ni Thor : aucune vérification d'exécution.

## ee-pack/2 (chapitres de quête) — 2026-12-02

`ee validate|apply|build` acceptent aussi `ee-pack/2` (voir `WORKFLOW_CONTENT.md`, `QUEST_MECHANISMS.md`, `NATIVE_ID_AUDIT.md`). `ee apply` prend `--patches <dépôt>/patches/pokeemerald` pour poser le patch 0091 (niveaux relatifs) dans la copie. Mesuré sur une copie dédiée : `quest_demo` validé (`--strict`, code 0), appliqué deux fois à l'identique, compilé (`ee build`, pak vérifié : layouts des deux cartes et textes présents). **Attention** : `ee build --repo` doit pointer un `android_port` du même âge que le `3ds_port` de l'arbre ; avec l'`android_port` de la branche d'intégration actuelle, l'édition de liens échoue sur 6 symboles `CtrVideo_*` absents de l'arbre (sans lien avec l'atelier). Jeu, sauvegarde/reprise, Thor : NOT MEASURED.
