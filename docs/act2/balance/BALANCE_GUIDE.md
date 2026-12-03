# Acte II — propositions de courbe et d'équipes

**Statut : PARTIAL, conception non qualifiée.** Ce jeu de données n'est ni un pack de jeu ni une preuve de légalité. Les noms de personnages, espèces, types et capacités sont des identifiants de conception ; aucun dialogue ni texte de jeu n'est fourni. Références : [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md), [compatibilité](../../EMERALD_EXTENDED_COMPATIBILITY.md), [level design](../../EMERALD_EXTENDED_LEVEL_DESIGN.md), [qualification](../../qualification/MATRIX_STATUS.md). Les équipes s'inspirent de `party`, `species`, `level` et `moves` du chapitre Passage ; les champs `tier` et `position` sont nouveaux et exigent un adaptateur. Aucun branchement au jeu n'existe ici.

## Courbe proposée

À l'acceptation, prendre la médiane basse des niveaux des Pokémon présents : tri croissant, index entier `(nombre - 1) // 2`. Les valeurs doivent être des entiers de 1 à 100 et l'équipe contenir 1 à 6 membres. Bornez la médiane à 40–92 pour obtenir R. Sauvegardez R, la taille et les neuf intervalles dans la même transaction que l'acceptation ; ne recalculez jamais après changement d'équipe. Cela reste une exigence de conception : la transaction n'est pas implémentée. Pour une équipe incomplète, conserver la médiane des membres présents, signaler le risque et proposer au joueur des ressources facultatives ; ne pas inventer de membres. Une équipe de niveau inférieur à 40 rencontre un plancher plus difficile : prévoir un entraînement facultatif sans obligation de farming. La difficulté réelle reste à mesurer.

Pour chaque borne d'offset `d`, niveau = `R + floor((d * min(32, 100 - R) + 16) / 32)`. Les moitiés sont arrondies vers le haut. À haut niveau, les paliers se chevauchent ou se confondent ; c'est une limite assumée, jamais un dépassement de 100. Les Pokémon sauvages ne suivent pas cette formule. La position d'un membre est relative à la plage de référence : 0–2 pour les arènes, 0–4 pour la Ligue. Dans un intervalle comprimé `[lo, hi]`, son niveau est `lo + floor((position * (hi-lo) + largeur // 2) / largeur)`, largeur respectivement 2 ou 4. La position doit rester dans sa plage d'origine.

| Phase | Champion | Badge de maîtrise proposé | R=60 | Épreuve d'accès |
|---|---|---|---|---|
| 1 | Norman | Équilibre | 63–65 | Parcours et raccourcis |
| 2 | Bastien | Élan | 67–69 | Courants et prises |
| 3 | Roxanne | Strates | 70–72 | Couches rocheuses |
| 4 | Adriane | Braise | 73–75 | Vannes de chaleur |
| 5 | Voltère | Courant | 76–78 | Circuits |
| 6 | Alizée | Alizé | 79–81 | Courants d'air |
| 7 | Lévy et Tatia | Orbite | 82–84 | Miroirs et téléporteurs |
| 8 | Juan | Marée | 85–87 | Niveaux d'eau |
| Finale | Conseil 4, Marc, Horizon | — | 88–92 | Crise à Éternara |

Ces huit badges sont des éléments de progression séparés des badges vanilla ; ils ne changent ni les CS ni l'obéissance. Leur stockage et leur interface ne sont pas implémentés. L'ordre des phases, les épreuves, les noms de badges et l'identité de l'antagoniste sont des propositions. Marc dirige le circuit ; l'antagoniste Horizon est proposé pour la confrontation finale après la crise, sans effacer le titre du joueur. Les salles doivent conserver une sortie et des raccourcis lisibles, sans rendre une défaite irréversible.

## Équipes et exploitation

`gyms.json` contient huit champions et quatre dresseurs par arène. `league2.json` propose six combats : quatre membres du Conseil, Marc et l'antagoniste. `rematches.json` contient huit revanches de route et trois rencontres chacune pour Timmy et le rival. Le rival doit encore recevoir une équipe conditionnée par le starter : sa liste actuelle est une ébauche, pas une implémentation de choix. Les équipes utilisent des baies simples, une nature neutre Hardy, IV 15 dans chaque statistique et EV 0 dans chaque statistique. `auto_gen3` désigne un talent légal à sélectionner explicitement dans une future table par espèce ; ce n'est pas un talent résolu. Chaque liste ne contient qu'une capacité candidate, afin de limiter les hypothèses : compléter jusqu'à quatre capacités après vérification. La couverture affichée est celle des **types des espèces**, pas la couverture offensive ni l'efficacité des capacités. Les listes de types sont une table locale limitée aux espèces employées, à vérifier contre une source Gen III qualifiée.

Les équipes de gymnase ont deux membres et les champions six. Les objets visent un effet lisible, sans stratégie punitive intentionnelle. La difficulté effective, le rythme et la variété de combats ne sont pas mesurés. Les niveaux de Ligue 88–92 s'appliquent seulement à R=60 ; la compression s'applique aux autres références. Les données n'attestent pas le comportement des dresseurs, les doubles combats de Lévy et Tatia, ni la persistance des revanches.

## Exécution et limites

Les chemins des scripts demandés sous `tools/workshop/` étaient hors du périmètre d'écriture autorisé. Ils sont donc livrés dans `tools/workshop/examples/act2_balance/` :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tools/workshop/examples/act2_balance/act2_tiers.py 60 60 60 60 60 60
PYTHONDONTWRITEBYTECODE=1 python3 tools/workshop/examples/act2_balance/act2_teams_check.py --reference 60
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/workshop/examples/act2_balance -v
```

Le vérificateur contrôle la structure des 60 équipes, les numéros nationaux 1–386, les doublons d'espèce par équipe, le nombre et les doublons de capacités, une liste fermée de six baies, les positions de niveau, les champs du profil et les types contre la table locale. Il émet `STRUCTURE_ONLY`, jamais un verdict de légalité. La table de types est elle-même une hypothèse non indépendante. Il ne valide pas l'identité ni l'apprentissage des capacités par espèce et niveau, les talents disponibles par espèce, les règles d'évolution et les combinaisons de capacités, les mécaniques effectives, les objets via une table de référence, la couverture offensive, la provenance, PKHeX ou l'équilibrage humain : **NOT MEASURED**. Un nom de capacité candidat ne démontre pas sa disponibilité dans Émeraude.

Avant intégration, qualifier des tables Gen III fiables et épinglées, résoudre chaque talent, compléter et contrôler les capacités de chaque membre, traiter les variantes du rival et les combats doubles, puis tester la difficulté et la persistance. Appliquer les portes du contrat de compatibilité et ne pas présenter cette ébauche comme légale ou prête à produire tant que ces preuves manquent.
