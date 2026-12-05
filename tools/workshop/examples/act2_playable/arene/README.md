# Arène pilote — Bastien : tenir et céder

## STATUS

**PARTIAL — contenu local livré, intégration non qualifiée.**

FAIT : [pack.json](pack.json) est un pack `ee-pack/2` avec deux dispositions
de métatuiles, des collisions, deux warps réciproques, cinq PNJ et sept points
d'interaction. Les trois équipes candidates sont déclarées intégralement.
Le générateur actuel ne produit pas leurs sets déclarés. Le pack n'a pas été
appliqué à un arbre ni exécuté en jeu. Le parvis attend son raccord au chapitre.
Ce résultat ne constitue donc pas une livraison jouable de bout en bout.

Sources : [REPRISE.md](REPRISE.md),
[exemplaire d'arène](../../../../../docs/act2/exemplars/04_arene.md),
[énigme des deux vues](../../../../../docs/act2/exemplars/03_enigme.md),
[solveur de référence](../../../../../docs/act2/exemplars/solver.py),
[guide](../../../../../docs/act2/balance/BALANCE_GUIDE.md),
[changements](../../../../../docs/act2/balance/TEAM_CHANGES.md),
[identités](../../../../../docs/act2/balance/TEAM_IDENTITY.md),
[catalogue](../../../../../docs/workshop/PRIMITIVES_CATALOG.md).

## RESULT

### Disposition réellement déclarée

Les coordonnées commencent à zéro. Les symboles de `rows` désignent des
métatuiles ; aucun dessin de cordage ni second décor invisible n'est présumé.

| Carte | Dimensions | Sol / obstacles | Accès interne |
|---|---|---|---|
| `EeAreneAccueil` | 17 × 13 | General/Petalburg : herbe 1, parement 124, panneau 3, bouche de grotte 159/167 | bouche `(8,3)` vers l'arène |
| `EeAreneAppui` | 31 × 27 | General/Cave : plateau 529, parois 537, flèche de sortie 572 | sortie `(15,25)` vers le parvis |

Le plateau est à l'élévation 4. Les PNJ de la grotte ont aussi cette élévation.
Le seuil `(15,9)` passe de roche bloquante 537 à plateau 529 quand
`trial_complete` est vrai. Une `tile_rule` le rétablit à chaque chargement.
Le pupitre Q rafraîchit les collisions immédiatement après la résolution.

| Interaction dans l'arène | Position | Rôle |
|---|---|---|
| Bastien | `(15,4)` | champion, derrière le seuil |
| Noé | `(4,11)` | duel facultatif |
| Salomé | `(26,11)` | duel facultatif |
| Instructeur | `(15,20)` | explique le critère, sans réponse |
| Règles | `(15,23)` | entrée de l'épreuve |
| Repère du nord | `(15,11)` | observation `obs_north` |
| Repère latéral | `(29,17)` | observation `obs_side` |
| Pupitre P / Q | `(10,23)` / `(20,23)` | confirmer ou reporter le choix |
| Carnet | `(14,24)` | journal consultable sans PNJ |

Les six supports d'interaction de la grotte sont des roches visibles et
bloquantes. Leur texte apparaît à l'inspection. Aucun sprite inédit de plaque
ou de pupitre n'est fourni. Le parvis contient un panneau `(4,8)` et un
archiviste `(11,8)` qui ouvre le même journal.

### Épreuve et solveur

Inspecte les deux repères. Compare les parcours **entre leurs propres parois**.
Il faut conserver le débouché du nord et celui du côté droit. Les règles
identifient P à gauche et Q à droite. Les dialogues des observations donnent
le critère et invitent à examiner le terrain ; aucun PNJ ne nomme la solution.

| Parcours | Rectangle de lecture inclusif | Entrée | Nord | Côté droit | Résultat du solveur |
|---|---|---|---|---|---|
| P | `(3,13)` à `(11,21)` | `(7,21)` | `(7,13)` | `(11,17)` | nord ouvert, côté fermé |
| Q | `(19,13)` à `(27,21)` | `(23,21)` | `(23,13)` | `(27,17)` | les deux ouverts |

`check.py:solve` calcule ces résultats depuis `rows` et `legend`, par parcours
des cases de collision zéro. Il ne consulte aucun dialogue. Supprimer les PNJ
ne change pas sa solution unique Q. Ouvrir le côté de P donne deux solutions ;
fermer le nord de Q n'en laisse aucune. Ces mutations sont testées.

Avant les deux inspections, les pupitres n'ouvrent rien. P ne change pas la
carte. Q, confirmé après les inspections, ouvre le seuil une fois. Refuser la
confirmation ne change rien. Le succès reste acquis au retour ; les pupitres
ne peuvent ni refermer le seuil ni faire régresser le journal.

Les duels utilisent des PNJ `TRAINER_TYPE_NONE` avec confirmation explicite.
Il n'y a aucune détection par ligne de vue. Les chemins contournent Noé,
Salomé et l'instructeur, en tenant compte de leur occupation des cases. La
sortie vers le parvis reste accessible dans les deux états du seuil.

### Équipes : déclaration et production actuelle

Les données reprennent exactement `champion_2`, `gym2_t1` et `gym2_t2` de
[gyms.json](../../act2_balance/gyms.json). Les IDs nationaux sont convertis en
constantes d'espèces grâce à l'index Pokédex local. Les champs du membre sont
`species`, `level.ref_offset`, `moves[]`, `ability`, `item`, `iv`, `ev`,
`nature`. Attaques, talents et objets utilisent les préfixes `MOVE_`,
`ABILITY_` et `ITEM_`. Ils sont conservés même si le workshop les ignore.

| Équipe | Espèce | Niveau déclaré | Attaques déclarées, suffixes `MOVE_` | Talent, suffixe `ABILITY_` | Objet, suffixe `ITEM_` |
|---|---|---|---|---|---|
| Noé / `gym2_t1` | MACHAMP (68) | R+7 | KARATE_CHOP | GUTS | ORAN_BERRY |
| Noé / `gym2_t1` | BRELOOM (286) | R+8 | MACH_PUNCH | EFFECT_SPORE | SITRUS_BERRY |
| Salomé / `gym2_t2` | BRELOOM (286) | R+7 | MACH_PUNCH | EFFECT_SPORE | ORAN_BERRY |
| Salomé / `gym2_t2` | HARIYAMA (297) | R+8 | ARM_THRUST | THICK_FAT | SITRUS_BERRY |
| Bastien / `champion_2` | MACHAMP (68) | R+7 | KARATE_CHOP, REVENGE, VITAL_THROW | GUTS | ORAN_BERRY |
| Bastien / `champion_2` | BRELOOM (286) | R+7 | MACH_PUNCH | EFFECT_SPORE | SITRUS_BERRY |
| Bastien / `champion_2` | HARIYAMA (297) | R+7 | ARM_THRUST | THICK_FAT | PECHA_BERRY |
| Bastien / `champion_2` | HITMONCHAN (107) | R+7 | MACH_PUNCH | KEEN_EYE | CHERI_BERRY |
| Bastien / `champion_2` | HITMONLEE (106) | R+7 | ROLLING_KICK | LIMBER | CHESTO_BERRY |
| Bastien / `champion_2` | HERACROSS (214) | R+9 | BRICK_BREAK | SWARM | PERSIM_BERRY |

Les dix membres déclarent aussi IV 15, EV 0 et `NATURE_HARDY`.
**Légalité non démontrée.** L'existence d'un identifiant n'établit ni son
apprentissage, ni son association avec cette espèce, ni la provenance du set.
Aucune attaque supplémentaire n'a été inventée pour remplir quatre cases.

| Donnée | Générateur de ce worktree | Dépendance restante |
|---|---|---|
| Espèces et tailles des équipes | émises dans les structures C | exécution native non mesurée |
| Niveaux relatifs | sentinelles 207, 208, 209 émises ; patch 0091 requis | vérifier le patch et la référence figée |
| Attaques déclarées | ignorées ; structure `TrainerMonNoItemDefaultMoves` | correctif générateur dans l'autre worktree |
| Objet tenu | ignoré ; structure sans objet | même correctif |
| Talent déclaré | ignoré ; aucun choix explicite émis | même correctif et vérification de sa sélection native |
| IV | **0 émis**, malgré la déclaration 15 | même correctif |
| Nature / EV | aucun champ correspondant émis | comportement natif à qualifier ; ne pas promettre HARDY/EV 0 |

Le contrôle appelle `trainer_struct` en mémoire et constate les omissions.
Aucun `apply`, build, ROM, sauvegarde ou APK n'est utilisé.

FAIT : le workshop représente le niveau par `min(100, R+k)`. À R=60, cela
donne 67/68 pour les duels et 67/67/67/67/67/69 pour Bastien. Ce format ne
reproduit pas la compression du guide quand R dépasse 68. Le calcul de R du
patch n'est pas non plus celui du guide. Le pack ne le recalcule pas.
Les combats exigent `FLAG_SYS_GAME_CLEAR` et une référence existante dans
40..92 ; sinon ils affichent un refus sans combattre. Le chapitre doit fournir
cette référence. Cette garde ne résout pas la différence de courbe à haut R.

### Récompense et journal

La maîtrise s'appelle **Appui**, conformément au guide et à l'identité de
Bastien. Elle est une annotation du carnet protégée par `mastery_reward`.
Elle ne modifie aucun badge vanilla, aucune CS et aucune obéissance. Aucun
nouvel objet n'est inventé. Un éventuel renommage en Élan reste éditorial.

Après la continuation de victoire de Bastien, le script inscrit `bastien_won`,
passe brièvement à l'étape 2, puis remet l'annotation unique et passe à 3.
Une interaction ultérieure récupère la remise si la victoire est conservée
sans l'annotation. La garde de récompense interdit tout doublon. Le journal
couvre 0 (observer), 1 (seuil ouvert), 2 (victoire à confirmer), 3 (maîtrise).

La défaite est simulée comme une interruption de `trainerbattle_single`,
avant la continuation. Ce modèle ne donne alors ni victoire ni récompense et
conserve l'épreuve. Les tests de compilation contrôlent la position du code
de victoire après l'appel de combat. **La défaite native, le lieu de retour et
l'atomicité au moment d'une sauvegarde restent NOT MEASURED.**

## CHANGES

Seuls `pack.json`, `check.py`, ce README et le chargeur
[`tests/test_arene.py`](../../../tests/test_arene.py) sont ajoutés pour ce lot.
`REPRISE.md`, le catalogue, les packs voisins et les fichiers `ee_*.py` sont
préservés. Les tests de l'arène entrent dans la découverte standard.

Le catalogue classe **cordage** comme `unverified`. Il est remplacé par
**roche_cave** et **plateau**, tous deux `verified`. L'arène devient une salle
de parcours en grotte. Il n'y a donc ni tapis, ni physique de corde, ni
perspective supposée. Le contrôle confronte chaque tuple tilesets / métatuile /
collision / élévation à une configuration du pack Passage cité par le catalogue.
Les scripts réemploient les primitives vérifiées d'objet interactif, de
commande, de modification conditionnelle et de récompense de l'atelier.
Un warp relie les ambiances sans présumer un raccord visuel non vérifié.

| État propre à l'arène | Clé logique |
|---|---|
| `obs_north`, `obs_side` | flags `0x0130`, `0x0131` |
| `selected_q`, `trial_complete` | flags `0x0132`, `0x0133` |
| `noe_won`, `salome_won`, `bastien_won` | flags `0x0134` à `0x0136` |
| `mastery_reward` | flag `0x0137` |
| `step` | var `0x0106` |

Les flags `0x0138..0x013F` et la var `0x0107` restent disponibles dans la
réservation de l'arène. Les plages interdites de la mission ne sont pas
utilisées. Le schéma impose en plus la liaison commune `difficulty_ref` à
`var:0x0004` pour les niveaux relatifs : **lecture seule dans ce pack**, aucune
action `difficulty_freeze` ou écriture de cette référence. Ce n'est pas une
nouvelle allocation propre à l'arène. Les liaisons natives viennent du registre
local ; leur disponibilité sur la cible n'a pas été recontrôlée.

## VERIFICATION

Commandes exécutées depuis la racine du dépôt, avec Python isolé :

```sh
python3 -I tools/workshop/examples/act2_playable/arene/check.py
python3 -I -m unittest discover -s tools/workshop/tests
python3 -I tools/workshop/ee.py validate tools/workshop/examples/act2_playable/arene/pack.json --strict
python3 -I tools/workshop/ee.py render-2d --help
```

Sorties constatées :

```text
check.py : Ran 12 tests ; OK ; code 0
PASS : solveur matériel : P={north:true,side:false}, Q={north:true,side:true} ; solution Q
PASS : 3 équipes, 10 membres ; 12 attaques, 10 talents, 10 objets reconnus
PASS : 2 lignes/page ; borne synthétique à 8 px/glyphe : 216 px <= 216
PARTIAL : générateur actuel, champs absents du C : ability, item, moves ; IV émis : 0

unittest discover : Ran 184 tests ; OK ; code 0

ee validate --strict : code 2
ok : accueil, 163 tuiles atteintes / 163 avec retour
ok : arène fermée, 321 tuiles atteintes / 321 avec retour
ok : arène ouverte, 554 tuiles atteintes / 554 avec retour
ok : 1 récompense gardée ; solution unique 1 ; journal 0..3
PASS : pack valide (PARTIAL : contrôles de l'arbre non faits)
```

`ee validate` ignore actuellement attaques, talents et objets, même avec un
arbre. **La validation de ces champs est celle de `check.py`.** Elle recherche
chaque identifiant dans les index locaux `move_names.h.txt`, `abilities.h.txt`
et `items.h.txt`, puis vérifie la fidélité aux équipes sources. Un test remplace
séparément chacune des 32 occurrences par une valeur inconnue et exige son
rejet. `check.py --tree <sources>` ajoute la présence dans les constantes de
l'arbre et la mesure des textes. Il ne qualifie pas la légalité.

La limite 216 px est contrôlée ici avec une borne **synthétique** de 8 px par
caractère, soit au plus 27 caractères par ligne. Chaque page contient deux
lignes. La charmap FR et les glyphes réels ne sont pas disponibles ; leur
encodage et leur mesure réelle restent NOT MEASURED.

La commande `render-2d` existe et exige `--tree`. Les contrôles de disponibilité
ont retourné `PIL disponible : False`, `Arbre préparé local : False` et
`Rendu prêt : False`. Aucun rendu n'a été produit. Aucun paquet n'a été installé.
Le code 2 de la validation stricte est conservé comme contrôle incomplet,
jamais transformé en acceptation de l'intégration.

## RISKS

| Sévérité | Manque prouvé ou non mesuré | Conséquence |
|---|---|---|
| P1 | C produit sans les 12 attaques, 10 choix de talent et 10 objets ; IV 0 | les équipes effectivement jouées ne sont pas les sets déclarés |
| P1 | aucun adaptateur d'entrée du chapitre ni retour au réseau vanilla dans le pack | les deux cartes forment actuellement un ensemble isolé |
| P1 | ni arbre cible, ni rendu, ni essai moteur | constantes natives, graphismes, warps, sauvegarde et comportement de combat non qualifiés |
| P1 pour fidélité à toute la courbe | R+k diffère de la compression du guide au-dessus de R=68 | le palier haut exige un adaptateur ou une évolution du format |
| NOT MEASURED | légalité complète et équilibrage humain | aucune équipe n'est certifiée légale ou équilibrée |

## NEXT ACTION

Point de reprise : importer ce lot et le correctif du générateur dans une
copie d'intégration autorisée. Qualifier les mêmes données riches, puis
brancher l'entrée du chapitre vers **`EeAreneAccueil (8,5)`**, après sa garde
de progression. Définir aussi un retour vers une coordonnée sûre du chapitre.
Le parvis conserve pour cela un anneau praticable ; aucun warp vers une
coordonnée vanilla inventée n'a été ajouté. Le manque est le raccord externe,
pas les warps réciproques déjà déclarés entre les deux cartes.

Pour une revue interne du contenu, l'intégrateur peut utiliser une téléportation
de développement vers ce point. Cela ne vaut pas raccord jouable du chapitre.
Rejouer les tests après fusion du correctif, puis la validation contre les
sources préparées et les rendus des **deux** cartes, sans lecture de ROM :

```sh
python3 -I tools/workshop/examples/act2_playable/arene/check.py --tree "$ARENE_TREE"
python3 -I tools/workshop/ee.py validate tools/workshop/examples/act2_playable/arene/pack.json --tree "$ARENE_TREE" --strict
python3 -I tools/workshop/ee.py render-2d tools/workshop/examples/act2_playable/arene/pack.json --tree "$ARENE_TREE" --map EeAreneAccueil --out /tmp/arene-accueil.png
python3 -I tools/workshop/ee.py render-2d tools/workshop/examples/act2_playable/arene/pack.json --tree "$ARENE_TREE" --map EeAreneAppui --out /tmp/arene-salle.png
```

Les rendus exigent que les `map.bin` correspondent au pack intégré. Aucune
copie cible n'était disponible ; ni application ni rendu n'ont été exécutés.
STOP avant intégration si l'entrée, la propriété des clés ou un writer devient
incertain. Aucune modification du générateur, aucun commit, GitHub, déploiement
ou redémarrage n'a eu lieu dans ce lot. Worker aw-engine, sans redélégation.
