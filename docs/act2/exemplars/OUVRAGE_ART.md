# EeOuvrage — variante de décor

Statut : proposition partielle, sans capture ni inspection visuelle. Coordonnées `(x,y)` à origine en haut à gauche. Le pack d'origine demeure la référence de gameplay ; la variante est `tools/workshop/examples/passage/pack_v2.art.json`.

## Grilles avant et après

Avant :

```text
WWWWWWWWWWWWWWWWWWWWWWWW
WWWWWWWWW~~~~~~WWWWWWWWW
W::::::::<====>::::::::W
W::::::::[----]::::::::W
WFSFFFFFF~~~~~~FFFFFFSFW
W........~~~~~~........W
W........~~~~~~........W
W........~~~~~~........W
W........~~~~~~........W
W........~~~~~~........W
W........~~~~~~.......lW
W........~~~~~~........W
W........~~~~~~........W
WWWMWWWWWWWWWWWWWWWWWWWW
```

Après :

```text
AFFFFFFFFFFFFFFFFFFFFFFB
CWRTWWWWW~~~~~~WWWWWTRWD
C::::::::<====>::::::::D
C::::::::[----]::::::::D
CFSFFFFFFD~~~~CFFFFFFSFD
C........D~~~~C........D
C........D~~~~C........D
C........D~~~~C........D
C........D~~~~C........D
C........D~~~~C........D
C........D~~~~C.......lD
C........D~~~~C........D
C........D~~~~C........D
EGGMGGGGGGGGGGGGGGGGGGGH
```

`A/B` : 539/540 ; `F` : 537 ; `C/D` : 530/528 ; `E/G/H` : 548/521/547 ; `R/T` : 514/515. Les autres caractères conservent leur sens d'origine. Le bord hors carte répète deux rangées de 529 puis 537. `M` interrompt la face basse pour la sortie ; les escaliers interrompent la paroi sous le plateau. Les deux colonnes de roche bordent le canal ; le drainage les remplace aux mêmes coordonnées que l'eau précédente.

## Motifs attestés et limites

- GraniteCave_B1F, `(0,0)` à `(31,0)` puis `(0,1)` et `(31,1)` : 539, suite de 537, 540, puis 530 à gauche et 528 à droite. Ces identifiants sont en collision 1, élévation 0 dans cette carte.
- GraniteCave_B2F, `(0,25)` à `(31,25)` : 548, suite de 521 et 547. Collision 1, élévation 0 présente dans les statistiques. L'interruption par la sortie est propre à EeOuvrage.
- GraniteCave_1F, `(12,1)` et `(13,1)` : deux 514 dans la masse 529 ; `(32,1)` : 515. Collision 1, élévation 0. Les deux paires de gravats proposées sont une recomposition, pas un fragment vanilla recopié.
- GraniteCave_1F, `(16,9)` à `(22,9)` : sol 513 ; `(17,11)` : échelle 575. Les métatuiles et paramètres d'origine restent inchangés pour le sol, l'échelle, les escaliers et le pont.
- L'eau 368 reste celle du pack. Aucun raccord eau/falaise ni appui pour le pont 699/700/701 et 707/708/709 n'est attesté par les cartes fournies. Le sertissage emploie les bords rocheux attestés, mais leur raccord à l'eau et au pont est une hypothèse visuelle. Aucune culée démontrée n'a pu être ajoutée. Les identifiants du pont et leurs paramètres proviennent du pack initial.
- La collision reste identique case par case avant et après drainage. Les élévations des cases franchissables restent identiques. Les cases bloquées du bord du canal passent de l'élévation 1 à 0 ; elles redeviennent du sol quand la règle d'origine s'applique.

## Contrôle à effectuer sur appareil

Capturer les états avant et après drainage. Examiner l'orientation des bords au contact de l'eau, la répétition de la bordure hors carte, les coins, les raccords aux escaliers et à la sortie, le support réel de la passerelle et la lisibilité de l'itinéraire vers la trappe `(22,10)`. La composition ne démontre pas encore un point focal vers cette trappe. Confirmer HUGO et le trajet sur appareil. Une capture acceptable ne peut pas être déduite des seules grilles et collisions.
