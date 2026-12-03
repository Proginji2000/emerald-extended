# Anse jouable — point de reprise

**STATUS : PARTIAL.** Le pack ee-pack/2 est créé et validé hors arbre. Il n'est
pas qualifié jouable sur la cible : aucun rendu, build, essai en jeu ou contrôle
sur un arbre moteur complet et de provenance vérifiée n'a été effectué.

## Carte et événements

Origine nord-ouest, coordonnées à partir de zéro. Grille effective du pack :

```text
00 LRRRRRRRRRRRRRRRRRRU
01 lrrrrrrrrrrrrrrrrrru
02 bccccccccccccccccccd
03 ssssSssssSssssssssss
04 ssssssssssssssssssss
05 ssssssssssssssssssss
06 ssssssABsABsssssssss
07 ssssssCDsCDsssSsssss
08 ssssssssssssssssssss
09 sssSssssssssssssssss
10 ssssssssssssssssssss
11 eeeeeeeeeeeeeeeeeeee
12 ~~~~~~~~~~~~~~~~~~~~
13 ~~~~~~~~~~~~~~~~~~~~
```

`s` = 292 sable ; `S` = 3 panneau/repère ; `e` = 300 bord marin ; `~` = 368
mer ; `L/R/U` = 115/113/116 crête ; `l/r/u` = 123/124/125 paroi ; `b/c/d`
= 121/145/122 pied ; `AB/CD` = 468/469 et 476/477. Chaque arbre occupe
2 × 2 cases. Les valeurs de collision et d'élévation figurent dans la légende
JSON. Les deux éléments d'alignement sont des panneaux, pas des sommets
représentés : leur alignement visuel reste à construire et à contrôler.

Iris est en (11,5), Maëlle en (16,6). Inspection de l'alignement en (4,3),
inspection du pied en (14,7). Le panneau de départ est en (3,9). Chaque
inspection pose son flag une fois et incrémente une fois le compteur partagé.
Les clés réservées sont `flag:0x0110`, `flag:0x0111` et `var:0x0102`.
La scène de briefing et la fiche de date complète ne sont pas intégrées ; les
répliques restent descriptives et ne concluent pas sur l'auteur du déplacement.

L'accès proposé utilise un passeur ajouté à Myokara (`MAP_DEWFORD_TOWN`) en
(10,12), après `FLAG_SYS_GAME_CLEAR`. Son script demande confirmation et mène
à l'Anse en (5,9). Le panneau de l'Anse demande confirmation pour revenir à
Myokara en (9,12). Il n'y a pas de raccord physique vers la halte : celle-ci
n'est pas fournie. L'embarcation est suggérée par le passeur et le texte ; aucun
bateau ni quai inédit n'est dessiné. Sur un arbre temporaire non identifié, les
deux coordonnées de Myokara sont libres dans le relevé des événements et le
sol est franchissable ; ce contrôle n'établit pas l'état de l'arbre cible.

## Références et limites des métatuiles

- Route103 (0,0)–(1,1) : motif d'arbre 468/469, 476/477, collision 1,
  élévation 0. Route103, rangées 0–4 : motifs de crête et paroi 113, 115,
  116, 123, 124 et 125 ; pieds 121, 145 et 122, rangées 4–6.
- Route104 (23,75)–(23,77) : sol 292, bord 300, eau 368. Le motif aide à
  identifier le rôle de ces IDs ; collision 1 et élévation 1 pour 300 et 368
  sont aussi observées sur Route104 (8,47) et (9,49), respectivement.
- Le panneau 3 en collision 1, élévation 0 figure dans Route104 et dans le
  pack Passage d'origine. Le sol 292 est en collision 0, élévation 3 dans
  Route104 et Myokara. L'eau 368 bloquée est décorative ; aucune navigation
  Surf n'est prévue ici.
- Les IDs 1 et 4 existent également dans la légende mais ne sont pas placés.
  Les groupes employés proviennent du primaire General partagé ; le secondaire
  de l'Anse est Petalburg. Aucun ID non présent dans les sources autorisées
  n'a été ajouté. L'inférence des rôles et l'assemblage ne prouvent pas la
  continuité graphique ni le comportement visuel sur la cible.

## Contrôles et application ultérieure

1. Exécuter `python3 -I tools/workshop/examples/act2_playable/anse/check_anse.py`.
2. Exécuter `python3 -I tools/workshop/ee.py validate tools/workshop/examples/act2_playable/anse/pack.json` et la suite `python3 -I -m unittest discover -s tools/workshop/tests`.
3. Sur une copie préparée de l'arbre moteur qualifié, vérifier la disponibilité
   des clés, l'occupation des coordonnées et les conflits de numéros de carte.
   Exécuter `python3 -I tools/workshop/ee.py validate tools/workshop/examples/act2_playable/anse/pack.json --tree <copie> --strict`.
4. Après ces contrôles, appliquer sur cette copie seulement : `python3 -I tools/workshop/ee.py apply tools/workshop/examples/act2_playable/anse/pack.json --tree <copie> --patches <dépôt>/patches/pokeemerald`. Construire selon `docs/workshop/WORKFLOW_CONTENT.md`.
5. Faire capturer et contrôler la carte par le coordinateur. Tester les deux
   trajets, les refus de traversée, les inspections répétées, le compteur,
   les dialogues, la sauvegarde et la reprise avant toute qualification.

Le validateur `tools/workshop/ee_validate.py --json` attend un manifeste de
schéma 1, pas un pack ee-pack/2. Son lancement direct sur ce pack échoue avec
« schema : version 1 attendue ». Le contrôle adapté au pack est `ee.py validate`.
L'essai `--tree` sur l'arbre temporaire s'est arrêté sur `src/fonts.c` absent ;
cet arbre est incomplet et sa provenance Git est inconnue.

**À contrôler visuellement :** raccord sable/mer, couleurs, couronnes et
occultation, limites de caméra, absence de roche ou d'écume coupée, lisibilité
des repères, cohérence des panneaux, présence d'un quai et caractère naturel
de la composition. Les éléments Q et halte de la maquette ne sont pas encore
réalisés. Aucun aperçu d'image n'a été observé.
