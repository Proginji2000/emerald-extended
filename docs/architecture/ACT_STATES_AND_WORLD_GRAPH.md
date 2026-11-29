# États d'acte et graphe du monde

Date : 29 novembre 2026. Statut : conception proposée, non implémentée.

## Autorité et périmètre

**FAIT — décision V0.3.** L'Acte I est préservé. L'Acte II commence sur acceptation chez Seko après les événements post-Ligue originaux. L'Acte III est une vision différée. Ses quatre états doivent être anticipés, sans produire ses cartes maintenant : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:6`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:18`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:60`.

**FAIT — décision V0.3.** Huit badges supplémentaires ne changent ni CS ni obéissance. La finale II résout sa crise à Éternara. Le monde III consolidé combine anciennes et nouvelles zones : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:57`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:61`.

**RECOMMANDATION.** Tout le graphe Extended ci-dessous est révisable. Les noms de secteurs décrivent une fonction. Ils ne valident ni géographie détaillée ni personnages. Le graphe sert de contrat de connectivité. Les connexions physiques, collisions et warps restent à relever.

## Modèle commun

Une position durable est `(world_state, location_key, variant, anchor_key)`. `location_key` reste stable si une carte est déplacée. Le manifeste de contenu résout cette clé vers les IDs natifs. Aucun numéro de carte n'est alloué ici ; voir [ID_ALLOCATION.md](ID_ALLOCATION.md).

Une arête porte `source`, `destination`, `mode`, `guard`, `return_anchor`, `discovery_event` et `fallback_anchor`. `A ↔ B` représente deux arêtes. `A → B` n'autorise pas de retour implicite. Une route longue entre deux secteurs représente un chemin composé, jamais une contiguïté supposée de deux cartes.

`G0(v)` désigne le graphe vanilla extrait du moteur épinglé, filtré par sa progression `v`. Il comprend intérieurs, passages maritimes, Plongée, bateaux et destinations spéciales avec leurs prérequis originaux. **HYPOTHÈSE à lever :** son extraction exhaustive est disponible dans un futur arbre moteur. Cet arbre manque ici ; `G0` n'est donc pas un inventaire de warps certifié.

**FAIT — code.** Le port charge les listes de connexions et les tables de cartes assemblées ; il ne définit pas un graphe Extended existant : `3ds_port/src/3ds_map_loader.c:103`, `3ds_port/src/3ds_map_loader.c:291`. La position affichée distingue notamment `escapeWarp` et `dynamicWarp` : `3ds_port/src/3ds_bottom_ui.c:2999`.

## Quatre graphes

### I — campagne et postgame originaux

`G_I(v) = G0(v)`. La disponibilité d'une invitation ne change aucune arête.

| Nœud / connexion | Garde | Retour |
| --- | --- | --- |
| Toutes les connexions `G0(v)` | Gardes vanilla uniquement | Règles vanilla |
| Maison → laboratoire de Seko | Chemin vanilla ; invitation après postgame requis | Refuser ou différer laisse `world_state = I` |
| Laboratoire → transition II | Ligue I acquise, événements postgame requis terminés, acceptation, transaction valide | Échec de transaction : rester I au laboratoire |

**RECOMMANDATION.** Identifier les prédicats réels de Ligue, choix Latias/Latios et Passe Bateau dans les scripts avant implémentation. Ne pas déduire leur achèvement du nombre de badges ou d'une variable supposée libre. Les installations Zone de Combat et concours restent dans `G0`.

### II — enquête, circuit et finale

`G_II = G0(v_postgame) + E_pilote + E_chapitres`, avec changements locaux de variante seulement sur les accès Extended. Conserver un chemin vers chaque destination vanilla déjà accessible. Une déviation ne peut supprimer son seul accès.

| Clé | Secteur fonctionnel proposé | Connexions supplémentaires, dans les deux sens sauf flèche |
| --- | --- | --- |
| H | Laboratoire de Seko / base de mission | Réseau vanilla vers Clémenti ; retour libre pour conseil |
| C | Clémenti, départ du pilote | `C ↔ R` si mission acceptée |
| R | Nouvelle route secondaire du pilote | `R ↔ D` ; `R → C` par raccourci après relevé |
| D | Petit ouvrage hydraulique | `D → R` toujours ; annexe d'observation après énigme |
| J1 | Clémenti / jalon Norman | Après rapport pilote ; réseau vanilla conservé |
| J2 | Myokara / jalon Bastien | Accès de mission depuis réseau côtier après J1 |
| J3 | Mérouville / jalon Roxanne | Accès de mission depuis côte/Devon après J2 |
| J4 | Vermilava / jalon Adriane | Branche depuis J3 ; retour au réseau montagneux |
| J5 | Lavandia / jalon Voltère | Branche depuis J3 ; retour au réseau central |
| J6 | Cimetronelle / jalon Alizée | Mission après J4 et J5 ; accès par réseau oriental |
| J7 | Algatia / jalon Lévy et Tatia | Mission après J6 ; liaison Centre Spatial |
| A | Arc météore / sites de l'interlude | Après J7 ; parcours des sites avec retours vers Algatia |
| J8 | Atalanopolis / jalon Juan | Après résolution narrative de A, capture facultative |
| F | Éternara / nouvelle Ligue et crise | Entrée de défi après huit jalons ; retour sûr en cas de défaite |

Ce tableau décrit l'ouverture des missions. Il n'interdit pas de visiter Lavandia, Cimetronelle ou Éternara avant leurs missions. Les arènes originales et leur progression ne sont pas réécrites par les bits de maîtrise.

**RECOMMANDATION narrative.** Un relevé local mène aux indices côtiers, puis à une enquête Devon. Deux interventions indépendantes sur montagne et énergie convergent à l'Institut Météo. Algatia relie le fragment au réseau déjà étudié. L'interlude fournit une preuve même si Deoxys est absent, déjà capturé, fui ou K.O. Atalanopolis prépare la confrontation de la Ligue, sans résoudre seule la crise. Timmy et Flora/Brice interviennent comme alliés récurrents ; aucune identité de futur Maître n'est fixée. Cette structure applique le circuit indicatif de la bible, sans le rendre définitif (`docs/EMERALD_EXTENDED_ACT2_DESIGN.md:24`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:26`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:53`).

L'épilogue II conserve `world_state = II`. Un indice III ne déclenche aucune migration.

### III perturbé — réservation de structure seulement

**HYPOTHÈSE narrative.** Le changement du littoral révèle un problème de circulation entre terre et mer, plutôt qu'un nouveau duel Groudon/Kyogre. Une mission temporaire de terrain justifie une équipe recomposée. Le déclencheur, la durée et la cause restent à décider.

`G_III_P = V_P + E_refuges + E_reconnaissance`. `V_P` représente les destinations historiques et leurs accès transformés. Ne pas conserver une ancienne arête terrestre si son sol est submergé.

| Nœud | Successeurs proposés | Garde / fonction |
| --- | --- | --- |
| O — refuge ouest | C — relais central, chaque destination ouest devenue accessible | `O ↔ C` par service de transport gratuit |
| C — relais central | O, E — refuge est, U — hautes terres | Transports de secours bidirectionnels, sans CS |
| E — refuge est | C, M — fonds émergés | `E ↔ M` à pied après reconnaissance locale |
| U — hautes terres | C, RU — ruines hautes | `U ↔ RU` ; sortie RU → U toujours libre |
| M — fonds émergés | E, RM — ruines marines | `M ↔ RM` ; retour RM → M toujours libre |
| Chaque destination vanilla transformée | Refuge régional et destinations voisines vérifiées | Accès alternatif obligatoire ; aucune suppression silencieuse |
| RU et RM | Convergence S — site de stabilisation | Deux preuves de reconnaissance ; aucun Pokémon précis requis |
| S | C | Retour permanent ; stabilisation déclenchée depuis une ancre sûre |

Le réseau O–C–E–U constitue une composante de secours. Les destinations Zone de Combat et concours y sont raccordées sans changer leurs activités. Les détails physiques restent **NOT MEASURED**. Si un site unique doit être inaccessible pendant une séquence courte, préserver son état, annoncer le retour et fournir un service équivalent pour tout besoin de progression. Aucun contenu unique ne dépend de cette fermeture.

### III consolidé — mélange durable

`G_III_C = V_C + E_stables`. Conserver les refuges comme haltes et les services de retour tant qu'un substitut vérifié n'existe pas.

| Nœud / ensemble | Connexions consolidées proposées | Conservation |
| --- | --- | --- |
| O, C, E, U | Même dorsale bidirectionnelle de secours | Continuité des soins, PC et retours |
| M — plateau émergé | `E ↔ M ↔ RM` | Nouvelle terre conservée |
| RU — ruines hautes | `U ↔ RU ↔ S` | Raccourci ouvert après stabilisation |
| RM — ruines marines | `M ↔ RM ↔ S` | Exploration maintenue |
| S — site stabilisé | `S ↔ C` | Répétition libre sans répéter l'événement unique |
| Destinations de I/II | Réseau transformé `V_C` et transport régional | PNJ, récompenses et événements restants relocalisés par clé stable |

Une zone submergée peut rester aquatique ; un fond émergé peut rester terrestre. Pas de bouton restaurant toute la géographie I. Un objectif II non terminé reste réalisable dans une variante ou un site de substitution explicitement défini, avec le même identifiant de récompense. Le registre des relocalisations est un prérequis à l'engagement III.

## Variables et transitions

**RECOMMANDATION — stockage exclusivement sidecar.** Les noms suivants sont logiques, pas des `FlagSet`/`VarSet` natifs. Allocation : [ID_ALLOCATION.md](ID_ALLOCATION.md).

| Champ | Domaine et invariant |
| --- | --- |
| `world_state` | I=0, II=1, III_P=2, III_C=3 ; valeurs III réservées |
| `story_phase` | Phase II 0–10 ; 0=pilote, 1–8=jalons, 9=finale, 10=épilogue ; branches gérées par ensemble d'objectifs |
| `mission_accepted`, `act2_resolved` | Booléens ; acceptation et résolution ne sont pas déduites d'une visite |
| `mastery_badges` | Masque de huit bits ; aucune écriture des badges vanilla |
| `objective_done`, `discovered_locations` | Ensembles d'IDs stables, sans ordre implicite des IDs |
| `difficulty_ref` | Référence figée à l'acceptation ; algorithme à qualifier dans le pilote |
| `safe_anchor`, `entry_anchor`, `return_anchor` | Ancres validées dans l'état courant et dans l'état cible |
| `reserve_phase` | none / prepared / active / released ; voir migrations |
| `transition_id`, `graph_version` | Identifient une transaction et son manifeste de graphe |

| Transition | Conditions | Retour et reprise |
| --- | --- | --- |
| I → II | Conditions postgame, consentement en jeu, sauvegarde qualifiée | Commit complet ; sinon I intact |
| II → III_P | II résolu, décision III future, accès aux anciens contenus garanti, réserve prête | Avant commit : annuler sans perte ; après : refuge cible |
| III_P → III_C | Objectifs de convergence ; équipe ancienne récupérable | Relocaliser les positions devenues invalides ; conserver les clés d'événements |
| Recharger un même état | Paire save/sidecar valide et manifeste compatible | Remonter au dernier commit complet si écriture interrompue |
| Export vers ROM originale | État sûr, réserve libérée pour export, paquet export validé | Copie vanilla distincte ; aucun effacement de l'état Extended |
| Retour depuis ROM originale | Réconciliation explicitement liée à l'export | Retour à une ancre Extended sûre ; aucune fusion automatique de deux branches |

Il n'existe pas de transition narrative II → I ni III_C → III_P. Revenir dans un lieu ancien conserve l'acte courant. Restaurer un ancien commit restaure toute la paire, pas les seules variables. Voir [SAVE_MIGRATIONS.md](SAVE_MIGRATIONS.md).

## Sorties sûres et anti-softlock

**RECOMMANDATION.** Évaluer la garde au départ et à l'arrivée de chaque mouvement. Le dessin du PokéNav n'est jamais une autorisation.

| Mode / incident | Contrat |
| --- | --- |
| Marche, saut, courant, warp orienté | Avant passage irréversible, prouver un chemin gratuit vers soins et PC ; aucun saut sur une île sans retour |
| Vol | Destination visitée ET autorisée dans l'état courant ; le Vol mène au secteur, pas derrière la porte de mission |
| Surf / Plongée / Cascade | Conserver règles CS vanilla ; proposer bateau ou chemin de secours si l'équipe temporaire n'a pas la capacité |
| Téléport / défaite | Résoudre le dernier centre de soins vers sa variante sûre ; si disparu, refuge régional validé |
| Tunnel / Corde Sortie | `escapeWarp` valide dans le même état ; sortie à pied toujours disponible pour le pilote |
| Bateau / retour spécial | Vérifier billet, origine, destination et quai de retour ; ne pas inventer de faux événement officiel |
| Changement d'état | Refuser pendant combat, dialogue, échange, concours ou défi de Zone de Combat ; terminer la séquence ou différer |
| Perte du sidecar / variante inconnue | Ne pas charger une position inconnue ; procédure de récupération, sans remise à zéro automatique |
| Saison / heure / météo | Aucune modification des gardes narratives ; passage critique toujours praticable sans attendre le temps réel |

Une sortie de secours ne consomme ni argent ni objet, n'exige pas une capture et ne réinitialise pas de récompense. Les anciens Pokémon ne sont jamais une clé inaccessible de déplacement.

## Vérification prévue et point de reprise

**VERIFICATION — PARTIAL.** Lecture des quatre référentiels et des points de chargement de cartes. Aucun graphe moteur exhaustif ni test de navigation n'a été exécuté.

Avant intégration, extraire les nœuds/warps/collisions du moteur épinglé. Pour chaque combinaison réalisable d'état, objectifs, capacités et ancres, vérifier : destination existante ; chemin vers soins/PC sans consommable ; retour après défaite ; aucune entrée de mission sans garde ; contenu unique conservé. Les gardes doivent être évaluées sur les capacités réellement disponibles, y compris zéro CS. Tester aussi reprise au milieu d'une zone, escaliers, courants, bateaux et les deux sens d'un passage.

**STOP intégration.** Une arête sans destination sûre est P1 ; une migration qui perd des Pokémon est P0. L'absence du moteur bloque la certification de `G0`, pas cette conception. Reprendre par l'audit natif décrit dans ID_ALLOCATION, puis qualifier le pilote avant d'étendre les cartes. L'Acte III reste hors production.
