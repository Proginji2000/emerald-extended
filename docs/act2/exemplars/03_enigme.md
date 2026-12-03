# D — Deux vues pour une balise

**Situation.** C2.3. La mer a déplacé ou quelqu'un a réglé une balise : on l'ignore. Maëlle veut une proposition réversible avant d'envoyer son équipe. Le joueur compare deux vues de la même rangée de trois positions. Cette proposition précise la scène narrative C2.3 et remplace, pour cet exemple, les trois sélecteurs directionnels schématiques de `level/CHAPTERS_01_02.md` ; arbitrage éditorial requis.

```text
                     N
 cap : pointe fendue •─── alignement ─── A   B   C
 halte : amer bas    •─── alignement ─────── B   C
                                      chenal : A interdit
```

Ce dessin exprime des ensembles, pas une perspective à l'échelle : A, B, C sont trois mouillages possibles, étiquetés sur la table ; les deux vues matérialisées en jeu doivent rendre visibles ces exclusions. Depuis le cap, le repère ancien ne correspond qu'à A ou B ; depuis la halte, il ne correspond qu'à B ou C. Le chenal interdit A. Seul B satisfait les deux observations et garde le chenal dégagé. Les deux vues suffisent à isoler B. Le chenal élimine aussi A une fois la vue du cap connue : la seconde vue est donc une vérification indépendante exigée par Maëlle, pas une nécessité mathématique pour un joueur qui a déjà lu le chenal.

**Indices dans le monde, en ordre libre.** Au cap, Maëlle invite à comparer le sommet fendu avec le gabarit à deux traits : « A et B restent dans le couloir du cap ; C sort du trait. » La base porte une trace fraîche, sans nom de responsable. À la halte, le gardien pose son gabarit : « A disparaît derrière l'amer. B et C restent visibles. » Le registre donne la traction et l'heure ; il n'est pas un code. Sur la table, un croquis de chenal indique A comme espace à laisser libre. Les gabarits et étiquettes sont lisibles en texte et en forme ; aucune couleur, audition, météo ou mémoire d'une cinématique n'est indispensable. Chaque lecture s'ajoute au carnet après inspection, sans emporter les registres.

**Action.** Après `cap_alignment`, `cap_base`, `test_date`, `halt_log`, `halt_alignment`, choix A/B/C ou « Relire / Plus tard » chez Maëlle. Un mauvais choix ne déplace rien : A « Le chenal serait barré ; regardons aussi la halte. » C « Depuis le cap, ce point sort du gabarit. » B : proposer le contrôle depuis la halte, puis l'équipe effectue la pose en ellipse. `buoy_plan` suit l'accord ; `buoy_verified` exige une inspection du trajet et du retour depuis le quai. Si le joueur quitte après la pose, le contrôle reste proposé au retour. Aucun verrou sur les sorties, aucune pénalité, aucun consommable, aucun délai réel.

**Modèle testable.** `solver.py` calcule l'intersection et distingue preuves, choix et contrôle ; `test_solver.py` énumère les huit combinaisons de présence de contraintes, les trois choix et les états de reprise. Ce modèle démontre sa propre cohérence logique seulement, pas la visibilité des indices ou le fonctionnement d'un moteur.

## Pourquoi ce n'est pas du slop

- Le joueur réconcilie deux observations imparfaites ; un seul point de vue ne suffit pas.
- Le chenal vide est une contrainte de navigation, pas une porte déguisée.
- La correction matérielle appartient aux personnes qui entretiennent la côte.
- Le contrôle du retour sépare une hypothèse plausible d'un résultat constaté.

## Ce qui reste à qualifier

Maquettes de visées réellement lisibles, emplacement des gabarits, chaînes FR et variantes ; conflits avec la version directionnelle antérieure ; sauvegarde entre pose et contrôle ; accessibilité, moteur et essais de joueurs sans indice oral.
