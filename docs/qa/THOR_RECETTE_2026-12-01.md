# Recette physique AYN Thor — 1er décembre 2026 (partielle, suite du 30 novembre)

Console `a83d49c2` (ADB 5038), paquet `com.cer0.emerald.dev`, APK installé SHA-256 `b59519b2…dce` (build du correctif `f0fc148` ; `df4068c` n'ajoute que des outils, aucune recompilation nécessaire). Officiel `com.cer0.emerald` non touché. ROM FR (SHA-1 `ca666651…d0`) poussée dans `files/roms/` du Dev. Autorisation : celle du 30/11 (installation et recette Dev).

## Résultats mesurés
| Contrôle | Résultat | Preuve |
| --- | --- | --- |
| Hypothèse « propriétaire étranger » (EE-001/#8) | **CONFIRMÉE** (déjà le 30/11) | `.sav` uid 10026 gid 1023 mode 660 ; au premier lancement `port.log` : `save set aside … belongs to another owner`, le fichier est conservé en `.sav.not-emerald` (SHA inchangé, propriétaire d'origine) ; message à l'écran affiché |
| Démarrage FR, nouvelle partie, intro | PASS | écran-titre, intro du professeur en français, nom saisi, sortie du camion, maison puis chambre |
| Sauvegarde en jeu | **PASS** | menu SAUVER (écran bas), « a sauvegardé la partie » ; `emerald3ds.sav` 131 072 octets créé par l'application (uid app) ; aucune ligne `write failed` dans `port.log` |
| Validité Gen III de la sauvegarde | **PASS** | `pkhex_check` : emplacement 1 complet, compteur 1, 14/14 secteurs valides (signature + somme), emplacement 0 vierge (aucun Pokémon à ce stade) ; analyse « non qualifiée » comme prévu |
| Fermeture forcée et reprise | **PASS** | `am force-stop` puis relance : même pièce, même position ; SHA de la sauvegarde identique avant/après |
| Import d'une sauvegarde lisible mais étrangère (uid 2000, 644, poussée par adb) | **PASS** | `save loaded but not writable (errno=13)` → `save re-owned: original kept as .foreign-owner` ; fichier devenu propriété de l'application ; SHA de `.sav`, `.foreign-owner` et `.pre-import` identiques |
| Carte progressive | **PARTIEL / défaut** | compteur `VILLES 1/16` OK, mais les villes non visitées sont dessinées en bleu/rouge au lieu de noir (constat utilisateur). `port.log` : `graphics/pokenav/region_map/fly_target_icons.4bpp.lz / .gbapal missing` (cause candidate). Backlog P2 |
| Horloge et icône jour/nuit | PARTIEL | horloge et icône soleil affichées (11:39) ; cycle jour/nuit **NOT MEASURED** |
| Message « set aside » | P3 | affiché en anglais dans la version FR |

## Pak pilote « Aube » — essai et retour arrière
Le pak de développement (`emerald3ds-ee.pak`) et les `gamedata.rel`/`scripts.rel` de l'arbre `ee` ont été poussés (originaux sauvegardés, SHA dans `~/p21-evidence/thor-pre-aube-sha.txt`). Résultat : `game data bundle does not match this executable (payload 3893620, region 3893620)` puis `FATAL`. **Le contenu de l'atelier exige un APK compilé depuis l'arbre `ee`** ; il n'est pas déployable par simple remplacement de données. Retour arrière vérifié : SHA des trois fichiers et de la sauvegarde identiques aux originaux, jeu relancé sans `FATAL`. Chargement de la carte, connexions, collisions, dialogues, combat et sauvegarde/reprise sur Aube : **NOT MEASURED**.

## Non mesuré (nécessite un Pokémon de départ et du jeu)
Accélération des combats, commandes L/R et ZL/ZR, cycle jour/nuit, export contrôlé. Aucune intervention sur le micrologiciel ni le Wi-Fi ; données officielles intactes.

## Retour arrière disponible
Sauvegardes sur le PC : `C:\P21Workspace\thor-backup\` (APK historique, pak/rel d'origine dans `pre-aube\`, `recette-1.sav`).
