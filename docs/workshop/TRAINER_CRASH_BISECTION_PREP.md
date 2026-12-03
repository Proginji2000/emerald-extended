# Préparation de la bissection du crash dresseur

STATUS: PARTIAL — cause racine non démontrée ; qualification du combat bloquée (P1).

## RESULT — faits et périmètre

Le coordinateur rapporte que GAMIN d'Aube fonctionne sur le même build où
MATHIS, SOLENE et HUGO plantent dans BeginAnim. Cette information remplace
l'incertitude sur le contrôle Aube du rapport précédent. Aucun résultat de
l'APK de bissection n'est disponible ici. AnimateSprites visite tous les
sprites actifs : BeginAnim ne désigne pas le sprite fautif.

La variante installée remplace le niveau de MATHIS par 44, le pic de SOLENE
par YOUNGSTER, et les espèces de HUGO par POOCHYENA/WURMPLE. Chaque combat
ne change qu'un facteur par rapport à son propre pack original. Les trois
changements sont toutefois réunis dans un même APK : ils ne constituent pas
trois reconstructions indépendantes. Les déplacements de données au lien,
l'état de sauvegarde et l'environnement restent des facteurs de confusion.

`pack_v2.json` du worktree est le chapitre réel ; `pack_v2.orig.json` est
absent ici. Le checkpoint signale une autre copie de pack dans l'environnement
de build du coordinateur : elle contient la variante de bissection et son
original doit être restauré avant un build réel. Aucun fichier de cet
environnement n'a été lu ni modifié par ce lot.

### Données comparées

| Dresseur | Classe ; pic avant (index) | Espèces ; niveaux stockés | Musique / genre |
|---|---|---|---|
| GAMIN | YOUNGSTER ; YOUNGSTER (53) | POOCHYENA, WURMPLE ; 4, 4 | MALE |
| MATHIS | CAMPER ; CAMPER (29) | LINOONE, SWELLOW ; 203, 203 (R+3) | MALE |
| SOLENE | PICNICKER ; PICNICKER (30) | GRAVELER, ROSELIA ; 205, 205 (R+5) | GIRL / féminin |
| HUGO | EXPERT ; EXPERT_M (9) | MAGNETON, PELIPPER ; 204, 204 (R+4) | MALE |

À R=40, les niveaux relatifs deviennent respectivement 43, 45 et 44 dans
les sources copiées. Les index internes des espèces diffèrent des numéros
Dex nationaux : POOCHYENA 286, WURMPLE 290, LINOONE 289, SWELLOW 305,
GRAVELER 75, ROSELIA 363, MAGNETON 82, PELIPPER 310.

Les quatre équipes copiées ont deux `TrainerMonNoItemDefaultMoves`, IV 0,
aucun objet tenu ou capacité personnalisée. Le dresseur a `items = {}`,
`doubleBattle = FALSE` et la même IA. La macro initialise le pointeur
correspondant, `partySize = ARRAY_COUNT(party)` et `partyFlags = 0`.
Les quatre ID sont 855, 856, 857 et 858 ; `TRAINERS_COUNT = 859`, maximum
864. Les noms, positions, apparences terrain, portée et textes diffèrent.
Leur influence sur la chaîne du sprite de combat n'est pas établie.

Le contrat `DATA_CONTRACTS.md` décrit un manifeste de conception distinct :
espèces numériques Dex 1–386 et offset 0–99. Les packs exécutables ici
utilisent `SPECIES_*` internes et, dans `ee-pack/2`, un offset 0–55, car
200+k doit tenir sur un octet. Il ne faut ni appliquer la borne Dex aux
identifiants internes, ni accepter 99 dans le pack exécutable. Le contrat
indique que les objets tenus ne sont pas mesurés. Le générateur examiné
émet explicitement des équipes sans objet et sans capacités personnalisées.

## Hypothèses et contrôles statiques

Ordre indicatif selon la proximité du chemin observé et les différences ;
aucune probabilité statistique n'a été mesurée. Les contrôles portent sur
les sources, pas sur les pointeurs effectivement chargés.

| Rang / hypothèse | Différence et chemin concerné | Test avant build et limite |
|---|---|---|
| 1. Animation, image ou palette du pic avant | Pics 29/30/9 contre 53 ; contrôleur adverse lit `gTrainers[id].trainerPic`, charge front, coordonnées et palette ; `pokemon.c` choisit `gTrainerFrontAnimsPtrTable` ; `BeginAnim` lit `anims`. | `test_trainer_front_pics_and_palettes` vérifie les quatre entrées par pic, ID u8, pointeur d'animation et première entrée non vide ; mutations : entrée supprimée ou NULL, index hors plage. L'intégrité des assets et pointeurs binaires reste NOT MEASURED. |
| 2. Espèce / animation Pokémon | Six espèces Passage diffèrent d'Aube ; `CreateNPCTrainerParty` crée les Pokémon, `pokemon.c` indexe la table d'animations front par espèce. | `test_party_species_front_animation_entries` vérifie constante numérique sous `NUM_SPECIES` et entrée non NULL pour les huit espèces ; mutations : borne et entrée absente. La validité du contenu des animations, autres tables et assets n'est pas prouvée. |
| 3. Niveaux relatifs / référence | 203/205/204 contre 4 ; `EeTrainerMonLevel` puis `CreateMon`. | `test_packs_and_party_boundaries` borne les marqueurs ; `test_party_levels_go_through_conversion` vérifie les quatre appels à la conversion ; mutation : un appel brut échoue. La valeur de référence réellement chargée et l'identité du code exécuté restent NOT MEASURED. |
| 4. Données chargées / corruption / sprite commun | `BeginAnim` peut traiter un résumé d'équipe, un dos joueur ou un autre sprite ; le port peut charger des données relocalisées. | Les audits de tables et de sélecteur vérifient les sources accessibles ; ils ne prouvent ni relocation, ABI, contenu du bundle ni intégrité mémoire. Comparer les sources générées au build et inspecter le sprite fautif à l'exécution ; aucun test statique fourni ne peut certifier ces propriétés. |
| 5. Index de dresseur / table d'équipes | 856–858 au lieu de 855 ; `gTrainers[id]`, puis `CreateNPCTrainerParty`. | `test_applied_trainers_and_ids` vérifie tous les index 0..858, leur unicité et les bornes ; mutations : trou, collision, dépassement. Compare également les équipes et entrées C émises par le générateur. Le binaire installé n'est pas mesuré. |
| 6. Taille, flags, objets, nombre | Deux Pokémon partout ; macro, type, absence d'objet et de capacités personnalisées identiques. | `test_detects_generated_party_or_format_mismatch` et `test_applied_trainers_and_ids` contrôlent party, macro, champs et pointeur ; mutations : niveau, pic et format. `test_detects_invalid_party_fields_and_boundaries` refuse dans cet audit 0/7 membres et champs d'objet/capacités non pris en charge. Ces tests ne changent pas le validateur général. |
| 7. Classe / musique / genre | Classes et genre de SOLENE différents ; classe stockée en u8 ; musique et genre sont distincts du pic. | `test_applied_trainers_and_ids` contrôle l'existence et la borne u8 des classes et la reproduction des champs C ; mutations classe/pic de mauvais domaine et pic différent. Les tables indirectes propres à la classe ou à la musique ne sont pas couvertes. |
| 8. Front, back, ordre / index de sprites | Les pics sont des index désignés, pas des positions de texte ni des ID dresseurs. Le joueur utilise le dos ; l'adversaire utilise le front. | `test_player_back_opponent_front_dispatch` vérifie le sélecteur source, avec mutation inversant front/back ; l'audit vérifie l'indexation des quatre tables front. Les tables et assets back absents de la copie restent NOT MEASURED. L'ordre textuel n'est pas supposé significatif. |

Le tri OAM est distinct de l'indexation des tables de pics : `BuildOamBuffer`
appelle `BuildSpritePriorities` puis `SortSprites`, avec sous-priorité,
priorité et position (`crash-evidence/tree/src/sprite.c:384-450`).
`AnimateSprites` parcourt séparément les sprites actifs par index. Un ordre
de tri corrompu ou une saturation des sprites reste une hypothèse d'exécution,
non départagée par les données des packs. `CreateSprite` peut retourner
`MAX_SPRITES` ; le contrôleur utilise ensuite cet index. La déclaration
copiée prévoit `gSprites[MAX_SPRITES + 1]` : ce seul retour ne prouve donc
pas une écriture hors tableau ni la cause du crash. Le nombre de sprites
occupés et leur état restent à mesurer ; aucun des tests statiques ci-dessus
ne démontre la disponibilité d'un slot à l'exécution.

La présence d'une entrée n'établit pas l'absence de corruption à l'exécution.
Les tests de forme des packs imposent volontairement le périmètre des quatre
équipes actuelles ; ils ne sont pas un validateur complet de tous les packs.
Les vérifications de sources C sont strictes sur la syntaxe des copies ; une
autre forme C équivalente peut exiger une adaptation de l'audit.

## Tableau décisionnel de la bissection

Ordre des colonnes : HUGO / MATHIS / SOLENE. OK signifie que l'introduction
atteint le choix d'action ; crash signifie que la même pile est relevée.
Toute autre issue, état différent ou pile différente est NON CONCLUANTE.
Pour chaque ligne, la « cause » est une piste, jamais une cause prouvée.
Une réussite doit être reproduite puis comparée à l'original, même build et
même état. Le correctif final dépend de l'identification du défaut ; ne pas
conserver automatiquement une variante de bissection comme correctif.

| H / M / S | Piste prioritaire | Test suivant et correctif conditionnel |
|---|---|---|
| OK / OK / OK | Espèces H, niveaux relatifs M et pic S sont chacun compatibles avec un effet ; ou changement commun de build. | Refaire chaque changement séparément depuis un original identique. Corriger la donnée ou le chargement seulement après identification. |
| OK / OK / crash | Espèces H et niveaux M possibles ; le seul pic S ne suffit pas à supprimer son crash. | Isoler H et M ; tester séparément niveau/espèces de S et identifier le sprite ; corriger le défaut confirmé. |
| OK / crash / OK | Espèces H et pic S possibles ; le seul niveau fixe ne suffit pas pour M. | Isoler H et S ; tester séparément espèces/pic de M ; corriger le défaut confirmé. |
| OK / crash / crash | Espèces H possibles ; facteurs non modifiés ou communs pour M et S. | Refaire le seul changement H ; relever le sprite pour M/S ; correctif selon la preuve. |
| crash / OK / OK | Niveaux M et pic S possibles ; les seules espèces ne suffisent pas pour H. | Isoler M et S ; tester séparément pic/niveau de H ; correctif selon la preuve. |
| crash / OK / crash | Niveau M possible ; les seuls changements H/S ne suffisent pas. | Refaire le seul changement M ; relever les sprites H/S ; correctif selon la preuve. |
| crash / crash / OK | Pic S possible ; les seuls changements H/M ne suffisent pas. | Refaire le seul changement S ; relever les sprites H/M ; correctif selon la preuve. |
| crash / crash / crash | Aucun des trois changements ne suffit individuellement ; facteurs conservés, interactions ou défaut commun possibles. | Relever l'instruction et le sprite ; comparer données chargées, ABI et résumés ; correctif seulement après preuve. |

## CHANGES / VERIFICATION

- `tools/workshop/tests/test_trainer_startup_data.py` : audits de données et
  tests positifs/négatifs. Aucun changement de pack, de générateur ni moteur.
- `python3 -I -m unittest discover -s tools/workshop/tests` : 179 tests,
  OK, 5 sautés faute de variable d'arbre. Voir les avertissements CLI :
  constantes, textes et parties de l'arbre ne sont pas mesurés sans arbre.
- `EE_TRAINER_AUDIT_TREES="$PWD/crash-evidence/tree:$PWD/crash-evidence2/tree" python3 -I -m unittest discover -s tools/workshop/tests -p test_trainer_startup_data.py` : 13 tests, OK.
  Les deux copies sont superposées en lecture seule, première occurrence
  prioritaire. Pour un build réel, fournir l'arbre complet appliqué unique ;
  un fichier requis absent fait échouer l'audit au lieu d'être supposé bon.
- `git diff --check` : code 0 sur les fichiers suivis ; les nouveaux fichiers
  non suivis ne sont pas inclus dans ce contrôle Git.

## RISKS / NEXT ACTION

P1 : le SIGSEGV rapporté n'est pas résolu. Aucun correctif de cause racine
n'est PROUVÉ ; aucune modification spéculative du pack n'est appliquée.
L'analyse statique et les tests ne sont pas une qualification console.
Le coordinateur doit relever les trois résultats de l'APK installé avec la
même sauvegarde et la pile en cas d'échec, puis appliquer le tableau. Avant
un build réel il doit restaurer la copie originale du pack dans son
propre environnement. Si l'échec persiste, relever l'identité du sprite,
ses champs d'animation et l'instruction fautive du binaire correspondant.

DECISION: Ne pas attribuer le crash à un champ sans preuve d'exécution.
CONSTRAINT: crash-evidence*/ reste dans ce worktree et ne doit jamais être publié.
