# Matrice des espèces — schéma v1

**Statut : PARTIAL.** La matrice est un inventaire de travail, pas une preuve d'obtention ni une liste d'espèces qualifiées. Elle contient une ligne par numéro national de 1 à 386. L'ordre et les identifiants proviennent de `tools/locales/pt_br/src/data/pokemon/pokedex_entries.h.txt`, de `NATIONAL_DEX_BULBASAUR` à `NATIONAL_DEX_DEOXYS`. Le numéro est la position dans cette liste, après exclusion de `NONE`. Ce fichier est une ressource de localisation, pas une table d'obtention.

Format CSV UTF-8, en-tête, virgules, une ligne par espèce. Une cellule vide signifie « non établi », jamais « impossible » ni « légal ». `national_dex` est la clé ; `species_id` est le suffixe de l'identifiant local, sans traduction. Ne pas utiliser les identifiants internes Gen III comme numéros nationaux.

| Champ | Sens et preuve attendue |
| --- | --- |
| `origin_version`, `origin_language` | Version et langue réellement admissibles ; source précise et qualification nécessaires. |
| `method`, `location`, `level`, `prerequisites` | Méthode, lieu, niveau et conditions effectivement établis ; identifier la variante si plusieurs méthodes existent. |
| `rng_constraints`, `evolution` | Contraintes RNG/PID/IV et évolution vérifiées, sans déductions implicites. |
| `vanilla_status`, `extended_method` | État observé dans le code vanilla épinglé ; méthode Extended implémentée ou proposition explicitement distinguée. |
| `test_case`, `pkhex_result` | Identifiant de cas et résultat daté avec version de l'outil ; jamais supposer PASS. |
| `actual_provenance` | Provenance réelle attestée du spécimen ; pas de données personnelles dans le dépôt. |
| `blocker`, `evidence` | Obstacle connu ; chemin, symbole et lignes ou référence contrôlable pour chaque affirmation. |

Une ligne ne représente pas toutes les méthodes possibles : référencer un inventaire de variantes externe à la matrice avant d'affirmer la couverture. Les recherches locales n'ont pas établi une association précise entre espèces et scripts de starters, cadeaux ou fossiles dans les fichiers disponibles. Ces champs restent vides, y compris pour ces catégories. Les intentions de conception ne sont pas des rencontres implémentées. Vérifier le moteur épinglé et les scripts avant d'ajouter une valeur. Ne jamais inventer une provenance, même si PKHeX accepte un Pokémon.


**Mise à jour 2026-11-30.** Les colonnes d'obtention sont désormais remplies depuis l'arbre pokeemerald construit (voir [MATRIX_STATUS.md](MATRIX_STATUS.md)) ; la remarque ci-dessus sur l'absence d'association locale ne vaut plus que pour les dépôts sans cet arbre. Une cellule vide reste « non établi ». `vanilla_status` = classe A/B/C/D/G décrite dans MATRIX_STATUS.md.
