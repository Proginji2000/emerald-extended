# Matrice des espèces — état au 2026-11-30

**Statut : PARTIAL, quasi vide par construction.** `tools/qualification/species_matrix.csv` : 386 lignes. Schéma : [SPECIES_MATRIX_SCHEMA.md](SPECIES_MATRIX_SCHEMA.md).

| Mesure | Valeur |
| --- | --- |
| Lignes remplies (au moins un champ prouvé) | **4** / 386 : Treecko (252), Plusle (311), Castform (351), Beldum (374) |
| Lignes vides | **382** |
| Lignes avec `pkhex_result`, `test_case` ou `actual_provenance` | 0 |
| Lignes avec niveau, version d'origine ou langue d'origine | 0 |

## Ce qui a été prouvé, et sur quelle source
Le dépôt ne contient **pas** les sources de pokeemerald (seulement des patches et la localisation pt-BR) : aucune table de starters, cadeaux, fossiles, rencontres statiques, échanges PNJ (`gIngameTrades`) ni prix de Salle de jeux. Seuls des textes de scripts localisés (`tools/locales/pt_br/data/maps/**/scripts.inc.txt`) et deux mentions annexes ont servi, chacune citée en `file:line` dans la colonne `evidence` :
- Beldum, cadeau : `MossdeepCity_StevensHouse/scripts.inc.txt:31-37`.
- Castform, cadeau : `Route119_WeatherInstitute_2F/scripts.inc.txt:76-87`.
- Plusle, échange PNJ (donne Volbeat) : `FortreeCity_House1/scripts.inc.txt:1,27-30`.
- Treecko, starter : `CHANGELOG.md:807` (et `STARTER_MON_COUNT 3`, patch 0005:21347). Torchic et Mudkip restent vides : leurs mentions dans le dépôt sont des exemples de dialogue, pas des preuves d'obtention.

Aucun niveau, lieu de rencontre PKHeX, version/langue d'origine, contrainte RNG ni résultat PKHeX n'est établi : ces champs sont vides.

## Ce qui reste (NOT MEASURED)
- Rencontres exclues faute de preuve dans le dépôt : Torchic, Mudkip, Wynaut (œuf de Lavaridge : texte `LavaridgeTown/scripts.inc.txt:47-63` sans espèce), fossiles Lileep/Anorith (Route 114 sans espèce dans le texte), statiques (Regi, Latias/Latios, Kecleon, Snorlax, Sudowoodo…), Deoxys/Jirachi/Mew, Bagon et Skitty (direction de l'échange non prouvable par le texte : `PacifidlogTown_House3:1,27-30`, `BattleFrontier_Lounge6:1`), échange de Rustboro (espèces dans des variables `STR_VAR`), Salle de jeux de Mauville (aucune espèce dans le texte).
- Source nécessaire : arbre pokeemerald au commit épinglé (`upstream.lock`), à lire dans un environnement qui l'a (`data/scripts/*.inc`, `src/data/trade.h`, `data/maps/*/map.json`, `src/data/wild_encounters.json`) puis PKHeX `Encounters3` pour niveaux, lieux et contraintes, enfin un cas PKHeX par espèce.
- Les 382 lignes vides ne signifient ni « impossible » ni « légal » : elles sont non établies.
