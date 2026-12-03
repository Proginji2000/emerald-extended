# Emerald Extended — Bible de conception V0.3

24 novembre 2026. **Décisions de conception consolidées après échange vocal.** Ce référentiel remplace V0.2 et prévaut sur les anciennes propositions, descriptions de tickets et documents de passation en cas de divergence. Les décisions utilisateur sont distinguées des pistes à étudier. Aucun nouveau contenu ou test matériel n'est déclaré terminé.

## 1. Périmètre validé
- Acte I : campagne Émeraude originale (trame, ordre et équipes des arènes, événements, cartes et mécaniques Gen III) préservée ; QoL facultatives, écosystème dynamique et indices discrets de l'Acte II possibles, sans modifier la résolution originale.
- Acte II : seconde aventure complète dans Hoenn, cible indicative 20–25 h sans remplissage artificiel ; nouveaux chemins, îles, localités, donjons, PNJ, énigmes, huit badges supplémentaires, arènes et Ligue entièrement revues. Durée à mesurer après pilote.
- Progression semi-linéaire, liberté d'exploration et ordre libre de certains objectifs, points de convergence obligatoires ; histoire principale unique, pas de fins alternatives.
- 386 espèces des générations I–III, objectif de complétion autonome sans échange externe, **sous réserve de méthode d'obtention légale démontrée**. Pas de Gen IV, nouvelles espèces ou mécaniques modernes de combat pour Acte II. IV, EV, types, distinction physique/spécial, talents, capacités, courbes d'expérience et limite 100 selon Gen III.
- Difficulté classique, légèrement plus mature et exigeante, jamais punitive ni hyperoptimisée ; objets tenus et synergies simples.
- Zone de Combat et concours inchangés ; leurs personnages peuvent participer au récit. Pas de refonte de ces activités dans le périmètre actuel.
- Charte obligatoire : [fidélité au level design vanilla](EMERALD_EXTENDED_LEVEL_DESIGN.md).

## 2. Compatibilité et légalité — contraintes prioritaires
Appliquer le [contrat de compatibilité et légalité](EMERALD_EXTENDED_COMPATIBILITY.md) avant toute nouvelle rencontre, événement, évolution ou changement persistant. Format original 128 Kio, structures Pokémon d'origine, tests bidirectionnels ROM FR originale ↔ Extended, export explicite depuis un état sûr et analyse PKHeX versionnée. Données Extended séparées de préférence, solution non qualifiée. Les Pokémon doivent être légalement compatibles avec les règles officielles, pas simplement échangeables ; l'étiquette PKHeX ne prouve pas l'origine réelle. Aucun maquillage de provenance. Si la complétion des 386 sans apport externe est irréalisable pour certaines espèces, documenter et soumettre l'exception avant implémentation. La légalité prime sur la complétion et sur les nouvelles tables de rencontres.

## 3. Transition et histoire
Après la première Ligue : réveil à Bourg-en-Vol et événements postgame vanilla (dont choix Latias/Latios et Passe Bateau) préservés. La mère informe le joueur que le professeur Seko souhaite le voir. Le joueur décide quand aller le voir et accepter la mission. Aucun changement de monde obligatoire avant acceptation ; le postgame original reste accessible. Fixer la référence de difficulté au début effectif de l'Acte II.

Titre provisoire : L'Héritage de Hoenn. Le Consortium Horizon se présente comme organisme scientifique de prévention des catastrophes. Ses expérimentations sur un réseau ancien amplifient les anomalies après la crise Groudon/Kyogre. Les conséquences climatiques justifient les nouveaux itinéraires. Le fragment extraterrestre est convoité par Horizon et lié au même fil rouge, pas une seconde apocalypse indépendante.

Antagoniste nouveau de préférence, lié au milieu scientifique de Devon/Centre Spatial, introduit discrètement dans l'Acte I si pertinent. Motivation idéologique : contrôler les forces naturelles pour éviter une catastrophe. Il reste convaincu après sa défaite (inspiration structurelle Hélio), sans rédemption automatique. Ne pas transformer Pierre ou un personnage historique en méchant au détriment de sa personnalité. Noms Horizon/Aster/Iris, identités exactes et mécanisme scientifique restent des propositions.

Le joueur conserve son titre de première Ligue ; Marc pourrait diriger provisoirement le circuit du Conseil 4 pendant ses missions. L'antagoniste le défie en tant que responsable du tournoi, sans effacer la victoire du joueur. Pierre Rochard demeure allié scientifique. Max et Arthur gardent une ambiguïté selon le scénario. Timmy doit avoir un parcours récurrent, évoluer et participer potentiellement à la seconde Ligue. Flora/Brice (rival selon le personnage choisi) développe ses recherches et sa carrière de dresseur, futur Maître possible en Acte III. Conserver la majorité des champions historiques ; remplacement d'un à trois possible uniquement si justifié, avec histoire, dialogues, sprites, arène, équipe et rôle de l'ancien champion. Aucun remplaçant définitif choisi. Meneurs de Zone de Combat et personnages des concours utilisables sans modifier leurs installations.

## 4. Circuit proposé, à qualifier géographiquement
| Phase | Secteur / circuit à étudier | Mission et effet | Arène de référence |
| --- | --- | --- | --- |
| Prologue | Bourg-en-Vol / Clémenti-Ville | Seko, incident, statut du joueur, carnet | — |
| 1 | Clémenti-Ville / routes 102–104 et chemins secondaires | Aider habitants, établir lien entre incidents | Norman |
| 2 | Chenaux 105–109 / Myokara | Circuit côtier, Grotte Granite, indice ancien | Bastien |
| 3 | Mérouville / route 115 et chemin côtier | Enquête Devon, mine et équipement Horizon | Roxanne |
| 4 | Routes 113–114 / Vermilava | Déviation montagneuse, sécuriser zone, témoignages Magma | Adriane |
| 5 | Route 111 / Lavandia / New Lavandia | Réparer réseau, détournement d'énergie | Voltère |
| 6 | Routes 119–120 / Cimetronelle | Institut Météo, sentiers, révéler réseau | Alizée |
| 7 | Nénucrique / chenaux vers Algatia | Centre Spatial, signal, préparer Aurore | Lévy et Tatia |
| Interlude | Site Météore / Pilier Céleste / Île Aurore | Delta revisité, révélation, Deoxys | — |
| 8 | Chenaux 124–134 / Atalanopolis | Sanctuaire, preuve du projet visant la Ligue | Juan |
| Finale | Éternara | Conseil 4, rupture, crise, confrontation et épilogue | Maître/antagoniste |

Ordre et noms indicatifs, non plan de cartes validé. Nouvelle route terrestre/maritime, passages orientés, raccourcis et routes oubliées réutilisées. Créer quelques localités/îles avec identité ; conserver architecture des villes originales sauf nécessité de nouveaux accès ou récit. Rechercher lieux et références de l'animé, films et manga (candidats à vérifier : Izabe, Larousse, Forina, Peuple du Météore, Royaume Mirage), d'abord inventaire de ce qui existe déjà en Acte I. Intégrer références dans les deux actes sans connaissance externe obligatoire, sans imposer de caméos spécifiques, respecter style et droits/provenance. Ne pas recopier dialogues/épisodes.

## 5. Monde, PokéNav et temps
- Graphe orienté et états de carte stables ; Vol/Surf/Plongée/CS/Téléport, sortie sûre, retour après défaite, anciennes sauvegardes et accès vanilla garantis. Le Vol ne contourne pas les prérequis scénaristiques.
- Carte du PokéNav évolutive par découverte et événement ; versions par acte envisageables, carte originale préservée avant Acte II, nouveaux lieux/connexions/déviations visibles selon découverte. Auditer compteur/IDs et capacité de rendu avant extension ; ne pas figer l'architecture à 16 villes.
- Jour/nuit en temps réel ; saisons accélérées (une saison par mois réel, cycle de quatre mois) ; options manuelles heure/saison et retour automatique dans le menu Voxel, effet cohérent en 2D aussi. Saisons désactivables selon #20. Météo, biomes, rencontres et événements naturels/ponctuels évoluent indépendamment des flags narratifs ; aucune attente réelle obligatoire, pas de contournement de progression ni corruption des baies/RTC. Contrat légalité obligatoire sur rencontres.
- Carnet de quêtes PokéNav : découverte naturelle par PNJ, lettre, exploration ou événement ; entrée seulement après découverte. Objectifs, indices, état et historique sans liste de quêtes inconnues ni spoilers. Rencontres et taux selon conditions réelles, vu/capturé ; objets et ressources selon disponibilité. Reprises et revanches de dresseurs cohérentes.
- Récompenses Pokédex par paliers (50 indicatif), facultatives ; économie et entraînement à calibrer, pas de farming imposé.
- Équipement fonctionnel du joueur (protection désert, plongée, froid/chaleur, etc.) si scénario l'exige, sprite original de référence ; personnalisation cosmétique secondaire, pas d'obligation de créer les exemples.

## 6. Obtention Pokémon et combats
Voir contrat de légalité. Inventaire 386 par espèce et méthode, événements originaux, génération et provenance officielles. Répartition naturelle sur lieux et périodes compatibles ; espèces absentes : quêtes starters Kanto/Johto, échanges PNJ **définitifs** (PNJ offre son Pokémon qui évolue si applicable ; pas de restitution de celui du joueur), sites de fouilles et fossiles avec Devon, cadeaux/reproduction selon possibilités officielles. Vérifier chaque échange personnalisé : un nouveau trade NPC n'est pas automatiquement légal. Pas d'évolution par niveau en mode conforme aux règles Gen III ; option historique niveau 40 à auditer et isoler/désactiver pour ce mode.
Mélange d'arcs légendaires et découvertes libres. Deoxys : adaptation originale Delta, Algatia/Site Météore/Pilier Céleste/Île Aurore, Ticket Aurore par quête si compatible, puzzle et rencontre vanilla, états déjà capturé/fuite/K.O., capture non obligatoire. Respecter Deoxys niveau 30, forme Vitesse et contraintes de rencontre Gen III ; pas de duplication. Mew, Lugia, Ho-Oh, Jirachi, Celebi et Regis : recenser méthodes officielles et possibilités de quêtes, sans promettre qu'une distribution personnalisée soit légale. Aucun faux événement Nintendo.
Difficulté semi-adaptative : établir une référence représentative de l'équipe à l'acceptation de la mission ; fixer paliers stables, sans recalcul continu ni inflation. Exemple pour départ 60 : 63–65, 67–69, 70–72, 73–75, 76–78, 79–81, 82–84, 85–87 ; Ligue 88–92. Valeurs proposées non figées, garde-fous départs faibles/très élevés/équipe incomplète, niveau max 100, expérience vanilla. Appliquer paliers aux dresseurs ; ne pas adapter arbitrairement les niveaux des captures au mépris de légalité. Équilibrer équipes de tous les dresseurs d'arène, champions, Conseil 4, Maître et revanches de routes.

## 7. Finale et ambiance
Après huit badges de maîtrise (distincts des huit badges vanilla, sans changement CS/obéissance), nouvelle Ligue entièrement revue. Signes avant-coureurs puis retournement inspiré de Noir et Blanc : possible défaite de Marc face à Horizon, crise au sein de la Ligue, exploration, objectifs hors combat, alliés et combat final. Le huitième jalon ne résout pas toute l'intrigue ; finale unique à Éternara. Crise réellement résolue, antagoniste toujours convaincu. Épilogue, compétition récurrente, scène post-générique discrète annonçant Acte III ; Acte II doit se suffire à lui-même. Préserver Panthéon original et événements uniques.
Ton légèrement plus mature, pas excessivement sombre. Cinématiques enrichies aux moments clés si pipeline qualifié. Bande-son originale conservée ; quelques compositions originales suivant codes musicaux GBA (Horizon, exploration, arènes, finale), réutilisation des thèmes existants en priorité, qualification écoute et intégration audio avant engagement massif.

## 8. Vision Acte III — différée, non engagée
Rester à Hoenn, thème climat/terre/mer. Bouleversement géographique majeur : terres submergées, fonds émergés, îles et ruines ; final stabilisé combinant anciennes et nouvelles zones, pas retour pur à l'original. Quatre états cartographiques envisagés : I, II, III perturbé, III consolidé. Prévoir IDs, versionnement, migrations sûres et conservation du contenu, sans réaliser les cartes III maintenant. Ne pas refaire simplement Groudon/Kyogre. Repartir temporairement avec équipe nouvelle (justification narrative à définir), anciens Pokémon préservés et récupérables ; aucun reset ni perte. Gen IV éventuellement, seulement après décision sur compatibilité avec l'écosystème original, hors budget Acte II. Zone de Combat/concours étendus éventuellement plus tard, aucun Acte IV décidé.

## 9. Production et jalons
#22 conception parallèle de P0/#21 ; #24 parent d'intégration et non dépendance de ses sous-chantiers. #8 sauvegarde et #9 build/ADB sont prioritaires. #17 voxel et #21 outillage : audit en lecture seule possible avant disponibilité stack ; intégration et tests après accès local. #23 pilote : une route, accès modifié, petit donjon, PNJ, énigme, dresseurs, récompense, carnet, sauvegarde/reprise/export légal, FR et voxel sur Thor. Puis #25 monde, #26 arènes, #28 Deoxys, #27 finale et #24 campagne intégrée. Tests graphes, flags, événements, légalité, régressions, captures et appréciation humaine. Ne pas déclarer PASS sans preuve.
Les documents ASSET_PIPELINE.md et FRENCH.md montrent des données générées séparément, ABI, recettes et manifestes FR liés aux empreintes source. Qualifier leur extension, sprites et audio avant production. Ne publier ni ROM ni sauvegardes ni assets protégés. Les travaux IA peuvent être préparés sans modifier la stack en qualification. PR #7 commit 1d27ad64 : run 45270004191 build-3ds FAIL, host-tests/audit PASS au dernier contrôle ; défaut sauvegarde non résolu, WSL/ADB non qualifié.

## 10. Historique
V0.2 reste dans l'historique Git (commit 214a17d83a5a7e3cc272613e8267174aaa0a9c65). V0.3 intègre les choix exprimés pendant l'échange vocal ; aucun chiffre de cartes, personnage inédit, équipe, itinéraire ni calendrier de livraison n'est définitif.

## 11. Directive créative permanente

La [directive créative permanente](act2/CREATIVE_DIRECTIVE.md) exprime la décision du propriétaire et prévaut sur les propositions créatives de cette bible et des documents antérieurs en cas de divergence. Elle s'applique à l'ensemble d'Emerald Extended : l'IA est un moyen, pas une identité ; la quantité ne mesure jamais la réussite. Sa grille et ses checklists encadrent la conception et la revue. Les contraintes de compatibilité et de légalité restent obligatoires.
