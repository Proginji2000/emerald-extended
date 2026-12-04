# Anse jouable — point de reprise

## STATUS

**PARTIAL : reprise du terrain après le refus visuel de la v3.** Les contrôles
hors moteur passent. La validation stricte sans arbre renvoie **2**, car les
contrôles moteur restent non mesurés. Le candidat local est dans
`tools/workshop/examples/act2_playable/anse/pack.json`. Le rendu 2D v3 a été lu ;
aucun nouveau rendu, build, essai en jeu ou examen indépendant n'a été exécuté
ici. La composition et la jouabilité sur cible restent à qualifier.

## RESULT

Les trois repères existent dans les métatuiles de la carte. Depuis (5,6) ou
(6,6), la balise en (7,6), la pointe en (9,6) et le petit sommet en (12,6)
forment un rayon horizontal, dans cet ordre. Les deux autres positions de la
balise sont hors de ce rayon. Toutes les coordonnées commencent à zéro.

| Élément | Emplacement réel | Représentation |
|---|---|---|
| Balise initiale / essai / solution | (7,8) / (7,7) / (7,6) | Bois du panneau existant, métatuile 3 |
| Pointe | (9,6) | Rocher terrestre sur sable, métatuile 226 |
| Petit sommet | (11,6)–(13,8), ancrage (12,6) | Crête 115/113/116, paroi 123/124/125, pied 121/145/122 |
| Iris / Maëlle / GOÉLISE | (4,4) / (8,9) / (6,7) | Objets PNJ existants |
| Arrivée / passeur de retour | (5,9) / (3,9) | Accès scripté après la Ligue, retour vers Myokara |
| Pente vers le palier | (18,13) / (19,13) | Moitiés 175/207 ; accès entre plage et herbe |

Les coordonnées des repères, des points de vue et des PNJ sont conservées.
Seuls l'empreinte du rocher et l'emplacement de la pente changent. La pointe
occupe une case au lieu de quatre. Le cadre géométrique des ancrages reste
celui de la v3 ; la taille perçue des nouvelles silhouettes reste à examiner.

Le joueur demande à Maëlle de déplacer la balise d'un cran. Il peut refuser,
essayer les trois positions et revenir regarder près de GOÉLISE. Le Pokémon
indique le voisinage du point de vue, participe à l'effort et réagit à la
réussite. Les PNJ donnent le contexte, sans coordonnées ni raisonnement de
résolution. La réussite est constatée sur le rayon, puis la balise reste calée.
L'auteur du déplacement initial reste incertain.

## CHANGES

- Carte **24 × 22**. La côte entaille désormais l'ouest près de (2,6), puis
  forme une crique au sud vers (11,17) et un retrait à l'est vers (21,17).
  Deux avancées sableuses restent accessibles à pied, jusqu'à (7,16) et
  (16,17). Leur géométrie remplace la descente régulière de la côte v3.
- Frange d'estran entre la mer 368 et le sable sec 292 : bords 283/291/293,
  angles 299/300/301 et raccords rentrants 317/325/326. Les coins de sable
  sont partagés entre cellules voisines. Cette frange utilise le dessin
  côtier natif ; sa couleur, son animation et sa largeur perçue restent à
  vérifier au rendu. Les métatuiles 284/285/318 complètent la légende de cette
  même famille, sans être placées dans ce candidat.
- Bord herbeux bas au nord : herbe 1, touffes 13, transition sable/herbe 281,
  à l'élévation 3 de la plage. Un éperon rocheux en (0,0)–(2,2) interrompt
  cette bande. Les amas sur sable sont en (6,3)/(7,3)/(6,4), puis sur l'avancée
  en (7,15)/(8,15)/(8,16). La pointe (9,6) reste distincte sur le rayon.
- Palier est d'élévation 4. La paroi recule par deux décrochements complets
  144/137 en (14,4)–(15,4) et (15,9)–(16,9). La pente 175/207 en
  (18,13)–(19,13), d'élévation 0, rejoint l'herbe au nord et le sable au sud.
- Quatre bosquets disjoints remplacent la grille. Origines des arbres :
  groupe nord (17,0)/(19,0)/(19,2), arbre (22,1), groupe est (21,5)/(21,7),
  groupe sud (17,10)/(19,10). Sommets 468/469, lisières 470/471, raccords
  internes 476/477, racines 484/485 et coins 486/487. Des passages herbeux
  séparent les groupes ; les racines finissent sur l'herbe du palier.
- Récifs voisins en (0,14), (0,17), (2,17), chacun complet sur deux cases par
  deux avec 336/337/344/345, entièrement dans l'eau. La bordure extérieure
  répète l'eau 368.
- `cap_alignment` conserve `flag:0x0110` et mémorise le premier regard.
  `cap_base` conserve `flag:0x0111` et verrouille la réussite.
  `balise_position` utilise uniquement `var:0x0102`, valeurs 0/1/2.
  Cette variable remplace l'ancien alias et compteur `inspections`.
- Les règles de chargement reconstruisent une seule balise depuis la variable.
  Sol et balise partagent l'élévation 3 : `setmetatile` ne change pas cette
  élévation. Les interactions sur la balise restent descriptives ; seule
  Maëlle la déplace. Aucune case depuis laquelle on lui parle ne reçoit la balise.
- Les dialogues, scripts, règles de chargement, événements et PNJ de la v3
  sont conservés. Les deux rochers cités par GOÉLISE sont la pointe et le
  petit sommet. L'humour, l'observation et le rôle du Pokémon restent ceux
  décrits plus haut.
- `check_anse.py` contrôle aussi le fond sableux de la pointe, tous les
  raccords côtiers, les deux avancées, les décrochements de falaise, les
  bosquets séparés et la nouvelle pente. Les visées, trajets avec PNJ,
  refus, cycle d'essais et verrou final restent contrôlés.

**FAIT — références lues.** Le condensé local `engine-digest/vanilla_layouts.txt`
est lisible. Myokara (`DewfordTown_Layout`) emploie le rocher terrestre 226 et
le sable 292. La Route 104 fournit les retraits côtiers, les transitions
sable/herbe, les décrochements 144/137, la pente 175/207 et les lisières
forestières. La Route 103 complète la référence des rochers et raccords
d'arbres. Seule leur partie General est utilisée : tous les IDs sont < 512,
donc compatibles avec la paire General/Petalburg conservée.

**FAIT — tables natives lues seules.** Les 48 IDs de la légende ont chacun une
définition non vide dans une table General locale. Les quatre entrées basses
de 226 sont identiques à celles du sable 292. Sa couche haute utilise les
sous-tuiles 88/89/104/105, palette 3, identifiées comme `sand_boulder` par
`3ds_port/scripts/voxel_props.py`. Cela établit le remplacement du fond d'eau
par le sable dans les données. Le condensé et les tables ne sont pas copiés
dans le dépôt. Le candidat 329 reste exclu : c'est une clôture.

## VERIFICATION

Commandes hors moteur, depuis la racine du worktree :

```sh
python3 tools/workshop/examples/act2_playable/anse/check_anse.py
python3 tools/workshop/ee.py validate tools/workshop/examples/act2_playable/anse/pack.json --strict
(cd tools/workshop && python3 -m unittest discover -s tests)
git diff --check
```

Résultats constatés : validateur Anse **PASS**, code 0 ; suite complète
**194 tests PASS**, code 0, dont 28 tests Anse (190/24 avant cette reprise) ;
`git diff --check` **PASS**, code 0. La validation stricte du pack renvoie
**2 / PARTIAL**, sans erreur de pack : `native_ids.json`, les constantes
moteur et la largeur des textes ne sont pas vérifiés sans `--tree`.

Le validateur générique atteint 279 cases, toutes avec retour, dans les huit
combinaisons de règles examinées. Le graphe avec les quatre PNJ bloquants
atteint **275 cases, toutes avec retour**, pour chacune des trois positions
de la balise. Les deux avancées et le palier sont accessibles. Les tests
négatifs couvrent le retour du rocher marin sur sable, les coins côtiers
cassés, une côte aplatie, une grille forestière complète, les ruptures de
falaise, une pente coupée et une racine sans herbe. Les contrôles antérieurs
de l'énigme restent actifs, dont le cycle d'observation/déplacement 0 → 1 → 2 → 0,
les refus, l'absence de réponse donnée par un PNJ et le verrou de réussite.

## RISKS

**NOT MEASURED sur ce candidat :** nouveau rendu 2D, aspect réel des métatuiles,
raccords graphiques et couleurs, lisibilité du petit rocher terrestre,
occultation voxel, sprites des PNJ, animation de l'effort, largeur et encodage
des dialogues, disponibilité des clés et coordonnées sur l'arbre cible,
sauvegarde/reprise native et recette console. Le test de cadrage porte sur les
ancrages dans un cadre 15 × 10 supposé ; il ne mesure pas les silhouettes.
Les rayons sont géométriques en vue du dessus, sans simulation de caméra 3D.

Une sauvegarde ayant joué l'ancien Anse v2 peut contenir ces mêmes clés avec
leur ancienne signification. Aucune migration n'a été créée : commencer la
recette avec un état Anse neuf sur une copie de sauvegarde. Ne pas effacer de
clés sur une sauvegarde utilisateur pour contourner cette limite.

## NEXT ACTION

Le coordinateur produit les rendus 2D/voxel, effectue la relecture indépendante
et poursuit la qualification moteur. Ce sandbox ne fournit pas WSL.
Utiliser une copie préparée et qualifiée de l'arbre, avec ses clés et son
`android_port` compatibles. Définir `ANSE_TREE` et `ANSE_PY` avec les chemins
locaux réels ; le Python choisi doit disposer de Pillow pour le rendu 2D.
**STOP au premier échec**, conflit de clés, constante absente ou occupation de
coordonnée. Les commandes suivantes sont à exécuter par le coordinateur :

```sh
ANSE_REPO="$HOME/projects/emerald-extended-wt/art-anse"
ANSE_PACK="$ANSE_REPO/tools/workshop/examples/act2_playable/anse/pack.json"
ANSE_EE="$ANSE_REPO/tools/workshop/ee.py"
: "${ANSE_TREE:?Définir la copie moteur qualifiée}"
: "${ANSE_PY:?Définir le Python qualifié avec Pillow}"
"$ANSE_PY" "$ANSE_EE" validate "$ANSE_PACK" --tree "$ANSE_TREE" --strict
"$ANSE_PY" "$ANSE_EE" apply "$ANSE_PACK" --tree "$ANSE_TREE" --patches "$ANSE_REPO/patches/pokeemerald"
"$ANSE_PY" "$ANSE_EE" build --tree "$ANSE_TREE" --repo "$ANSE_REPO" --out "$ANSE_TREE/.ee/out" --python "$ANSE_PY"
"$ANSE_PY" "$ANSE_EE" render-2d "$ANSE_PACK" --tree "$ANSE_TREE" --map EeAnse --out "$ANSE_TREE/.ee/out/anse-2d.png"
"$ANSE_PY" "$ANSE_EE" render-voxel "$ANSE_PACK" --tree "$ANSE_TREE" --map EeAnse --at 5,6 --out "$ANSE_TREE/.ee/out/anse-voxel-5-6.png" --python "$ANSE_PY"
"$ANSE_PY" "$ANSE_EE" render-voxel "$ANSE_PACK" --tree "$ANSE_TREE" --map EeAnse --at 6,6 --out "$ANSE_TREE/.ee/out/anse-voxel-6-6.png" --python "$ANSE_PY"
```

Ces rendus fixes lisent la disposition initiale ; ils ne jouent pas le script
de déplacement. En jeu, essayer 0 → 1 → 2 → 0, refuser une demande, vérifier
les déplacements visibles, revenir sur le rayon en position 2, puis reparler
aux PNJ. Vérifier le verrou, le retour à Myokara et le rechargement d'une
sauvegarde avant/après réussite. Contrôler particulièrement la silhouette de
la pointe terrestre, les deux criques et avancées, la frange d'estran, le bord
herbeux nord, le sommet, les décrochements de paroi et les quatre bosquets.
La pointe est plus petite qu'en v3 : vérifier qu'elle reste un repère lisible
depuis les deux vues, sans indice explicite ajouté aux PNJ. Garder les
artefacts moteur hors du dépôt. Travail local, non publié ; aucun commit.
