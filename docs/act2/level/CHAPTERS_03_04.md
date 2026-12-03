# Acte II — niveaux des chapitres 3 et 4

**Statut : PARTIAL, conception non approuvée et non intégrable.** Ces grilles sont des secteurs schématiques, pas des cartes moteur. Les noms et les contenus reprennent l'atlas, le graphe et le scénario ; aucun raccordement physique nouveau n'est attesté. Les références vanilla servent de contexte, non de preuve des dimensions ou des collisions.

## Contrat de lecture

Les plans font 15 colonnes × 9 lignes. Origine `(0,0)` en haut à gauche ; x augmente vers l'est, y vers le sud. `A/B` sont des accès conceptuels, pas des connexions certifiées ; `.` sol libre schématique ; `#` relief ou limite ; `~` eau ou lave infranchissable ; `g` herbe ; `C` indice ; `T` dresseur ; `O` objet ; `P` point d'intérêt ; `X` interaction d'énigme. Les portées de vue sont des cases de plan, à recalculer sur la carte réelle. Un sol libre n'atteste pas une collision moteur. Les propositions d'objets, dialogues de terrain, niveaux et placements ne sont pas alloués.

Le contrat de l'atlas exige une sortie gratuite de toute zone de mission ; défaite et Téléport doivent mener à une ancre de soin qualifiée. Ces gardes et retours sont des exigences de mission, non des propriétés réalisables dans le format simple actuel. Aucune maquette `ee-pack/1` n'est livrée : ce format ne porte pas les gardes de mission et ses connexions statiques ouvertes ne peuvent représenter ce contrat sans le contredire. Ne pas inventer ni déduire une garde à partir du pack.

## Chapitre 3 — Mérouville, littoral et mine du Sillage

**Jalon.** Après la maîtrise 2 et le dossier remis à Bastien, le joueur rejoint Mérouville par les accès ordinaires. Roxanne reçoit les éléments du rapport côtier, puis l'enquête distingue indices géologiques, archives de Devon et inspection publique du chantier. L'épreuve de maîtrise 3 vient après la présentation des preuves. La mine du Sillage est le lieu de mission de l'atlas ; son entrée et son verrou physique restent à qualifier. Le scénario du chapitre 3 (C3-M) précise que les versions d'archives et le montage doivent être confrontés, le mode local préparé, puis le résultat du test contrôlé consigné. L'équipement Horizon est un objet d'enquête et de sécurité ; il ne devient ni une clé de progression consommable, ni une CS.

### 3A — Mérouville, parvis et relevé de façade

```text
    012345678901234
 0  ###############
 1  #....C........#
 2  #..P......O...#
 3  #.............#
 4  A......X......B
 5  #..T..........#
 6  #......g......#
 7  #.............#
 8  ###############
```

**Parcours.** Entrer par A, relever C, examiner P et O, puis utiliser X pour présenter le relevé à Roxanne ou au bureau d'enquête. B représente la sortie vers le trajet vanilla, sans indiquer de bord de carte précis. Le retour par A reste libre. Le parvis est public ; aucun accès à la mine ne s'ouvre par simple présence.

| Élément | Proposition |
| --- | --- |
| C (5,1) | Repère de roche fixe à comparer aux balises du dossier côtier. Il décrit une observation, pas une origine certaine. |
| P (3,2) | Tableau public de travaux, indiquant la zone de livraison sans exposer de colis privés. |
| O (10,2) | Potion, une fois ; détour facultatif, retour sur l'allée. |
| T (3,5) | Ouvrier en pause, regarde est sur 3 cases `(4,5)–(6,5)` ; combat facultatif, équipe à équilibrer avec la progression réelle. |
| X (7,4) | Remise du relevé. Les sites déjà observés sont rappelés ; la remise n'efface aucun indice et ne duplique pas la copie du dossier. |

**Énigme — repère ou interprétation.** Deux fiches montrent le même repère rocheux : une fiche de terrain et une légende d'archive. Associer la position observée à la légende donne « repère côtier », pas « cause du chantier ». Solution : sélectionner la fiche de terrain, puis l'annotation « repère côtier ». Une erreur affiche les deux formulations et permet un nouvel essai. La résolution ne remplace ni l'inspection ni les archives exigées par C3-M.

### 3B — Route 115 et chemin côtier

```text
    012345678901234
 0  ###############
 1  #....C.....~..#
 2  #..gg......~..#
 3  #..gg..P......#
 4  A.............B
 5  #....T.....O..#
 6  #......##.....#
 7  #.............#
 8  ###############
```

**Parcours.** Suivre le chemin de A vers B et prendre la branche littorale facultative au nord-est. C et P livrent deux observations distinctes ; revenir sur le même chemin. L'eau n'est pas traversable à pied et aucun Surf n'est requis pour les indices principaux. Le plan ne crée ni connexion directe avec la mine ni raccourci vers Mérouville.

| Élément | Proposition |
| --- | --- |
| C (5,1) | Balise fixe, altitude et orientation visuelle à relever sur place. |
| P (7,3) | Vue du rivage et annotation sur le changement d'alignement ; texte à harmoniser avec les fiches de scénario. |
| T (5,5) | Randonneur, regarde nord sur 3 cases `(5,4)–(5,2)` ; combat contournable par le bord ouest. |
| O (11,5) | Huile, une fois, cul-de-sac de deux pas maximum dans le plan ; aucun objet de quête requis. |

**Énigme — comparer deux visées.** Aux points C et P, relever la direction de la balise par rapport à une roche immobile. À un pupitre facultatif, choisir entre « roche déplacée » et « balise désalignée ». Solution : « balise désalignée », car le repère rocheux est commun aux deux vues et la balise varie. Un indice explicite rappelle que la roche sert de référence. L'échec ne change ni l'état du passage ni les autres relevés.

### 3C — Mine du Sillage, zone de mission proposée

```text
    012345678901234
 0  ###############
 1  #R....C....R..#
 2  #.....##......#
 3  #..P..##..O...#
 4  A.............B
 5  #....T....X...#
 6  #R....##....R.#
 7  #.............#
 8  ###############
```

`R` désigne ici une paroi schématique, sans métatile assigné. **Parcours.** A est l'ancre d'entrée et B le retour permanent, à rendre accessible depuis toute branche et tout état de mission. La galerie centrale donne accès à C, P, puis X ; la poche O est facultative. Avant l'entrée, afficher le prérequis de maîtrise 2 et laisser le joueur repartir. Une fois entré, la mission ne doit pas refermer B après remise, combat ou interaction. Le fallback après défaite/Téléport doit être un centre de soin mesuré, pas un warp supposé.

| Élément | Proposition |
| --- | --- |
| C (6,1) | Étiquette lisible sur une pièce d'équipement, sans retirer l'équipement du joueur. |
| P (3,3) | Plan de montage local et repère de sécurité ; état antérieur conservé pour comparaison. |
| O (11,3) | Rappel, une fois, hors branche principale. |
| T (5,5) | Technicien de chantier en duel facultatif, regarde ouest sur 3 cases `(4,5)–(2,5)` ; son dialogue ne révèle pas la solution. |
| X (10,5) | Poste de consignation du test contrôlé, activable uniquement après comparaison des deux versions, inspection et préparation du mode local. Répéter la lecture ne répète pas l'action. |

**Énigme — réconcilier deux versions.** Le dossier d'archives présente la version nominale ; l'inspection terrain montre le limiteur local et une commande distante. Le joueur doit associer chaque pièce à sa version, repérer que le repère de décharge manque à la commande active, puis choisir le mode local préparé avant de lire le résultat. Solution : ne pas confondre limiteur local et commande distante ; consigner le montage en mode local, puis vérifier le résultat documenté. Les étapes sont réversibles avant engagement ; après engagement, le journal indique l'étape exacte. Aucun objet consommable, déplacement de roche ou compétence Pokémon n'est une clé. Les scripts et états doivent suivre C3-M (`archives`, `terrain`, `local engagé`, `résultat lu`, remise), sans prétendre être implémentés par ce plan.

**Références vanilla à relever.** Mérouville et Route 115 sont les références de contexte du scénario et du jeu d'origine. Le dossier source ne fournit pas de relevé des dimensions, événements, collisions, objets, dresseurs ni lignes de vue des cartes correspondantes. Pour la mine, la Grotte Granite 1F/B1F des chapitres précédents donne seulement des références de langage visuel cave ; ne pas réutiliser ses mesures comme si elles décrivaient la mine du Sillage. Mesurer les cartes vanilla et l'arbre exact avant tout raccordement ou placement.

## Chapitre 4 — routes 113–114, déviation montagneuse et Vermilava

**Jalon.** Après maîtrise 3, le chapitre ouvre l'enquête d'Adriane et le col des Cendres. Le graphe pose cette phase comme indépendante de la phase 5 de Lavandia ; ne pas rendre l'une obligatoire pour l'autre. La déviation montagneuse est un parcours d'observation et de sécurité, pas une nouvelle liaison présumée entre les routes. La mission doit fournir retour gratuit, abandon possible et reprise des observations.

### 4A — Route 113, cendre et abri

```text
    012345678901234
 0  ###############
 1  #..C....gg....#
 2  #......gg..O..#
 3  #..P...gg.....#
 4  A.............B
 5  #....T........#
 6  #........##...#
 7  #.............#
 8  ###############
```

**Parcours.** Aller de A vers B en longeant la poche de cendre figurée par `g` ; le chemin dur reste libre. L'abri P est une halte et un point de lecture, pas un verrou climatique. Aucun compteur de cendre, dégâts périodiques ou objet de protection obligatoire.

| Élément | Proposition |
| --- | --- |
| C (3,1) | Jauge visuelle fixe : noter accumulation et direction du vent sans déduire une alarme. |
| P (3,3) | Panneau d'abri indiquant le trajet de repli connu. |
| T (5,5) | Chercheuse, regarde nord sur 3 cases `(5,4)–(5,2)` ; évitable par le côté est. |
| O (11,2) | Antidote, une fois, branche courte avec sortie ouverte. |

**Énigme — ordre des relevés.** Un registre de l'abri demande de comparer la jauge avant puis après la zone de cendre. Solution : relever C, traverser l'allée sûre, puis relire P ; l'interface accepte les deux lectures dans n'importe quel ordre et les classe par point, évitant une exigence de séquence fragile. Une comparaison correcte identifie un changement d'accumulation, sans conclure seule à une panne d'alarme.

### 4B — Route 114, approche de la déviation

```text
    012345678901234
 0  ###############
 1  #....C........#
 2  #..##......P..#
 3  #..##.........#
 4  A.............B
 5  #.......T.....#
 6  #..O......##..#
 7  #.............#
 8  ###############
```

**Parcours.** Le corridor A–B figure la route publique. L'embranchement P est un relevé de consigne, non une nouvelle sortie. Le relief `##` détourne localement le chemin sans imposer de capacité Pokémon. C donne la consigne d'alarme à comparer aux traces de la déviation.

| Élément | Proposition |
| --- | --- |
| C (5,1) | Copie de consigne publique ; aucune manipulation d'équipement actif sur la route. |
| P (11,2) | Point d'observation du ravin et de la signalisation. |
| T (8,5) | Dresseur de passage, regarde ouest sur 3 cases `(7,5)–(5,5)` ; contournable au nord. |
| O (3,6) | Super Potion, une fois, accès facultatif. |

**Énigme — alarme et trace.** Choisir quelle pièce suffit à établir un défaut : consigne seule, trace seule, ou comparaison. Solution : comparaison de la consigne d'origine avec la trace horodatée de la déviation ; aucune des deux isolément n'établit la séquence. Mauvaise réponse : retour au panneau avec l'indice « une consigne décrit l'attendu, une trace décrit un événement ». Aucun choix ne déclenche l'alarme ni ne ferme une route.

### 4C — Déviation montagneuse, accès au col des Cendres

```text
    012345678901234
 0  ###############
 1  #.....C.......#
 2  #.###....###..#
 3  #.....P.......#
 4  A......##.....B
 5  #..T...##..O..#
 6  #......##.....#
 7  #......X......#
 8  ###############
```

**Parcours.** Le sentier contourne deux éperons rocheux et rejoint X par l'allée centrale. P permet de s'arrêter et relire le relevé ; O est un renfoncement avec retour libre. B est l'accès conceptuel au col, pas une connexion vanilla prouvée. Prévoir un retour à A depuis chaque plateau sans saut à sens unique. Le joueur peut retourner à Vermilava avant ou après la remise ; ne pas imposer la branche de Lavandia.

| Élément | Proposition |
| --- | --- |
| C (6,1) | Repère de roche et note de direction du vent. |
| P (6,3) | Table comparative des observations de 113 et 114. |
| T (3,5) | Montagnard, regarde est sur 3 cases `(4,5)–(6,5)` ; duel facultatif, aucun blocage d'allée. |
| O (11,5) | Hyper Potion, une fois, poche accessible des deux côtés. |
| X (7,7) | Remise et préparation du dossier du col ; retour possible même après validation. |

**Énigme — reconstituer la séquence sans déclencher le système.** Ordonner les trois cartes : consigne initiale, observation de la route, trace de l'alarme. Solution : consigne → observation → trace ; l'observation fournit le contexte et la trace atteste l'événement. Choix incorrect : afficher les cartes et leurs dates, sans reset ni combat forcé. La remise déverrouille le jalon de mission selon les états du graphe, pas une traversée physique supposée. L'épreuve de maîtrise d'Adriane reste distincte du relevé et son intégration est à concevoir.

**Références vanilla à relever.** Routes 113 et 114, Vermilava et le passage montagneux constituent le contexte connu du jeu d'origine. Les références consultées ici n'attestent ni les dimensions exactes, ni la géométrie des cendres, ni les coordonnées d'événements et de lignes de vue. Ne pas placer `A/B` sur une sortie de grotte ou une pente sans comparer la carte et les scripts vanilla exacts. La carte schématique ne modifie pas le réseau routier et ne présume pas d'un trajet direct route 113 → Vermilava.

## Anti-softlock, fidélité et qualification

| Cas | Comportement exigé | État de preuve |
| --- | --- | --- |
| Avant maîtrise 2/3 | Expliquer le prérequis, conserver la sortie et les déplacements vanilla. | Exigence d'atlas ; aucune garde moteur vérifiée. |
| Entrée dans la mine ou le col | Retour libre, sans victoire, objet ou interaction obligatoire. | Contrat de conception seulement ; ancres non mesurées. |
| Mauvaise réponse / abandon | Conserver indices, rendre les choix réessayables, permettre de quitter et revenir. | Spécifié ici ; aucun script ni test d'état. |
| Défaite, Téléport, sauvegarde/reprise | Renvoyer à une ancre de soin validée ; conserver l'état d'enquête sans dupliquer les récompenses. | À implémenter et tester sur arbre exact. |
| Sac plein / récompense | Ne jamais perdre la progression ; remettre plus tard ou refuser explicitement avant attribution. | Politique à détailler avant intégration. |
| Vanilla | Garder les sorties, objets, dresseurs, événements, capacités et accès existants ; ne pas ajouter de Vol intérieur. | G0, collisions et événements des cartes non comparés. |
| Équipement Horizon | Objet d'enquête non consommé et non requis pour sortir ; aucun pouvoir/effet ajouté par ce plan. | Le scénario cite l'équipement et le montage ; effets moteur non spécifiés. |

**STOP intégration.** Il faut relever les cartes et scripts vanilla exacts, réserver les identifiants, choisir les zones compatibles, mesurer les sorties et les ancres de soin, puis définir les états de mission et leur représentation dans un format capable de porter les gardes. Comparer G0 avant/après, vérifier les états de sauvegarde et les retours, valider collisions et lignes de vue sur les cartes réelles, puis faire une revue indépendante et une recette en jeu. `ee-pack/1` ne peut pas démontrer ces exigences ; un futur pack devra documenter ses limites au lieu de déclarer les gardes couvertes.

## Références de conception

- `CHAPTERS_01_02.md` : convention de grille, branches facultatives, séparation entre plan schématique et carte moteur, contrat anti-softlock.
- `../world/WORLD_ATLAS.md` et `../../../tools/workshop/examples/act2_world/world_graph.json` : jalons 3/4, zones et dépendances abstraites, retours gratuits exigés.
- `../story/CHAPTERS_01_03.md`, chapitre 3 : C3-M, comparaison archives/terrain, mode local, résultat contrôlé, remise et équipement d'enquête.
- `../../EMERALD_EXTENDED_LEVEL_DESIGN.md` : fidélité au vanilla, qualification, lisibilité, retour et limites d'intégration.
