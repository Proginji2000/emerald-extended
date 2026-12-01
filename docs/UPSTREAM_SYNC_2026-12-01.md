# Analyse amont et synchronisation — 1er décembre 2026

## Références revalidées
| Amont | Ancienne réf. | Réf. relue le 01/12 | Fait |
| --- | --- | --- | --- |
| Android `Cer0-D/emerald-android` `main` | `ba8ca267…` (0.5.0.3) | `59d27b4a8e5377834723e0cad3548fea0c51e139` (0.5.0.4) | inchangée depuis le 30/11 (lecture par le broker, `repo-fetch --upstream`) ; 40 fichiers, +6 414 / −140 |
| 3DS `ZallaxDev/emerald-3ds` `main` | — | `bcae4b70dac61419fc933084084469f6cfbe344b` = tag `v0.5.0` | `main` et `v0.5.0` identiques (page de comparaison) ; lecture web seule (le broker refuse ce dépôt, hors politique) |
| 3DS `integration` / `dev` (expérimental) | — | `ce24827221891ade83b3493c1e9582720e9658e5` (28/11) | 289 commits et 366 fichiers d'avance sur `main` ; **détail non lu** (page de comparaison expirée). Aucune branche nommée `dev/integration` |

## Android 0.5.0.4 (30 commits) : contenu utile
- Multiplayer sur la carte et combats coop contre dresseurs (`a0635ea`, `7b3bd6d`), présence réseau (`3ds_net_presence.h`) : piste de conception pour le DLC, **non validée comme exigence**.
- 50 personnes simultanées sur la carte, « sauvegardes restées vanilla » (`ef54f5c`), déplacements scriptés à 16 emplacements vanilla (`b4745fc`), PNJ des cartes voisines préchargés (`0c5f4c7`), sortie à droite sans rebouclage (`9a57a4f`) : pertinent pour les cartes de l'atelier.
- Vue large jusqu'à 24:9 (`2cefad6`), commandes à l'écran selon l'usage (`07de90f`), boîte de niveau (`cd21fea`), cercle de lumière des grottes en 2D (`375febb`), build Android 16 / exécution Android 12+ (`8a19858`).
- Patch ABI/Clang `patches/pokeemerald/0090-android-clang.patch` : +1 684 lignes. Tout arbre atelier doit l'appliquer.
- **Aucun changement** de `3ds_port/src/3ds_compat.c` : notre correctif de sauvegarde (`f0fc148`, `CtrSave_ReclaimForeign`) n'est ni en conflit ni redondant.

## Synchronisation (branche isolée, rien sur `main`)
Branche `sync/upstream-android-20261201` du fork `emerald-android` (worktree `emerald-android-wt/sync`), commit `dbc3432f`. Fusion de `59d27b4` dans `integration/ee-20261129` : **2 conflits**, résolus à la main :
- `3ds_port/src/3ds_extras.c` : bouton Multiplayer amont conservé, `SpeedHalvesText` du fork conservée (`SpeedText` en dérive) ;
- `README.md` : section du fork conservée, notes 0.5.0.4 reprises.
Compilation : **PASS** en WSL (`preflight_fr.sh --build`, 5 min 3 s), APK Dev 0.5.0.4, version code 50004, sortie 0. Non installé sur la Thor ; comportement à l'exécution NOT MEASURED.
Le dépôt `emerald-extended` a un historique filtré (hash différents) : la reprise se fera par patch ou cherry-pick depuis cette branche, jamais par fusion directe.

## 3DS (ZallaxDev) : lecture limitée
Notes `v0.5.0` : écran bas redessiné, sept langues (japonais, allemand, portugais brésilien), tracker Nuzlocke et aléatoire, météo 3D, générateurs voxel précompilés, vitesse de combat, plaques de cible en double combat, reset L+R+START+SELECT, licence CC BY-NC-SA 4.0 (**changement de licence : à vérifier avant toute reprise de code 3DS**). Sauvegarde, jour/nuit, multijoueur sans Bluetooth cité ; `integration` non analysé en détail.
**Décision :** pas de fusion 3DS ; reprendre uniquement ce qui est déjà porté sur Android (la parité Android est la référence), et lire `integration` fichier par fichier au besoin (conflits probables avec le fork).

## Par thème (état)
| Thème | Constat | Action |
| --- | --- | --- |
| Sauvegarde / compat FR | amont sans changement ; notre correctif intact | aucune |
| ABI / patch Clang | `0090` +1 684 lignes | appliquer via la sync ; rebuild atelier |
| Voxel / perf, UI double écran, commandes, PokéNav | améliorations Android 0.5.0.4 | à qualifier sur Thor après build |
| Jour/nuit | pas de changement amont mesuré | recette Thor (non mesuré) |
| Multijoueur | pistes uniquement | backlog, pas d'implémentation |
| Pipeline contenu | recette `gen_recipe` 3DS ; notre atelier produit un pak de dev | l'ajout de contenu à la recette reste non essayé |
| Actes II/III | cartes ≥ 1 000 slots / 50 objets : voir `ID_ALLOCATION.md` | ré-examiner avec `ef54f5c` |
