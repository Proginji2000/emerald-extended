# A — L'Anse des Balises : carte de travail

**Statut : proposition d'auteur, ni carte moteur ni relevé vanilla.** Coordonnées locales, origine nord-ouest. Chaque caractère représente un emplacement de métatuile, non une métatuile choisie. L'Anse est un petit cap habité qui rend lisible la contradiction entre une balise mobile et deux repères fixes. La côte reste praticable ; aucun naufrage ne sert de déclencheur.

```text
    01234567890123456789
00  ^^^^^^^^^^^^^^^^^^^^
01  ^^^^^^^^rrrrrrrr^^^^
02  ^^^^^^^rrfffrffrr^^^
03  ^^^^^^rrf1ff2fffrr^^
04  ^^^^^rrffffIfffffrr^
05  ^^^^rrffffffffffMfr^
06  ^^^rrfffttfffffffrr^
07  ^rrrffffttfffPfffrr^
08  rrrffffffffff...frrr
09  rfffffQfffff....ffff  → sentier de la halte
10  ssssssssfff....fffff
11  ~~~~~~~~ssssssssssss
12  ~~~A~B~C~~~~~~~~~~~~
13  ~~~~~~~~~~~~~~~~~~~~
```

`^` masse haute hors parcours ; `r` rocher bloquant entier ; `f` sol de terrasse ; `s` sable ; `~` mer ; `.` sentier ; `t` arbre 2×2 ; `1` pointe fendue, `2` sommet bas, repères fixes ; `I` Iris, `M` Maëlle ; `P` pied de la balise déplacée, inspection depuis le sud ; `Q` embarcadère, interaction depuis le nord ; `A B C` positions théoriques, visibles sur la table et non trois objets à déplacer dans l'eau. Le sentier est une trouée d'au moins deux cases ; le joueur peut rejoindre les deux PNJ depuis Q. La mer est un fond non traversable dans cette maquette : l'approche gratuite se fait par embarcation confirmée à Q. Le passage vers la halte est libre dans les deux sens après entrée. Les positions A/B/C sont des surimpressions de lecture, pas des éléments matériels à conserver après la scène.

**Composition.** Bande marine froide en bas, terrasse sableuse chaude, croissant d'ombre rocheuse en haut. La pointe fendue et le sommet bas créent une paire asymétrique ; la trace fraîche au pied de P donne une troisième lecture plus proche. Deux arbres seulement, abrités au creux du cap, et pas de rangée décorative. Q est visible depuis la plage ; pas d'herbe à rencontres imposées. Palette d'intention : eau bleu-vert, écume claire, sable ocre pâle, roche gris-violet et feuillage vert sourd. Références de production réellement documentées : `gTileset_General` + `gTileset_Petalburg` ; sable 473 et bords 464–466, 472, 474, 480–482 ; arbre complet 468/469 sur 476/477 ; roche 113/115/116, 123/124/125, 121/145/122 ; eau de rivière 368 et bords 393/394/400/402/410. `gTileset_Cave` et `GraniteCave_1F` sont la référence roche intérieure de la scène C2.4, pas une paire côtière prouvée. Ces noms désignent des tilesets et des groupes de métatuiles relevés dans Passage, **pas** des noms de palettes couleur extraits ; palettes exactes et eau marine adaptée restent à relever sur 105–109. Ne pas utiliser les numéros comme une recette côtière validée.

**Relief et couches.** Sol jouable visé élévation 3 ; masse rocheuse bloquante et mer décorative bloquante. Les repères ne sont pas franchissables. Aucun saut ni changement d'élévation sur l'itinéraire. L'arbre occupe les quatre cases, tronc bloquant et couronne à occulter selon les attributs du moteur à relever. PNJ et joueur au-dessus du sol, couronne au-dessus des sprites si les couches le permettent ; ne pas supposer que le caractère `t` spécifie les attributs réels. Fond marin, écume et bord de sable doivent être composés avec les bords réels, sans réutiliser une eau de bassin comme mer. Pour une version voxel : volume continu des falaises, faces latérales et inférieures aux limites visibles, plan d'eau et couronnes à contrôler ; aucun rendu voxel n'est fourni.

**Événements.** Après briefing C2, Maëlle décrit le repère sans conclure sur l'auteur du déplacement. Deux inspections distinctes donnent `cap_alignment` et `cap_base`. Iris propose la fiche de date ; l'interrompre ne supprime pas sa reprise. Q propose départ gratuit et retour immédiat, sans équipe Surf ; arrivée depuis Myokara et départ ne créent aucune preuve. Le sentier donne accès à la halte, sous réserve d'un graphe qualifié. Aucune rencontre imposée ; aucun PNJ ne barre l'issue. Avant briefing, descriptions locales seulement.

## Raccords dessinés : contrats cibles, non relevés

Le nord, l'ouest et le sud sont fermés par roche ou mer ; la seule connexion physique est à l'est. Q est un warp de bateau et ne prétend pas raccorder deux grilles. Vues ci-dessous : quatre colonnes de chaque côté ; rangées identiques et même élévation. Les lettres sont des familles graphiques, pas des IDs.

```text
                ANSE | HALTE PROPOSÉE
  y07           ffrr | rrff
  y08           frrr | rrrf
  y09           ffff | ffff   sentier, élév. 3
  y10           ffff | ffff   sentier, élév. 3
  y11           ssss | ssss   sable, élév. 3
  y12           ~~~~ | ~~~~   mer, bloquée
  y13           ~~~~ | ~~~~   mer, bloquée
```

La vue de l'Anse reprend ses quatre dernières colonnes ; la halte est une proposition dont la géographie et les collisions ne sont pas relevées. Aucun sommet ni arbre ne traverse la couture. La ligne d'horizon est celle de la mer au sud, continue à y12–13 dans les deux vues ; elle ne représente pas une perspective lointaine réelle. La transition f/s doit disposer de bords cohérents de part et d'autre. Vue de l'embarcadère, sans couture de carte :

```text
ANSE Q              BATEAU             QUAI MYOKARA
 f Q f       →   embarquer/retour   →   ancre à relever
 s s s             écran/warp          sol et placement à relever
 ~ ~ ~                                  eau à relever
```

**Contrôle des éléments coupés avant intégration :** arbre complet 2×2 et parité ; aucun toit, rocher ou écume multi-tuile sectionné ; bords de sable et angles de falaise aux coutures ; continuité mer et niveaux ; collisions et retour des deux côtés ; limites de caméra et couches ; aucun événement vanilla masqué ; tester le quai réel et son animation. Vérifier également l'alignement apparent des repères aux points d'observation, car le plan symbolique ne démontre pas une ligne de vue.

## Pourquoi ce n'est pas du slop

- La géométrie sert une question précise : une balise mobile contredit des points fixes.
- Les deux arbres protégés et le pied marqué racontent l'exposition au vent et l'entretien.
- Le quai reste visible : le retour fait partie de la composition, pas d'une note cachée.
- La scène permet de constater une trace sans attribuer une faute à Iris ou Horizon.

## Ce qui reste à qualifier

Raccordement réel aux cartes 105–109 et Myokara ; noms et couleurs des palettes côtières ; métatuiles, angles, collisions, occultations et points de vue ; plan de halte ; accès bateau sans CS, sauvegarde et retour ; rendu 2D et voxel, faces et appréciation humaine. Aucun aperçu ne prouve ces points.
