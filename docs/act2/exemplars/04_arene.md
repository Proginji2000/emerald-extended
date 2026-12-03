# E — L'arène de Bastien : tenir et céder

**Statut : proposition.** Bastien entraîne à trouver un appui puis à en changer. Il ne fait pas de la mer un tapis roulant spectaculaire : des cordages servent à la sécurité des personnes qui travaillent au quai. M2 est une maîtrise distincte du badge Poing vanilla. Le récit appelle le badge « Appui » ; `gyms.json` et le guide l'appellent « Élan ». **Arbitrage demandé**, sans nouveau nom imposé au jeu. Architecture et accès sont à qualifier sans modifier l'arène vanilla avant acceptation.

```text
          N
  #################
  #......B........#    B Bastien, aire centrale
  #....=======....#    = tapis d'entraînement
  #..T1..=..T2....#    T dresseur, combat optionnel
  #......=........#
  #..p---+---q....#    p/q amarrages fixes ; + anneau mobile
  #......|........#    | corde de démonstration
  #..a...|...b....#    a/b repères d'observation
  #......E........#    E entrée et sortie permanentes
  #################
```

Une case est un secteur de lecture, pas une métatuile. Plancher clair, cordes ocre et tapis bleu usé. L'extérieur est suggéré par la lumière au seuil ; pas de mer animée dans la salle. Les tribunes basses n'occultent ni l'entrée ni la corde. Deux voies latérales permettent de contourner les dresseurs et d'aller au champion dès la résolution de l'épreuve ; aucune ligne de vue n'est placée sur la sortie.

**Épreuve d'accès.** Après synthèse C2.5, l'anneau est tenu par un instructeur. Depuis a, il indique qu'une corde tendue vers p libère le passage central mais masque la sortie ouest ; depuis b, celle vers q maintient les deux côtés dégagés. Le joueur choisit « Demander l'amarrage à p / à q / regarder encore ». L'instructeur simule chaque tension au sol sans bloquer le joueur ; p est refusé avec explication, q est retenu. L'instructeur range la corde et ouvre l'aire. Pas de physique de corde présumée, aucune attente, aucun objet ni combat requis. Après abandon ou défaite, l'épreuve validée reste acquise ; sortie et soins restent disponibles. La représentation et les observations doivent prouver les affirmations en jeu : les lignes ci-dessus sont un schéma, pas cette preuve.

**Découverte et rythme.** Une étiquette de matériel, signée du club, note les réparations d'un cordage. Elle rappelle l'entretien sans ajouter d'indice principal sur Horizon. T1, Noé, aide aux amarres : « J'ai appris à lâcher la corde avant de tomber avec elle. » T2, Salomé, s'entraîne aux appuis : « Un pied à terre, c'est déjà un début. » Chacun peut être évité et repris après défaite. Bastien : « Un bon appui ne t'interdit pas de bouger. » Après victoire : « Tu as tenu sans t'enfermer. » La remise du rapport et de M2 doit être atomique et sans doublon ; aucune victoire en cas de défaite.

**Combats, candidats tirés de `gyms.json`, phase 2.** Pour R=60, `gym2` vaut 67–69 ; les membres position 0 sont niveau 67 et position 2 niveau 69. Ce sont des candidats non qualifiés ; aucune capacité supplémentaire n'est inventée comme légale. Les deux dresseurs correspondent aux entrées t1 et t2 :

| Personne | Équipe candidate et mouvement candidat | Lecture du combat |
| --- | --- | --- |
| Noé | Mackogneur 67 : Karate Chop ; Chapignon 68 : Mach Punch | force puis priorité ; approche directe |
| Salomé | Chapignon 67 : Mach Punch ; Hariyama 68 : Arm Thrust | rythme court puis présence massive |
| Bastien | Mackogneur 67 : Karate Chop ; Chapignon 67 : Mach Punch ; Hariyama 67 : Arm Thrust ; Tygnon 67 : Mach Punch ; Kicklee 67 : Rolling Kick ; Scarhino 69 : Brick Break | succession d'appuis différents, dernier Pokémon plus haut dans le palier |

**Limite importante.** Les IDs nationaux 107 et 106 de la source correspondent respectivement à Tygnon et Kicklee : les deux lignes du champion ci-dessus conservent donc exactement ces correspondances et les mouvements candidats de la source. Il faut vérifier ces apprentissages dans les tables Gen III : le nom d'une capacité dans `gyms.json` ne prouve rien. Baies et profil peuvent reprendre les entrées source, sous réserve de contrôle ; `auto_gen3` n'est pas un talent résolu. Chaque équipe n'a qu'une capacité candidate par Pokémon : compléter jusqu'à quatre après vérification, sans inventer une stratégie complète. Les quatre dresseurs de la source sont un réservoir ; cet exemple en retient deux pour éviter de multiplier des combats presque identiques. Leurs positions 0/1 produisent 67/68 pour R=60. Les niveaux se compressent selon le guide si R change ; aucune adaptation continue.

## Pourquoi ce n'est pas du slop

- L'épreuve fait rejouer le thème du retour sûr, sans refaire le problème des deux vues marines.
- Les dresseurs ont deux rapports corporels différents à l'appui, pas deux slogans de force.
- L'étiquette d'entretien montre un lieu utilisé hors du défi du joueur.
- Le contournement des combats laisse au champion le rôle du vrai rendez-vous sportif.

## Ce qui reste à qualifier

**P1 pour une intégration :** apprentissage de chaque mouvement, évolution, talents, objets et correspondance IDs dans les tables Gen III épinglées ; complétion des sets, difficulté contre plusieurs équipes, attribution du badge, sauvegarde et reprise. Plan physique, animation, raccord vanilla, épreuve visuelle, sortie, lignes de vue et validation humaine restent non mesurés. Une conformité structurelle ne prouve pas la légalité ou le plaisir.
