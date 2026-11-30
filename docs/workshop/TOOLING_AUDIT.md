# Audit d'outillage Emerald Extended

Date : 2026-11-29. Périmètre : lecture du dépôt et recherche publique sans installation ni accès à GitHub. Les exécutables Porymap, Poryscript, mGBA, Aseprite, LibreSprite, Tiled, mid2agb et aif2pcm sont absents du PATH ; leurs versions locales sont **NOT MEASURED** ; les versions publiées ci-dessous ne sont pas des versions installées ni approuvées. Aucun outil externe n'a été exécuté. Les verdicts sont des recommandations conditionnelles, pas une qualification.

## Faits : chaîne réelle

- `upstream.lock` épingle pokeemerald au commit `76463dac15cad36aca5e2b3f6366abf9e53f814f`, agbcc séparément, Python 3.13 et Pillow 12.3.0 pour les builds de release. L'arbre upstream construit n'est pas présent dans ce worktree ; ses constantes et licences détaillées ne sont donc pas inspectables ici. Le verrou par défaut cite la ROM USA/Europe ; `3ds_port/src/3ds_data.c` traite aussi BPEF avec une identité FR distincte.
- `tools/port_common/gen_map_data.py` transforme les blocs `map.bin`/`border.bin` en `maps/layouts.bin` et descripteurs. `3ds_port/src/3ds_map_loader.c` les charge via `CtrData_Open` ; `gMapGroups[group][num]` fournit les headers assemblés, avec événements, scripts et connexions. Sur 64 bits, des copies natives adaptent les pointeurs. Il existe des limites de capacité internes ; il faut mesurer leur marge avant agrandissement.
- `3ds_port/src/3ds_script_loader.c` charge `scripts/scripts.bin`, `sound/songs.bin` et `gamedata/gamedata.bin` dans des zones réservées, avec relocalisations liées à l'édition de liens. Les événements, textes et tables en lecture seule appartiennent au bundle gamedata ; les données de dresseurs y relèvent de cette chaîne de données liées, pas d'un fichier JSON indépendant. Le placement exact de `gTrainers` dans un ELF de build est **NOT MEASURED** faute d'ELF. Les rencontres sont parcourues via `gWildMonHeaders`, notamment dans `3ds_port/src/3ds_bottom_ui.c`.
- `3ds_port/src/3ds_data.c` sélectionne fichiers de développement, RomFS ou pak ; ce dernier vérifie identité ROM et ABI. `android_port/android.mk` reprend les sources partagées et `android_port/src/android_fs.c` traduit les chemins `romfs:/` et `sdmc:/`. Les différences de plateforme et de liens imposent une qualification sur les deux cibles.
- `builder/emerald3ds_builder/recipe.py`, `tools/gen_recipe.py` et `docs/ASSET_PIPELINE.md` décrivent les opérations de reconstruction depuis la ROM du joueur, les littéraux encadrés et les contrôles CRC. `vtree.py` reconstruit une vue des cartes depuis les structures ROM pour les générateurs voxel ; `voxel.py` ou les programmes précompilés construisent les fichiers voxel. Une nouvelle carte, de nouvelles tables, relocalisations, ABI et données propres nécessitent une chaîne de build et une recette adaptées ; leur acceptation n'est pas démontrée par l'existence du pak. Ne pas contourner les contrôles de provenance ou de CRC.

## Outils candidats

| Outil | Rôle ; version réelle disponible | Licence exacte ou limite | Compatibilité avec notre moteur ; verdict |
|---|---|---|---|
| Porymap | Édition de cartes, événements et connexions pour des arbres de décompilation. Version locale et publiée retenue : NOT MEASURED. | LGPL-3.0 selon [fiche du projet](https://hysenlabs.com/projects/huderlem-porymap) ; suffixe only/or-later à vérifier sur le fichier de licence de la version épinglée. | **Adapter** : travailler sur l'arbre upstream construit, puis régénérer bundles, ABI et recette. Tester les champs/événements et sorties ; aucune importation directe dans le pak. |
| Poryscript | Langage de scripts compilé en sources de décompilation. Version locale/pinnée : NOT MEASURED. | MIT, selon [fiche Poryscript](https://recompsoftware.com/p/poryscript/), à confirmer sur le texte exact de la version retenue. | **Adapter** : compiler, assembler et relocaliser avec les macros du commit épinglé. Vérifier encodage FR, contrôle de flux et emplacement des symboles. |
| PKHeX.Core | Analyse locale de sauvegardes et légalité. Version installée : NOT MEASURED ; paquet public [26.10.18](https://www.nuget.org/packages/PKHeX.Core/), .NET 10. | GPL-3.0-or-later, métadonnées du paquet cité. | **Réutiliser séparément après qualification** : l'outil examine une copie de sauvegarde compatible, pas le sidecar ni la provenance réelle. Étudier les obligations de distribution avant intégration de bibliothèque. Cas positifs/négatifs et aller-retour réel requis. |
| mGBA | Exécution d'une build GBA et inspection de sauvegardes. Local : NOT MEASURED ; version publiée [0.10.5](https://mgba.io/downloads.html). | [MPL-2.0](https://mgba.io/faq.html). | **Réutiliser pour référence GBA**, si une build autorisée existe. Ne lance pas directement les exécutables natifs Android/3DS ; compléter par tests natifs et matériel. |
| pokeemerald-expansion | Base alternative et idées de mécaniques. Version locale/pinnée : NOT MEASURED. | Licence exacte de la version et de chaque contribution : **NOT MEASURED** ; contenu hérité non relicencié par défaut. | **Écarter comme remplacement global** : ABI, tables, scripts, règles Gen III, sauvegardes et recettes divergent potentiellement. Étudier une idée isolée seulement après provenance, droits et tests. |
| Aseprite | Pixel art et animation. Version locale/pinnée : NOT MEASURED. | [Aseprite EULA](https://www.aseprite.org/faq/) pour la version actuelle ; pas GPL, redistribution du programme restreinte. | **Adapter** : exporter des créations originales et convertir dimensions, palettes, transparence et format moteur ; valider les droits des créations et les rendus 2D/voxel. |
| LibreSprite | Alternative pour sprites. Version locale/pinnée : NOT MEASURED. | [GNU GPL version 2](https://libresprite.github.io/) ; suffixe exact à vérifier sur la version retenue. | **Adapter** avec les mêmes conversions et contrôles d'assets. Ne pas supposer une parité fonctionnelle avec Aseprite. |
| Tiled | Maquettes de cartes et couches. Version locale : NOT MEASURED ; version publique [1.12.2](https://www.mapeditor.org/news.html). | [GPL v2](https://discourse.mapeditor.org/t/can-i-provide-a-download-link-on-my-own-web-site/7700), suffixe exact à vérifier sur la version retenue. | **Adapter** seulement avec convertisseur explicite : metatiles, niveaux, collisions, événements, coordonnées et connexions vers les formats décompilation. |
| mid2agb | Conversion MIDI vers pistes MP2K ; `3ds_port/full.mk` délègue au Makefile upstream et à `midi.cfg`. Version locale : NOT MEASURED. | Licence exacte de l'outil présent au commit épinglé : **NOT MEASURED**, source upstream absente. | **Réutiliser sous réserve** : compiler une musique originale, reconstruire `sound/songs.bin`, relocalisations et recette, écouter sur les deux cibles. |
| aif2pcm | Conversion d'échantillons AIFF vers PCM. Version locale : NOT MEASURED ; non trouvé dans le worktree. | Licence exacte de l'instance upstream : **NOT MEASURED**. | **Adapter sous réserve** : vérifier format, taux, boucle et contraintes MP2K, puis pipeline échantillons/gamedata ; chaîne exacte non inspectable ici. |
| Générateurs et diagnostics voxel du dépôt | `gen_voxel_{buildings,relief,trees,regions,sign_masks}.py`, `voxel_scene.py`, `voxel_view_scan.py`, contrôles dans `docs/VOXEL_GUIDE.md` et `docs/VOXEL_MOUNTAINS.md`. Version : état du worktree basé sur `b8797fbf68d3`. | `LICENSE-PORT.md` : CC BY-NC-SA 4.0 pour le code original du port, sauf exceptions et tiers ; `3ds_port/src/voxel/NOTICE.md` précise les éléments MIT dérivés. Les données du jeu ne sont pas relicenciées. | **Réutiliser et adapter** : mêmes entrées de carte/tileset, précompilation et comparaisons ; contrôler coutures, collisions, caméras, relief et rendu sur cibles. |

## Pipeline et portes de validation recommandés

1. Épingler version, hash et licence de chaque outil dans un environnement isolé. Garder les sources et créations protégées hors des livrables publics. Étudier les licences au niveau du fichier avant réutilisation ; les mentions NOT MEASURED bloquent la distribution de l'outil concerné.
2. Créer un manifeste original et son graphe d'états ; réserver des identifiants virtuels. Mesurer des références vanilla localement, sans les publier. Faire relire le level design par une personne ou un agent distinct, conformément à la charte du projet.
3. Produire cartes, événements, scripts, textes FR, dresseurs et rencontres dans une représentation source reproductible ; convertir vers la décompilation épinglée. Générer données 2D/audio et voxel ; comparer les sorties, inspecter collisions, warps et rendus, y compris coutures. Ce dépôt ne dispose pas encore du convertisseur du manifeste vers le jeu.
4. Reconstruire et contrôler les bundles et leurs relocalisations, l'ABI, les recettes FR et CRC, puis tester Android et 3DS ; comparer le comportement avant/après. Un passage isolé de `ee_validate.py` ne constitue pas une qualification de build.
5. Sur copies de sauvegardes appartenant au joueur, qualifier sauvegarde/reprise, interruption, export vanilla depuis une position sûre, reprise, retour arrière et absence/corruption de sidecar ; comparer checksums, équipe, inventaire, flags, RTC et éviter duplication. Vérifier légalité Gen III et PKHeX sur cas positifs et négatifs, puis tests réels requis par `docs/EMERALD_EXTENDED_COMPATIBILITY.md`. Aucun de ces tests n'a été effectué ici.

## Mesures réseau du 29/11/2026 (API GitHub depuis WSL ; champ `license` détecté par GitHub, à confirmer par lecture du fichier LICENSE avant tout réemploi)
| Dépôt | Licence détectée | Dernière release |
| --- | --- | --- |
| huderlem/porymap | LGPL-3.0 | 6.3.1 |
| huderlem/poryscript | MIT | 3.6.1 |
| pret/pokeemerald | aucune détectée | aucune |
| rh-hideout/pokeemerald-expansion | aucune détectée | expansion/1.17.2 |
| mgba-emu/mgba | MPL-2.0 | 0.10.5 |
| kwsch/PKHeX | NOASSERTION (multi-fichiers) | 26.10.18 |
| mapeditor/tiled | NOASSERTION (multi-licences) | v1.12.2 |
| LibreSprite/LibreSprite | GPL-2.0 | v1.3 |
| aseprite/aseprite | aucune détectée (licence propriétaire/EULA) | v1.3.18.6 |

« aucune détectée » et « NOASSERTION » signifient NOT MEASURED, jamais « libre ». Outils utilisés hors moteur (éditeurs, génération de données) : pas de redistribution dans l'APK ; tout code ou donnée issu de pokeemerald reste à qualifier avant publication.

## Mesures du 2026-11-30 (chaîne `ee`, arbre FR de WSL `p21-ubuntu`)

Faits mesurés, voir `WORKFLOW.md` :

- L'arbre FR construit (`~/projects/emerald-android-dev/build/release-fr`, pokeemerald `76463da`) contient `tools/mapjson/mapjson`, `tools/jsonproc/jsonproc`, `tools/preproc/preproc`, 523 entrées dans `data/maps` et 34 groupes de cartes (0 à 33) ; `MAP_GROUPS_COUNT` passe à 35 avec le groupe `gMapGroup_Extended`.
- Dresseurs : `TRAINERS_COUNT 855`, `MAX_TRAINERS_COUNT 864` (`include/constants/opponents.h`).
- Fenêtre de message : `sStandardTextBox_WindowTemplates`, 27 tuiles x 4 tuiles (`src/menu.c`) ; `MAX_MAP_DATA_SIZE 10240` (`include/fieldmap.h`).
- Porymap, Poryscript et mGBA : toujours NOT MEASURED ; `ee apply` n'en utilise aucun : il écrit les JSON et `.inc` que `mapjson`/`jsonproc` de l'arbre consomment.
- Chaîne `ee apply` puis `ee build` (`android_port/android.mk romfs-data`, `staging.py pak`) exécutée avec succès sur la carte pilote : le pak de développement contient le `map.bin` et les textes encodés (`scripts/scripts.bin`).
- Écart non résolu : la plus longue ligne de texte vanilla mesurée par `ee` (250 px sur 4356 chaînes) dépasse la fenêtre de 216 px ; la cause (chaînes non-dialogue, codes de contrôle) n'est pas identifiée. `ee validate` garde donc 216 px comme limite et signale l'écart.
