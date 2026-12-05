# Contrats d'atelier Extended — proposition v1

**Statut : prototype hors moteur.** Ce contrat sépare les identifiants virtuels de leur éventuelle allocation native. Aucun numéro ci-dessous n'est autorisé dans une sauvegarde, une table du jeu ou un paquet. La disponibilité d'une plage native sans collision n'est pas démontrée : l'arbre upstream construit, les constantes exactes, les extensions et toutes les sauvegardes compatibles n'ont pas été inventoriés. STOP avant toute allocation native ou migration.

## Identifiants et réservation

| Domaine | Espace virtuel du prototype | Règle pour une allocation native future |
|---|---|---|
| Flag | 1000000–1099999 | Inventorier constantes, usages et bits sérialisés, y compris flags temporaires et extensions ; préférer état Extended séparé si qualifié. |
| Var | 1100000–1199999 | Inventorier valeurs, plages spéciales et sérialisation ; ne pas confondre index et valeur. |
| Trainer | 1200000–1299999 | Inventorier table, limites de champs et références de scripts ; nouvelle entrée liée au build. |
| Text | 1300000–1399999 | Registre logique stable ; les symboles/adresses et l'encodage compilés ne sont pas ces nombres. |
| Map | `(group 1000–1999, num 0–999)` | Couple virtuel hors représentation native supposée ; inventorier `gMapGroups`, tailles exactes, sentinelles, warps, sauvegardes et limites de chaque cible. |
| Événement, script, quête, rencontre | Noms stables à espace de noms, par exemple `ee.route.panneau` | Vérifier unicité par domaine et toutes références ; les objets d'événement peuvent avoir des identifiants locaux à leur carte. |

Chaque registre de production doit conserver propriétaire, état, historique, source, première version, identifiant virtuel, allocation cible et tombstone ; ne jamais réutiliser silencieusement un ID publié. Allocation transactionnelle, comparaison exhaustive avec toutes les constantes et plages vanilla et avec les branches Extended intégrées. À défaut de preuve, refuser la génération native. Le prototype ne compare pas plusieurs manifestes ni l'upstream.

## Objets sources proposés

Ces contrats décrivent la future chaîne, et ne sont **pas** des schémas tous implémentés dans le prototype.

| Objet | Champs minimaux et invariants de production proposés |
|---|---|
| Map | `id`, `group`, `num`, nom FR, dimensions, layout, tilesets, couches/collisions, altitude, connexions dirigées, warps, événements, rendu voxel, actes d'accès. Dimensions et coordonnées bornées ; destinations et retours cohérents ; palettes et metatiles compatibles. |
| Event | `id`, carte, type (objet, coordonnée, décor, warp), position, conditions, référence script, visibilité, priorité, déclenchement et effet. Identifiant local unique ; chaque condition et destination existe ; pas de déclenchement multiple involontaire. |
| Script | `id`, entrées, commandes, préconditions, effets sur flags/vars, sorties, dialogue, résultat d'échec et reprise. Vérifier symboles, types, cycle, attente, fermeture dialogue et retour de défaite. |
| Trainer | ID virtuel, classe, nom FR, équipe ordonnée (espèce, niveau, capacités, objets et attaques), script avant/après, récompense, flag de victoire. Vérifier espèces et règles de combat Gen III, bornes, références et non-duplication de récompense. |
| Encounter | `id`, carte, méthode, conditions, taux, liste pondérée espèces et plages de niveaux, provenance et méthode officielle. Vérifier somme des poids, plages, cohérence temporelle et légalité Gen III ; une table valide ne prouve pas la provenance. |
| Quest | `id`, étapes, préconditions, transitions, effets idempotents, récompenses, objectifs, fin/échec, accès et version de migration. Vérifier absence de cycles bloquants, reprise et retour après défaite, absence de récompense dupliquée. |
| Dialogue FR | ID virtuel, locuteur, texte original FR, contexte, variantes, variables, contrôle de flux et contraintes d'affichage. Vérifier unicité, références, encodage/charmap réellement utilisé, longueurs, retours à la ligne, substitution et rendu ; revue humaine FR. |

Un PNJ est un objet de carte et un ensemble de scripts/dialogues ; une ville, route ou donjon est une ou plusieurs cartes avec leurs connexions et objectifs. Les sprites, tilesets et sons sont référencés par chemins de sources originales, licences, empreintes et paramètres de conversion ; contrôler transparence, palettes, dimensions et animation, ainsi que formats et boucles audio. Ne pas publier de contenu issu d'une ROM ou d'une sauvegarde.

## Prototype exécutable

```sh
python3 -I tools/workshop/ee_validate.py tools/workshop/examples/pilot_chapter.json
python3 -I tools/workshop/ee_validate.py --json tools/workshop/examples/pilot_chapter.json
python3 -I tools/workshop/ee_validate.py --engine-tree build/upstream tools/workshop/examples/pilot_chapter.json
python3 -I -m unittest discover -s tools/workshop/tests -v
```

Procédure d'un lot : [WORKFLOW_CONTENT.md](WORKFLOW_CONTENT.md).

La racine JSON comporte `schema: 1`, `registry` avec les quatre listes d'entiers virtuels, `maps` avec `id`, `group`, `num`, et exactement les actes `I`, `II`, `III`. Pour chaque acte : `start`, listes non vides `safe` et `goals`, puis `connections` avec objets orientés `{ "from": "…", "to": "…" }`. Une connexion bidirectionnelle exige deux arcs. Le fichier pilote est fictif et sans asset. Les cartes non accessibles dans un acte peuvent exister, mais chaque objectif déclaré doit être accessible depuis `start`. Tout nœud atteint doit avoir un chemin orienté vers au moins une carte `safe`. `safe` doit représenter une sortie ou un lieu réellement sûr, justifié lors de la revue.

Le programme refuse JSON à clés dupliquées, types incorrects pour les champs vérifiés, IDs et couples dupliqués, valeurs hors plages, références inconnues, arcs dupliqués, acte manquant, objectif inaccessible et piège orienté. Les champs additionnels ne sont pas validés. L'unicité est locale au manifeste et par domaine.

**Sections facultatives** (listes d'objets à `id` unique) et règles implémentées ; chaque erreur porte un code `rule` :

| Section | Champs | Règles |
|---|---|---|
| `npcs` | `map`, `name_fr`, `kind` (`pnj`/`panneau`), `dialogues` | `npc.ref`, `dialogue.ref` |
| `trainers` | `registry_id`, `class`, `name_fr`, `map`, `victory_flag`, `requires`, `intro`, `defeat`, `party` | `trainer.species` (1–386), `trainer.level` (1–100, ou `{"ref_offset": k}` avec 0 ≤ k ≤ 99 pour `min(100, R+k)`), `trainer.moves` (≤ 4, distinctes, entiers), `trainer.party_size` (1–6), `trainer.ref`, `trainer.duplicate`, `trainers.duplicate` |
| `encounters` | `map`, `method` (`land`, `water`, `rock_smash`, `fishing`), `slots` (`species`, `min_level`, `max_level`, `weight`) | `encounter.species` (1–386), `encounter.levels`, `encounter.weights` (poids ≥ 1, somme = 100), `encounter.method`, `encounter.ref`, `encounter.duplicate` (couple carte/méthode) |
| `dialogues` | `text_id`, `speaker` (`narration`, PNJ ou dresseur), `boxes` (liste de boîtes, chacune liste de lignes) | `dialogue.lines_per_box` (≤ 2), `dialogue.control` (pas de `\`, `$`, saut de ligne ou tabulation brut), `dialogue.placeholder` (`{PLAYER}`, `{RIVAL}`, `{STR_VAR_1..3}`), `dialogue.width` (≤ 208 px) et `dialogue.charset` avec `--engine-tree`, `dialogue.ref`, `dialogue.duplicate` |
| `quests` | `title_fr`, `requires`, `completion_flag`, `steps` (`id`, `requires`, `sets`, `reward`) | `quest.unset_flag` (flag requis jamais posé, quêtes et `trainers.requires` inclus), `quest.flag_set_twice` (étapes et `victory_flag`), `quest.unreachable_step` (cycle ou blocage, point fixe), `quest.reward_duplicate`, `quest.reward_guard` (récompense sans flag posé), `quest.completion`, `quest.ref`, `quest.duplicate` |

Avertissements (sans échec) : `dialogue.unused`, `registry.unused_flag`.

**Limites d'affichage.** FAIT : boîte standard de 27 × 4 tuiles (`patches/pokeemerald/0005-port-hooks.patch:10689-10690`), x = 16..232 (`3ds_port/src/3ds_video.c:1269`, `android_port/src/android_video.c:64`), fenêtre de message 208 × 32 (`3ds_port/src/3ds_video.c:3300`), 208 px également dans `android_port/src/android_video.c:3034` et `tools/localize_portuguese.py:43`. HYPOTHÈSE : deux lignes par boîte, car la hauteur de `FONT_NORMAL` est définie en amont et n'est pas lue ici. Les largeurs de glyphes viennent de `charmap.txt` et `gFontNormalLatinGlyphWidths` (`src/fonts.c`) d'un arbre préparé passé par `--engine-tree` ; sans lui, `dialogue.width_px` est NOT MEASURED. Les variables ont une largeur forfaitaire, comme `tools/localize_portuguese.py:47`.

**Codes de sortie.** 0 = tous les contrôles implémentés réussis (ce n'est pas une acceptation) ; 1 = au moins une règle violée ; 2 = entrée inévaluable (fichier absent ou illisible, JSON mal formé, arbre moteur inutilisable, arguments invalides). `--json` écrit sur la sortie standard un rapport `{tool, schema, manifest, status, exit_code, engine_tree, errors[], warnings[], checked[], not_measured[]}` ; `status` vaut `PASS`, `FAIL` ou `ERROR`.

**Limites :** chaque acte représente un seul instant figé choisi par l'auteur. Le graphe de quêtes vérifie seulement la cohérence statique des flags déclarés dans le manifeste ; les flags posés par le moteur ou par d'autres manifestes ne sont pas connus. Ne sont pas mesurés : borne `MOVES_COUNT` et légalité des capacités par espèce, correspondance Dex national → identifiants internes, créneaux fixes Gen III des rencontres, évolutions et objets tenus. Aucune capacité de déplacement, collision, déplacement orienté intra-carte, warp, sauvegarde/reprise, retour après défaite, temps, récompense, équipe, script ou légalité n'est simulée. Une carte non atteinte n'est pas testée comme point de chargement. Le contrôle ne prouve pas l'absence générale de softlock ; il faut modéliser et tester les états accessibles et les points de reprise réels.

## Contrôles futurs et critères d'acceptation

- Inventorier automatiquement l'amont épinglé et les patches ; échouer sur collision ou allocation non démontrée ; produire une table de correspondance reproductible par build et locale.
- Valider tous les schémas, références, bornes, art original et licences ; compiler les scripts et mesurer le rendu FR sur les deux cibles.
- Explorer les états de progression et les transitions, y compris consommables, capacités, événements, défaite et reprise ; vérifier l'accessibilité et l'échappement depuis chaque état atteignable et chaque sauvegarde autorisée.
- Comparer les builds et ABI, reconstruire recette/CRC, vérifier 2D, voxel, audio, tests de non-régression et captures ; audit humain puis qualification sur Thor et 3DS.
- Appliquer la matrice sauvegarde/export/légalité de `docs/EMERALD_EXTENDED_COMPATIBILITY.md` ; la solution sidecar reste une hypothèse à qualifier. Ces contrôles futurs sont **NOT MEASURED** ici.

### Passage scripté gardé (`ee-pack/2`)

Un `coord_event` peut déclarer `passage` à la place de `script` :

```json
{
  "id": "entree_mission", "x": 19, "y": 8,
  "trigger": {"var": "invite", "value": 1},
  "if": {"flag": "FLAG_SYS_GAME_CLEAR"},
  "passage": {
    "open_if": {"all": [
      {"flag": "FLAG_SYS_GAME_CLEAR"},
      {"any": [{"flag": "FLAG_BADGE01_GET"}, {"flag": "jalon"}]}
    ]},
    "to": {"map": "EeMission", "x": 1, "y": 8},
    "refusal": "acces_refuse"
  }
}
```

`jalon` est un flag déclaré dans `state.flags` ; `acces_refuse` est une clé de `dialogues`. Le générateur produit un `if` avec un warp si la condition est vraie et le dialogue sinon. Un événement sur carte vanilla exige aussi une condition `if` qui impose `FLAG_SYS_GAME_CLEAR` : il est inactif avant la Ligue. Les badges `FLAG_BADGE01_GET` à `FLAG_BADGE08_GET` sont lisibles seulement. Les constantes natives doivent être vérifiées sur l'arbre cible. Une connexion `attach` reste permanente : utilisez des warps scriptés pour une entrée gardée.

Pour `access.via = "warp"`, la condition complète des chemins d'entrée est comparée à `open_if` par énumération booléenne, dans la limite de douze flags. Les conditions utilisant des variables ou masques dans cette preuve sont refusées. Une action qui peut modifier l'état invalide les hypothèses précédentes du chemin ; le contrôle est conservateur.

**Limites :** ce contrôle ne prouve pas qu'un flag de garde peut être acquis dans une zone atteignable, ni qu'un changement de garde laisse une sortie accessible. Les cartes vanilla, la sauvegarde et les déplacements entre cartes ne sont pas simulés. Les contrôles existants par scénario de tuiles et le contrôle de l'énigme à masque ne remplacent pas cette preuve. La présence d'un passage dans un pack n'établit pas à elle seule sa jouabilité ou son intégration sur l'arbre cible.

### Équipes de dresseurs de l'atelier

Dans un Pokémon d'une `party`, `"iv": 17` fixe le même IV pour les six
statistiques (entier de 0 à 31). Sans ce champ, la sortie reste à zéro. Le
champ natif étant sur 255, le générateur utilise `ceil(iv * 255 / 31)` ; le
moteur reconvertit par `champ * 31 / 255`.

`"held_item": "ITEM_ORAN_BERRY"` choisit un objet tenu. La validation exige
`--tree` et une constante présente dans `include/constants/items.h`. Si un
membre porte un objet, les autres membres sans objet reçoivent `ITEM_NONE`.

`moves` contient une à quatre constantes d'attaque `MOVE_*` reconnues par
`tools/workshop/data/moves_gen3.json`. Si un membre déclare `moves`, tous les
membres de l'équipe doivent le déclarer : le format natif choisit les attaques
personnalisées pour toute l'équipe. Les champs `ability` et `nature` restent
refusés. Voir [TRAINER_TEAMS.md](TRAINER_TEAMS.md) pour les limites et le
comportement du moteur.
