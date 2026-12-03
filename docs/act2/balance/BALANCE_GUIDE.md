# Acte II — propositions de courbe et d'équipes

**Statut : PARTIAL, conception non qualifiée.** Ce jeu de données n'est ni un pack de jeu ni une preuve de légalité. Les noms de personnages, espèces, types et capacités sont des identifiants de conception ; aucun dialogue ni texte de jeu n'est fourni. Références : [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md), [compatibilité](../../EMERALD_EXTENDED_COMPATIBILITY.md), [level design](../../EMERALD_EXTENDED_LEVEL_DESIGN.md), [qualification](../../qualification/MATRIX_STATUS.md). Les équipes s'inspirent de `party`, `species`, `level` et `moves` du chapitre Passage ; les champs `tier` et `position` sont nouveaux et exigent un adaptateur. Aucun branchement au jeu n'existe ici.

## Courbe proposée

À l'acceptation, prendre la médiane basse des niveaux des Pokémon présents : tri croissant, index entier `(nombre - 1) // 2`. Les valeurs doivent être des entiers de 1 à 100 et l'équipe contenir 1 à 6 membres. Bornez la médiane à 40–92 pour obtenir R. Sauvegardez R, la taille et les neuf intervalles dans la même transaction que l'acceptation ; ne recalculez jamais après changement d'équipe. Cela reste une exigence de conception : la transaction n'est pas implémentée. Pour une équipe incomplète, conserver la médiane des membres présents, signaler le risque et proposer au joueur des ressources facultatives ; ne pas inventer de membres. Une équipe de niveau inférieur à 40 rencontre un plancher plus difficile : prévoir un entraînement facultatif sans obligation de farming. La difficulté réelle reste à mesurer.

Pour chaque borne d'offset `d`, niveau = `R + floor((d * min(32, 100 - R) + 16) / 32)`. Les moitiés sont arrondies vers le haut. À haut niveau, les paliers se chevauchent ou se confondent ; c'est une limite assumée, jamais un dépassement de 100. Les Pokémon sauvages ne suivent pas cette formule. La position d'un membre est relative à la plage de référence : 0–2 pour les arènes, 0–4 pour la Ligue. Dans un intervalle comprimé `[lo, hi]`, son niveau est `lo + floor((position * (hi-lo) + largeur // 2) / largeur)`, largeur respectivement 2 ou 4. La position doit rester dans sa plage d'origine.

| Phase | Champion | Badge de maîtrise proposé | R=60 | Épreuve d'accès |
|---|---|---|---|---|
| 1 | Norman | Discernement | 63–65 | Parcours et raccourcis |
| 2 | Bastien | Appui | 67–69 | Courants et prises |
| 3 | Roxanne | Mémoire | 70–72 | Couches rocheuses |
| 4 | Adriane | Sang-froid | 73–75 | Vannes de chaleur |
| 5 | Voltère | Continuité | 76–78 | Circuits |
| 6 | Alizée | Lecture | 79–81 | Courants d'air |
| 7 | Lévy et Tatia | Vigilance | 82–84 | Miroirs et téléporteurs |
| 8 | Juan | Mesure | 85–87 | Niveaux d'eau |
| Finale | Conseil 4, Aster, puis Marc | — | 88–92 | Crise à Éternara |

Ces huit badges sont des éléments de progression séparés des badges vanilla ; ils ne changent ni les CS ni l'obéissance. Leur stockage et leur interface ne sont pas implémentés. L'ordre des phases, les épreuves, les noms de badges et l'identité de l'antagoniste sont des propositions. Marc dirige le circuit. Aster affronte le joueur pendant la crise, avant sa résolution ; après les secours, Marc propose le combat de Maître interrompu. Aucun titre antérieur n'est effacé. Les salles doivent conserver une sortie et des raccourcis lisibles, sans rendre une défaite irréversible.

## Équipes et exploitation

`gyms.json` contient huit champions et quatre dresseurs par arène. `league2.json` propose six combats : quatre membres du Conseil, Aster puis Marc. `rematches.json` contient huit revanches de route et trois rencontres chacune pour Timmy et le rival. Le rival doit encore recevoir une équipe conditionnée par le starter : sa liste actuelle est une ébauche. Les équipes utilisent des baies simples, une nature Hardy, IV 15 et EV 0. Les 196 talents ont été remplacés par le premier talent non nul de la table d'espèces fournie. Certaines équipes ont reçu des capacités supplémentaires vérifiées par niveau ; beaucoup restent à une capacité. Voir [identités](TEAM_IDENTITY.md) et [journal des modifications](TEAM_CHANGES.md). La couverture affichée est celle des types des espèces ; la table locale reste à qualifier indépendamment.

Les équipes de gymnase ont deux membres et les champions six. Les objets visent un effet lisible, sans stratégie punitive intentionnelle. La difficulté effective, le rythme et la variété de combats ne sont pas mesurés. Les niveaux de Ligue 88–92 s'appliquent seulement à R=60 ; la compression s'applique aux autres références. Les données n'attestent pas le comportement des dresseurs, les doubles combats de Lévy et Tatia, ni la persistance des revanches.

## Exécution et limites

Les contrôles structurels fonctionnent sans source externe. Pour ajouter les preuves disponibles dans un arbre fourni en lecture seule :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tools/workshop/examples/act2_balance/act2_teams_check.py --reference 60 --tree "$EE_GEN3_TREE"
EE_GEN3_TREE="$EE_GEN3_TREE" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/workshop/examples/act2_balance -v
```

L'option `--tree` est prioritaire sur `EE_GEN3_TREE`. Sans chemin, le vérificateur émet `STRUCTURE_ONLY` et les tests de source sautent. Avec l'arbre partiel fourni, il émet `PARTIAL` : 60 équipes, 196 emplacements, 196 talents concordants, 229 capacités prouvées par niveau et 9 capacités sans preuve par cette voie pour R=60. Aucun emplacement n'est entièrement qualifié. Les capacités non prouvées ne sont pas déclarées illégales : une CT/CS, un tuteur, une reproduction ou une pré-évolution peuvent apporter une preuve complémentaire.

La correspondance entre numéros nationaux et noms utilise l'ordre du fichier de catégories Pokédex déjà présent dans le dépôt ; le script contrôle sa taille et quatre repères. Les tables lues dans l'arbre externe ne sont pas copiées. Le contrôle par niveau considère la table de l'espèce finale : il ne modélise ni pré-évolutions, ni synchronisation des acquisitions, ni compatibilité entre capacités. L'arbre fourni ne contient pas les tables nécessaires aux évolutions, CT/CS, tuteurs et reproduction. Il ne valide pas non plus les objets, la provenance, PKHeX, l'IA, les combats doubles ou l'équilibrage humain. Ne présentez aucune équipe comme légale ou prête à produire avant ces contrôles.
