# Évolution du PokéNav

Date : 29 novembre 2026. Statut : conception EE-010/011/023, non implémentée.

## Décisions et état existant

**FAIT — bible.** Carte originale avant l'Acte II ; lieux et connexions révélés selon découverte ; pas de limite conceptuelle à seize villes. Le carnet apparaît après découverte naturelle, sans quêtes inconnues ni spoilers : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:45`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:47`.

**FAIT — backlog.** EE-010 étend la liste de rencontres ; EE-011 indexe les sources d'objets ; EE-023 ajoute le carnet et dépend de la conception EE-014 puis de la qualification EE-021 : `docs/EMERALD_EXTENDED_BACKLOG.md:79`, `docs/EMERALD_EXTENDED_BACKLOG.md:84`, `docs/EMERALD_EXTENDED_BACKLOG.md:93`.

**FAIT — code.** Une liste existe dans l'écran carte du port. Elle agrège espèces, niveaux et poids des slots, utilise les tables horaires et masque les noms non vus : `3ds_port/src/3ds_bottom_ui.c:3381`, `3ds_port/src/3ds_bottom_ui.c:3404`, `3ds_port/src/3ds_bottom_ui.c:3477`, `3ds_port/src/3ds_bottom_ui.c:3511`. Le champ existant `seen` n'est pas un état capturé. Les rencontres spéciales sont explicitement hors de cette liste dans le commentaire (`3ds_port/src/3ds_bottom_ui.c:3387`). La projection randomizer est appelée dans le code (`3ds_port/src/3ds_bottom_ui.c:3416`) ; sa fonction par défaut est une identité faible (`3ds_port/src/3ds_encounter_tables.c:63`). Le commentaire annonçant un futur randomizer ne suffit donc pas à décrire le comportement de tous les builds.

**FAIT — limite concrète.** Le snapshot de carte emploie `u8 mapsec` et `u16 flyVisited`, puis décale un bit par ville vanilla : `3ds_port/src/3ds_bottom_ui.c:2297`, `3ds_port/src/3ds_bottom_ui.c:2301`, `3ds_port/src/3ds_bottom_ui.c:3642`. Ces choix doivent être audités avant extension ; ils ne prouvent pas une capacité à afficher arbitrairement de nouvelles villes.

## Architecture recommandée

**RECOMMANDATION.** Garder les écrans et usages vanilla disponibles. Ajouter trois vues cohérentes avec la carte : rencontres, ressources, carnet. Réutiliser l'index existant au lieu d'un deuxième moteur de rencontres.

La chaîne proposée est : état de jeu validé → résolution des conditions réelles → politique de découverte → projection d'affichage → interaction. La politique s'applique avant de calculer noms, compteurs, marqueurs, taux et textes accessibles à l'interface. Masquer seulement un nom laisse parfois fuiter une quête ou un lieu par son compteur.

| Composant proposé | Entrées | Sortie / autorité |
| --- | --- | --- |
| Résolveur de monde | État d'acte, manifeste, ancres | Variante et connexions actives ; même service que les déplacements |
| Résolveur de rencontres | Carte, méthode, heure/saison/options, événements, randomizer | Table effective et provenance de sa règle ; aucun tirage RNG |
| Index de sources | Source stable, garde, événement de collecte, renouvellement | Disponibilité réelle ; pas un inventaire parallèle d'objets |
| Registre de découverte | PNJ, observation, lettre lue, entrée de zone | Autorisation d'afficher ; ne débloque pas seul une mission |
| Carnet | Événements engagés et texte FR par étape | Objectif actuel, indices connus, état et historique |
| Stockage | Paire save/sidecar engagée | Progression et découverte persistantes ; cache reconstructible |

Les vues n'écrivent ni flags vanilla ni récompenses. L'action de jeu déclenche une transaction ; l'interface observe son résultat engagé. Les schémas, clés et migrations suivent [SAVE_MIGRATIONS.md](SAVE_MIGRATIONS.md) et [ID_ALLOCATION.md](ID_ALLOCATION.md).

## EE-010 — DexNav de consultation

**RECOMMANDATION.** « DexNav » désigne ici l'information de terrain. Aucune recherche de talents modernes, chaîne de rencontres ou bonus de capture n'est engagée.

| Information | Règle proposée |
| --- | --- |
| Espèce | Nom et icône seulement si vue dans le Pokédex ; capturée si son indicateur natif l'atteste |
| Espèce non vue | Information anonyme seulement si l'option de liste existante le permet ; aucun total global d'espèces ou événement secret |
| Méthode | Herbes, Surf, Éclate-Roc, canne concernée ; changer de méthode recalcule le tableau |
| Niveau | Intervalle de la table effective ; jamais recalibré sur l'équipe du joueur |
| Taux | Somme des poids de slots de cette espèce, conditionnelle à la méthode et à la table active ; préciser cette condition |
| Chance par pas | Ne pas l'assimiler au poids de slot ; ne l'afficher que si le calcul complet est audité, sinon l'omettre |
| Heure / saison | Conditions courantes connues ; pas d'annonce d'une espèce inconnue dans une saison future |
| Rencontres spéciales | Fournisseur explicite et testé par méthode ; à défaut, couverture partielle annoncée sans révéler le secret absent |
| Mode randomizer | Projection identique à celle du combat ; aucun spoiler sur la permutation complète ; aucune promesse de légalité du mode |

Le code horaire actuel utilise matin 04:00–09:59, jour 10:00–19:59, nuit autrement (`3ds_port/src/3ds_encounters.c:3`). Les tables terrestres peuvent être remplacées quand l'option et l'extérieur sont actifs (`3ds_port/src/3ds_encounter_tables.c:36`). **HYPOTHÈSE à vérifier :** tous les chemins de création des rencontres et la vue affichée appliquent bien les mêmes règles, y compris randomizer. Ne pas qualifier leur égalité sur la seule lecture du snapshot.

Les Pokémon errants, apparitions télévisées, tuiles de Barpau, cadeaux, œufs et rencontres scriptées ne sont pas assimilés à des slots d'herbe. Ajouter un adaptateur seulement avec sa règle réelle et son contrôle EE-021/022. Un indice naturel peut créer une entrée de carnet sans annoncer espèce, emplacement précis ou authenticité d'événement.

## EE-011 — objets et ressources

Chaque source a un ID indépendant du type d'objet. Deux Potions de deux lieux différents sont deux sources ; un déplacement de carte ne crée pas une troisième source. Un objet tenu par un Pokémon suit sa transaction Pokémon, sans seconde remise dans l'index.

| État | Définition et visibilité |
| --- | --- |
| Inconnu | Source absente de l'interface tant qu'elle n'est pas découverte |
| Verrouillé | Source connue, condition connue manquante ; ne pas révéler l'étape suivante |
| Disponible | Garde vraie et collecte non engagée ; information générale de secteur |
| Obtenu | Événement de remise engagé ; l'absence actuelle dans le sac ne remet pas la source à zéro |
| Renouvelé | Règle de renouvellement vanilla/qualifiée atteinte ; instance ou cycle explicitement identifié |

**RECOMMANDATION.** Lire le flag réel de collecte pour un objet vanilla ; utiliser le registre de transactions pour une source Extended. Pour cadeaux et échanges PNJ, enregistrer le résultat de l'opération, pas seulement le début de dialogue. Un échange demeure définitif ; le Pokémon donné n'est jamais une récompense récupérable (`docs/EMERALD_EXTENDED_COMPATIBILITY.md:14`).

Les objets cachés n'affichent ni coordonnées ni tuile exacte. Les baies conservent leur croissance et leur horloge ; changer l'heure manuelle ne crée pas de nouveau cycle de collecte. Un PNJ qui promet un prix ne fait pas passer la source à « obtenu » avant succès. Si le sac est plein, conserver une remise en attente sans duplication. Le pilote utilise une récompense de carnet sans objet natif pour réduire cette surface.

## EE-023 — carnet sans spoilers

**RECOMMANDATION.** Machine d'états d'une entrée : `absente → découverte → active → résolue → archivée`. Un objectif connu mais indisponible porte un motif temporaire ; il ne devient pas une quête ratée. Un refus initial de mission conserve seulement l'information connue et l'invitation. Ne pas générer une liste de chapitres futurs.

| Déclencheur naturel | Contenu autorisé | Contenu exclu |
| --- | --- | --- |
| Invitation de la mère après postgame | Seko souhaite parler au joueur | Horizon, catastrophe future, liste de badges II |
| Acceptation chez Seko | Observer un accès secondaire signalé près de Clémenti | Cause finale, identité de l'antagoniste |
| Rencontre du technicien du pilote | Examiner trois repères d'écoulement | Solution complète avant observation |
| Énigme achevée | Rendre compte du relevé ; historique des indices observés | Interprétation non encore formulée par un PNJ |
| Rapport engagé | Chapitre résolu et annotation obtenue | Quête suivante avant sa découverte naturelle |

Chaque événement stocke ID stable, révision de texte, état et ensemble d'indices connus. L'heure est décorative ; l'ordre durable est celui des événements engagés, même si l'horloge recule. Les textes de reprise sont calculés depuis les objectifs durables, sans supposer que la dernière cinématique a été vue entièrement. Un événement déjà engagé ne rejoue pas son prix.

L'historique garde les faits appris dans une ancienne géographie. Une relocalisation ajoute un indice actualisé après découverte, sans effacer l'ancien. Le carnet ne nomme pas un ancien Pokémon « perdu » pendant la réserve temporaire : l'accès et la récupération sont expliqués. Les titres provisoires de scénario ne sont pas des décisions V0.3.

## Carte évolutive et capacités

Le rendu utilise une table de lieux découverts, indépendante des numéros contigus de villes vanilla. Distinguer `connu`, `visité`, `accessible` et `Vol autorisé`. Un lieu visible peut être temporairement inaccessible ; un lieu visité peut ne pas être une destination Vol. Avant II, conserver le rendu original choisi par le joueur et ses options de progression.

Auditer compteur de marqueurs, largeur de masque, zoom, grille, noms FR, sélection tactile et manette, redessin après changement d'état, résolution de position des intérieurs et garde de Vol. L'index de carte ne peut pas utiliser « premier ID + indice » pour toutes les destinations Extended. Les couches III restent des capacités de données réservées, sans carte III à produire.

## Dépendances et acceptation

| Chantier | Dépendances du backlog | Complément proposé avant qualification |
| --- | --- | --- |
| EE-010 | EE-001/002/006 | Même table que le combat ; EE-021/022 pour toute obtention modifiée |
| EE-011 | EE-001/002/010 | Index de sources, transactions de collecte, horloge/baies |
| EE-023 | Conception EE-014 ; réalisation EE-021 ; coordination EE-004/010/011/015 | Migrations sidecar, textes par découverte, reprise idempotente |
| Carte évolutive | EE-004, monde EE-017, outillage EE-013 | Audit des IDs et capacités ; graphes sûrs |
| Saisons | EE-006/009/010 via EE-012 | Facultatives ; mode OFF et aucune attente narrative obligatoire |

Les lignes précédentes conservent les dépendances publiées (`docs/EMERALD_EXTENDED_BACKLOG.md:82`, `docs/EMERALD_EXTENDED_BACKLOG.md:87`, `docs/EMERALD_EXTENDED_BACKLOG.md:95`, `docs/EMERALD_EXTENDED_BACKLOG.md:102`). Elles n'ajoutent pas EE-016, parent d'intégration, comme prérequis du pilote.

Acceptation prévue : Route 102 à chaque méthode/heure, option OFF et randomizer ; somme des poids par méthode ; actualisation après capture et chargement ; source unique collectée puis revendue ; remise interrompue ; renouvellement RTC ; carnet absent avant découverte, sans compteurs révélateurs ; reprise à chaque étape du pilote ; Vol sans contournement. Vérifier FR, textes longs, tactile/manette, 2D/voxel et Thor. Lire le PokéNav ne doit consommer aucun tirage RNG ni provoquer de remise.

**VERIFICATION — PARTIAL.** Fonctions et limites citées inspectées. Aucun écran, comportement Android, test d'anti-spoiler ou taux de rencontre n'a été exécuté. **NEXT ACTION :** qualifier un unique chemin pilote entre découverte, résolution, récompense et reprise, puis étendre les fournisseurs.
