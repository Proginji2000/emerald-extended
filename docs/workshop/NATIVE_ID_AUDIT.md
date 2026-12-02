# Audit natif des flags et variables (registre Extended)

Date : 2 décembre 2026. Statut : **PASS pour l'inventaire de l'arbre FR et des patchs du dépôt** ; liaison des clés logiques publiée dans `tools/workshop/data/native_ids.json` (version 1). Sauvegarde/reprise en jeu : **NOT MEASURED**.

Base : arbre FR préparé (amont épinglé `76463dac15cad36aca5e2b3f6366abf9e53f814f`, série de patchs `patches/pokeemerald` appliquée, Aube appliquée), empreinte des constantes `flags.h`+`vars.h` hors blocs atelier `3aa158d123333220785c64debf9841187dad8f02cfed673de8956f70ced1fb8d` (champ `constants_sha256` de la table).

## Méthode (outil `tools/workshop/ee_ids.py`)

```sh
python3 -I tools/workshop/ee_ids.py audit --tree <copie> --repo <dépôt> --commit <commit> --out native_ids.json --report audit.json
python3 -I tools/workshop/ee_ids.py verify tools/workshop/data/native_ids.json --tree <copie> [--repo <dépôt>]
```

1. **Bornes réelles** évaluées depuis `include/constants` (expressions de macros résolues) : flags `0..FLAGS_COUNT-1`, vars `VARS_START..VARS_END` (`include/constants/vars.h:4`, `:278`, soit `0x4000..0x40FF`). Les tableaux sauvegardés ne sont pas agrandis : `u8 flags[NUM_FLAG_BYTES]` et `u16 vars[VARS_COUNT]` (`include/global.h:1046-1047`) restent tels quels.
2. **Candidats** : symboles `FLAG_UNUSED_0x…` (372) et `VAR_UNUSED_0x…` (22) dans ces bornes.
3. **Exclusion par mention** : toute mention du nom ailleurs que sa ligne `#define`, dans `src include data asm constants 3ds_port/{src,include,compat,scripts} tools/port_common builder` de l'arbre et `patches 3ds_port android_port tools` du dépôt. Pour un `.patch`, seules les lignes ajoutées (`+`) comptent (le contexte est l'arbre lui-même). Les blocs `ee:begin/ee:end` et les dossiers `data/maps/Ee*` de l'atelier sont ignorés, ce qui permet de rejouer l'audit après application d'un pack. Un alias `#define FLAG_EE_…/VAR_EE_… <candidat>` est classé « alias Extended », pas occupation.
4. **Exclusion par alias** : toute autre constante évaluée à la même valeur (ex. `VAR_LAST_REPEL`).
5. **Exclusion par usage numérique** : commandes de script (`setflag`, `checkflag`, `setvar`, `compare`, `goto_if_*`, `map_script_2`…) et accesseurs C (`FlagGet/Set/Clear`, `VarGet/Set`, `GetVarPointer`) avec un littéral. Résultat : aucun usage numérique trouvé.
6. **Exclusion par plage dérivée** : temporaires `0x00..0x1F` (`flags.h:11`, `:43`), dresseurs `0x500..0x85F` (`flags.h:1343-1344`), enregistrements Match Call `TRAINER_REGISTERED_FLAGS_START + REMATCH_*` (`flags.h:383`), système `0x860..` (`flags.h:1348`), quotidiens (`flags.h:1572`, `:1638`), spéciaux EWRAM `0x4000..0x407F` (`flags.h:1644`, `:1651`), vars temporaires (`vars.h:8`, `:25`) ; et une fenêtre prudente de 64 flags / 16 vars après chaque base arithmétique trouvée dans `src/` (`FLAG_DECORATION_1 + i` `src/decoration.c:1302`, `FLAG_HIDE_UNION_ROOM_PLAYER_1 + i` `src/union_room_player_avatar.c:156`, `FLAG_BADGE01_GET + i` `src/main_menu.c:2484`, `FLAG_SYS_TOWER_* + i*2` `src/frontier_util.c:1900`, `VAR_OBJ_GFX_ID_0 + id` `src/event_data.c:193`).

## Résultat

| Domaine | Candidats | Libres prouvés | Exclus notables |
|---|---|---|---|
| Flags | 372 | 248 | `0xE9` (fenêtre décorations), `0x2D9` (union room), tous les `UNUSED` de `0x860..0x95F` (système/quotidiens/tours) |
| Vars | 22 | 20 | `0x404E` (`VAR_LAST_REPEL`, `vars.h:99`, `patches/pokeemerald/0016-repel-prompt.patch:51`), `0x40F7` (`VAR_QUICK_BALL_LAST`, `src/battle_controller_player.c:243`, `0006-quick-ball.patch:44`) |

Plages de flags libres : `0x20..0x4F` (48), `0x264..0x2BB` (88), `0x493..0x4EF` (93), plus isolés. Vars libres : `0x4083 0x408B 0x4091 0x409B 0x409D 0x40A1 0x40A8 0x40B8 0x40BB 0x40DB 0x40DC 0x40E5 0x40F8..0x40FF`.

## Liaison logique → natif (`native_ids.json`)

| Clés logiques (ID_ALLOCATION.md) | IDs natifs | Remarque |
|---|---|---|
| `flag:0x0001..0x0010` (global) | `0x264..0x273` | 16 premiers de la 2e plus longue plage |
| `flag:0x0100..0x015C` (pilote EE-015) | `0x493..0x4EF` | 93 flags ; `0x015D..0x01FF` **non liés** (refusés) |
| `var:0x0001..0x0006` (global) | `0x4083 0x408B 0x4091 0x409B 0x409D 0x40A1` | `var:0x0004` = `difficulty_ref` = `0x409B` = `VAR_EE_DIFFICULTY_REF` (patch 0091) |
| `var:0x0100..0x010D` (pilote) | `0x40A8 … 0x40FF` | 14 vars ; `0x010E..0x01FF` **non liés** |

Conséquences : la plage pilote logique `0x0100–0x01FF` n'a pas 256 IDs natifs. Seules 93 clés de flags et 14 de vars existent réellement ; le validateur refuse toute autre clé. Une clé de la plage pilote appartient à un seul pack (contrôle du registre de la copie à l'`apply`) ; une clé globale peut être partagée sous le même nom.

Compatibilité : les IDs choisis sont dans les tableaux sauvegardés existants et inutilisés par le jeu d'origine ; une sauvegarde exportée vers la ROM FR d'origine garde ces bits sans effet (ROM non modifiée). Ce point reste **NOT MEASURED** en jeu (P-11).

## Contrôles automatiques

- `ee validate` (ee-pack/2) : clé mal formée, hors table, ou deux noms sur la même clé → erreur ; avec `--tree`, `verify` rejoue l'audit et refuse un ID lié devenu occupé ; `VAR_EE_DIFFICULTY_REF` doit égaler la liaison de `var:0x0004`.
- `ee_ids.check_table` : IDs natifs uniques, pas de `0x404E`/`0x40F7`, symbole `*_UNUSED_0x` cohérent avec la valeur, clé dans les plages logiques.
- `ee apply` ee-pack/1 n'attribue plus d'ID lié par la table (les sorties d'Aube restent identiques : aucun flag).

## Limites

- L'audit ne voit pas un usage indirect par pointeur ou par donnée binaire hors des racines listées ; la fenêtre de 64 après une base arithmétique est prudente, pas prouvée minimale.
- Les flags `0x20..0x4F` sont libres mais non liés (réserve).
- Aucun test de sauvegarde/reprise ni d'export n'a été exécuté : **NOT MEASURED**.
