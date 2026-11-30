# Matrice des espèces — état au 2026-11-30 (v2, faits de l'arbre pokeemerald)

**Statut : PARTIAL.** `tools/qualification/species_matrix.csv` : 386 lignes, une par espèce. Les colonnes d'obtention (`method`, `location`, `level`, `prerequisites`, `evolution`, `vanilla_status`, `blocker`, `evidence`, `origin_version`) sont remplies **uniquement** à partir de faits lus dans l'arbre pokeemerald construit du poste WSL (`~/projects/emerald-android-dev/build/release-fr` : commit amont `76463dac15cad36aca5e2b3f6366abf9e53f814f` + patches du projet, lu en lecture seule). Chaque ligne porte ses références `fichier:ligne` (numéros de l'arbre construit, relatifs à sa racine) dans `evidence`. Les lignes ne reproduisent aucune donnée de ROM ni de contenu de l'arbre au-delà de ces références.

## Reproduction (lecture seule)
1. `tools/qualification/extract_tree_facts.sh DOSSIER` : exécute `extract_tree_facts.py` dans WSL via `tools/p21/wsl_run.sh` sur l'arbre construit **et** sur son HEAD vanilla (`git archive` vers un dossier temporaire WSL supprimé en fin d'exécution). L'arbre n'est jamais modifié ; seul `~/ee-run` (contrat du wrapper) et le dossier temporaire sont écrits.
2. `python3 tools/qualification/fill_species_matrix.py DOSSIER/vanilla.json DOSSIER/tree.json tools/qualification/species_matrix.csv`. Le script **s'arrête** si l'arbre construit diffère du vanilla sur scripts, rencontres sauvages, échanges, starters, itinérants ou évolutions (c'est le cas : aucune différence relevée, donc `extended_method` reste vide).

## Sources scannées (et seulement celles-ci)
`givemon`, `giveegg`, `setwildbattle`, `seteventmon` dans `data/**/*.inc` ; `src/data/wild_encounters.json` (groupes `gWildMonHeaders`, Battle Pyramid, Battle Pike) ; `sIngameTrades` (`src/data/trade.h:985`) ; `sStarterMon` (`src/starter_choose.c`) ; `src/roamer.c` ; `sWildFeebas` (`src/wild_encounter.c`) ; `src/data/pokemon/evolution.h` ; groupes d'œufs (`species_info.h`) et `GetEggSpecies` (`src/daycare.c:384`).

## Règle de classification (colonne `vanilla_status`)
Fermeture à partir des sources directes : évolution sans échange, puis éclosion de l'espèce de base si un parent n'est pas du groupe « aucun œuf ». Contraintes de sexe, Métamorph et encens non évaluées.

| Classe | Sens | Espèces |
| --- | --- | --- |
| A | obtenable en jeu par sources normales | 220 |
| C | seulement par évolution par échange (`EVO_TRADE*`, échange externe requis) | 6 : Alakazam, Machamp, Golem, Kingdra, Huntail, Gorebyss |
| B | seulement via une source événementielle (`seteventmon`, script d'événement, carte d'événement) | 4 : Mew, Lugia, Ho-Oh, Deoxys |
| G | accès ou capture non prouvés | 18 : lignées Bulbasaur, Charmander, Squirtle (uniquement dans les groupes Battle Pyramid/Pike) ; Chikorita, Cyndaquil, Totodile (script du labo de Birch sous `VAR_DEX_UPGRADE_JOHTO_STARTER_STATE`, accès non analysé) |
| D | **not obtainable in-game** : aucune source pour aucun membre de la lignée | 138 |

Recomptage `csv.DictReader` : 386 lignes ; `vanilla_status` et `evidence` renseignés sur 386 ; `location`/`level` (au moins une source directe) 169 ; `method` 312 ; `evolution` 313 ; `prerequisites` 37 ; `blocker` 166 ; `origin_version` = E sur 248 (classes A, B, C, G) ; **vides sur les 386 lignes** : `origin_language`, `rng_constraints`, `extended_method`, `test_case`, `pkhex_result`, `actual_provenance`.

## Répartition par méthode (une espèce peut cumuler plusieurs méthodes)
wild 132 ; wild frontier (Pyramid/Pike) 14 ; wild carte événement (Altering Cave) 9 ; static encounter 10 ; event encounter (`seteventmon`) 6 ; in-game trade 4 (Seedot, Plusle, Horsea, Meowth) ; starter 3 ; cadeau fossile 2 (Lileep, Anorith) ; cadeau 2 (Castform, Beldum) ; cadeau script-gated 3 (Johto starters) ; œuf cadeau 1 (Wynaut) ; œuf événement 1 (Pichu, `gift_pichu.inc`) ; itinérant 2 (Latias, Latios) ; Feebas spécial 1 ; éclosion 3 (Pichu, Igglybuff, Azurill) ; évolution 184 (lignes de `evolution.h`).

## Les 74 lignes à `method` vide
Toutes sont de classe D : **le scan prouve qu'aucune source, aucune évolution entrante et aucune éclosion ne les produit**. Elles n'ont ni location ni niveau. Ce sont des espèces de base sans source dans l'arbre :
CATERPIE WEEDLE PIDGEY RATTATA SPEAROW EKANS NIDORAN_F NIDORAN_M PARAS VENONAT DIGLETT MANKEY GROWLITHE POLIWAG BELLSPROUT PONYTA SLOWPOKE FARFETCHD SEEL SHELLDER GASTLY ONIX DROWZEE KRABBY EXEGGCUTE CUBONE LICKITUNG CHANSEY TANGELA KANGASKHAN MR_MIME SCYTHER TAUROS LAPRAS EEVEE PORYGON OMANYTE KABUTO AERODACTYL SNORLAX ARTICUNO ZAPDOS MOLTRES DRATINI MEWTWO SENTRET CLEFFA TOGEPI HOPPIP YANMA MURKROW MISDREAVUS UNOWN DUNSPARCE QWILFISH SNEASEL SWINUB DELIBIRD MANTINE TYROGUE SMOOCHUM ELEKID MAGBY RAIKOU ENTEI SUICUNE LARVITAR CELEBI SURSKIT MEDITITE ROSELIA ZANGOOSE LUNATONE JIRACHI

Autres 64 espèces de classe D : `method` = évolution seulement (elles évoluent d'une espèce non obtenable) ; leur ligne est non obtenable. Jirachi et Celebi n'ont aucune source (aucun script ni table). Les 4 classe B (événements), 6 classe C (échange externe) et 18 classe G n'ont pas de colonne `method` vide mais restent à qualifier ou à décider (blocker renseigné) selon `docs/EMERALD_EXTENDED_COMPATIBILITY.md` (légalité prioritaire).

## Limites (NOT MEASURED)
- Aucun résultat PKHeX par espèce, aucune langue d'origine, aucune contrainte RNG/PID/IV, aucune provenance réelle : colonnes vides.
- Les conditions d'accès des scripts (`seteventmon`, `gift_pichu`, Altering Cave, itinérants `InitRoamer`, starters Johto) sont citées mais non analysées ; classe B/G ≠ obtenable.
- Les niveaux des échanges PNJ = niveau du Pokémon donné (`src/trade.c:4552`) ; OT/ID/PID de chaque échange (`trade.h`) non reportés.
- Un statut D est valable pour les sources scannées ; il ne couvre ni échange link, ni e-Reader, ni Mystery Event hors scripts présents, ni distributions externes.
- Les numéros de ligne sont ceux de l'arbre construit ; ils changent si les patches ou l'amont changent (relancer les deux scripts).
