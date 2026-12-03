# Acte II — L'Héritage de Hoenn

Version narrative de travail, 3 décembre 2026. **STATUS : proposition documentaire complète ; intégration non qualifiée.**

## Autorité et mode de lecture

**FAIT.** La [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md) prime. La [charte de level design](../../EMERALD_EXTENDED_LEVEL_DESIGN.md) impose une extension reconnaissable de Hoenn. Ces documents narratifs ne valident ni cartes, ni scripts, ni sauvegardes, ni méthodes d'obtention.

**PROPOSITION.** Tous les nouveaux dialogues, lieux, intitulés de badges et événements ci-dessous sont originaux. **Consortium Horizon, Aster et Iris sont des noms proposés.** Aster est ici la proposition d'antagoniste : un nouveau scientifique, ancien intervenant auprès de Devon et du Centre Spatial. Ni ce nom, ni cette identité, ni son mécanisme scientifique ne sont des décisions acquises. Aucun personnage historique ne devient secrètement le responsable.

Le récit pose une question concrète : qui décide du risque acceptable pour les autres ? Il part d'un détour gênant, puis montre comment une protection locale peut déplacer un danger. Le réseau ancien n'a pas créé les forces de Hoenn. Ses ouvrages répartissaient leurs effets entre plusieurs sites. Horizon tente de leur imposer une réponse unique. Les dispositifs modernes provoquent une rétroaction qui amplifie les anomalies résiduelles de la crise de l'Acte I. Ce mécanisme reste une fiction à qualifier, pas une explication canonique rétroactive.

L'antagoniste a raison de craindre une nouvelle catastrophe. Son erreur est de supprimer les marges locales, les objections et les possibilités d'arrêt. Le joueur rétablit ces possibilités avec les habitants. Il ne rend pas la nature parfaitement prévisible.

## Continuité du pilote et progression

**FAIT constaté dans les sources.** Le [pilote atelier](../../workshop/CHAPTER_PASSAGE.md) et `tools/workshop/examples/passage/pack_v2.json` raccordent « Un passage à rétablir » à **Rosyères**. La [spécification antérieure](../../architecture/PILOT_CHAPTER_SPEC.md) parle de Clémenti-Ville. La note atelier signale cet écart et réserve son arbitrage au coordinateur. Le manifeste `chapter.json` conserve aussi des descriptions anciennes. Le présent récit ne déplace aucun accès.

**PROPOSITION de raccord narratif.** Le prologue inclut le pilote existant à Rosyères. Le chapitre 1 commence **après son rapport à Seko** et prolonge l'enquête vers Clémenti-Ville. Il n'ajoute pas un second ouvrage à vannes. Le sigle du relevé ne prouve alors ni sabotage ni culpabilité. L'annotation « Relevé du passage » reste unique et ne donne aucun badge. Le pilote dispose d'un pack ; sa jouabilité complète reste non qualifiée selon la note atelier lue.

Les numéros de chapitre correspondent aux phases 1 à 8. Le prologue et l'interlude ne consomment pas de numéro. La finale vient après le chapitre 8. Les badges de maîtrise M1–M8 sont distincts des badges de l'Acte I. Leur obtention n'altère ni CS ni obéissance. Tous les champions historiques sont conservés dans cette proposition.

Chaque chapitre associe un service rendu hors combat, une enquête et une épreuve d'arène revue. L'épreuve s'ouvre après le service principal du secteur. Les quêtes secondaires restent facultatives, accessibles après le départ du chapitre et sans seuil de complétion. Les preuves indispensables existent sur le parcours principal. Aucun badge ni événement ne requiert une capture rare, une dépense, une heure, une saison ou une attente réelle.

**Liberté encadrée.** Les deux observations du chapitre 1, les deux sites côtiers du chapitre 2 et les deux dossiers du chapitre 3 se traitent dans l'ordre choisi. Après M3, les enquêtes de montagne et du réseau électrique sont accessibles dans l'ordre choisi ; M4 puis M5 restent remis dans cet ordre. Après M5, les préparatifs logistiques d'Algatia peuvent commencer pendant l'enquête forestière ; M6 demeure nécessaire à l'épreuve M7 et à la synthèse scientifique. Vol ou une ancienne visite ouvrent l'exploration, jamais une preuve ou un badge à distance. Les connaissances anticipées sont reconnues par les dialogues.

Les lieux nouveaux cités sont des fonctions narratives proposées. Aucune connexion ni dimension n'est déclarée validée. Les accès secondaires gardent les itinéraires d'origine, une sortie sûre et un retour gratuit. Les paliers de dresseurs reposent sur la référence fixée à l'acceptation ; aucune hausse continue, aucun niveau sauvage adapté et aucun dépassement du niveau 100.

## Prologue — Un passage à rétablir [pilote existant]

- **Lieu :** Bourg-en-Vol, Rosyères et ouvrage du pilote. Clémenti-Ville devient la destination suivante.
- **Objectif hors combat :** effectuer le relevé déjà prévu par le pilote, sans changer son énigme ni sa récompense.
- **Objectif principal :** accepter librement la mission de Seko après les événements post-Ligue préservés, puis lui remettre le relevé.
- **Quêtes secondaires :** les embranchements et rencontres du pilote restent ceux du pack. Aucun ajout à ce pack dans ce lot ; les demandes du chapitre 1 naissent après son rapport.
- **Révélation :** un appareil récent utilise un ouvrage ancien ; son sigle évoque une ligne d'horizon. Rien n'établit encore son rôle causal.
- **Prérequis/verrous :** première Ligue et événements originaux, invitation, acceptation volontaire, rapport acquis. Refuser laisse le postgame original disponible. La référence de difficulté est fixée une seule fois.
- **Récompense :** annotation existante « Relevé du passage » ; aucun objet, Pokémon ou deuxième exemplaire.
- **Badge lié :** aucun.
- **Personnages :** mère, Seko, Odile, technicien, assistante, Mathis, Hugo, Solène ; conserver leurs rôles existants.

## Chapitre 1 / phase 1 — La même eau

- **Lieu :** Clémenti-Ville, routes 102–104, embranchement de berge proposé. Rosyères sert de point de départ de l'enquête.
- **Objectif hors combat :** relever deux témoignages datés et deux repères de niveau, puis convenir avec les habitants d'un itinéraire de livraison sûr.
- **Objectif principal :** établir que deux mouvements d'eau distincts suivent une même impulsion, puis rapprocher leurs instruments du relevé du pilote ; obtenir l'accord de Norman pour vérifier la côte. Le pilote ne fournit pas d'heure comparable et n'est pas réécrit pour en ajouter une.
- **Quêtes secondaires :** « Le détour d'Odile », « Une adresse au sec », « Le repère de Timmy ». Trois demandes découvertes sur place ; détails et carnet dans [CHAPTERS_01_03.md](CHAPTERS_01_03.md).
- **Révélation :** les variations concordent malgré des averses locales différentes. Le sigle appartient à un organisme public de prévention, Horizon **[nom proposé]**. L'association ne démontre pas une intention hostile.
- **Prérequis/verrous :** rapport du pilote ; comparaison des deux sites et itinéraire confirmé ; épreuve de Norman ensuite. La côte reste visitable par les accès ordinaires ; seule l'enquête suivante attend M1.
- **Récompense :** dossier de comparaison annoté, contact de la correspondante côtière, raccourci de berge après sécurisation. Récompenses documentaires sans effet sur la sauvegarde vanilla à ce stade.
- **Badge lié :** M1 « Discernement » **[intitulé proposé]**, Norman ; distinguer rapidité et décision utile.
- **Personnages :** Seko, Norman, Timmy, rival Flora/Brice, Odile, Iris **[nom proposé]**, habitants et livreuse proposés.

**Scène de sortie.** Norman reconnaît le premier titre du joueur : « Tu as déjà prouvé que tu savais gagner. Cette fois, montre-nous ce que ta victoire permet de protéger. » La correspondante de Myokara décrit une balise déplacée alors que le vent était tombé.

## Chapitre 2 / phase 2 — Ce que garde la côte

- **Lieu :** chenaux 105–109, Myokara, Grotte Granite ; halte des Amarres **[petite localité proposée, emplacement à qualifier]**.
- **Objectif hors combat :** rétablir un balisage local à partir de repères terrestres fixes ; copier une inscription sans arracher ni déplacer sa pierre.
- **Objectif principal :** rapprocher les impulsions côtières du dossier de Seko et d'un principe ancien de décharge. Faire acheminer le relevé à Devon.
- **Quêtes secondaires :** « Deux sacs, deux quais », « Le carnet de marée », « La pierre qui chante ». Aucun Pokémon à donner ou capturer.
- **Révélation :** les bâtisseurs conservaient plusieurs issues. Un appareil moderne porte le même modèle de fixation que celui du pilote. Sa pose, pas sa malveillance, est attestée.
- **Prérequis/verrous :** M1 et briefing côtier pour l'enquête principale ; balisage sûr, relevés des deux sites et rapport à Bastien avant son épreuve. Navette locale proposée, gratuite, sans attente de marée ni possession d'une équipe avec CS ; à qualifier sans modifier les traversées vanilla.
- **Récompense :** relevé côtier, calque d'inscription et liaison documentaire vers Mérouville. Aucun nouveau fossile ni cadeau Pokémon automatique.
- **Badge lié :** M2 « Appui » **[proposé]**, Bastien ; agir avec un partenaire sans lui retirer l'initiative.
- **Personnages :** Bastien, Iris **[proposition]**, navigatrice Maëlle **[proposition]**, rival Flora/Brice, artisan de Myokara ; Pierre reçoit le dossier à distance.

**Scène de sortie.** Sur la copie, une ancienne ouverture est visible sous une bride récente. Bastien demande : « Quand on renforce une prise, il faut vérifier ce qu'on immobilise avec elle. » Un transport ordinaire conduit à la suite ; aucun naufrage cinématique ne supprime le retour.

## Chapitre 3 / phase 3 — Les pièces manquantes

- **Lieu :** Mérouville, Devon, route 115 et galerie d'entretien d'une ancienne mine **[lieu proposé]**. Le chemin côtier nouveau ne remplace pas la route originale.
- **Objectif hors combat :** rapprocher un bordereau, un schéma et une plaque observée ; sécuriser un passage d'entretien avec le contremaître avant d'inspecter l'appareil.
- **Objectif principal :** identifier la fonction active de l'équipement Horizon et obtenir une demande de suspension argumentée, puis réussir l'épreuve revue de Roxanne.
- **Quêtes secondaires :** « Les noms sur la plaque », « La caisse sans destination », « Une mesure pour demain ».
- **Révélation :** Devon a fourni des pièces génériques. Horizon a ensuite remplacé un limiteur local par un coupleur pilotable. Une note signée par Aster **[antagoniste proposé]** accepte une « redistribution transitoire » du risque. Ce n'est encore ni la carte du réseau ni la preuve d'un plan contre la Ligue.
- **Prérequis/verrous :** M2 et dossier côtier ; archives et terrain dans l'ordre choisi ; sécurité, inventaire des pièces et preuve directe avant confrontation. Aucun accès à des systèmes réels, aucun vol de document ou cambriolage obligatoire.
- **Récompense :** copie contradictoire du dossier, accès à l'enquête montagneuse et à l'enquête électrique ; M3. Les commandes locales passent en mode sûr, sans désactiver tout le réseau hors champ.
- **Badge lié :** M3 « Mémoire » **[proposé]**, Roxanne ; expliquer la conclusion et ses limites.
- **Personnages :** Roxanne, Pierre Rochard, Seko à distance, Timmy, Iris et Aster **[propositions]**, archiviste et contremaître proposés. Devon demeure un allié qui doit documenter sa part.

**Scène de sortie.** Aster accepte publiquement l'arrêt du module local. Il refuse un arrêt général sans solution de remplacement : « Vous avez démontré un défaut. Vous n'avez pas supprimé ce qu'il devait empêcher. » Pierre prend l'objection au sérieux sans lui céder les preuves.

## Chapitre 4 / phase 4 — La chaleur des abris

- **Lieu :** routes 113–114, déviation montagneuse et Vermilava ; hameau des Cendres **[proposition]**, refuge sans nouvelle ville imposée.
- **Objectif hors combat :** reconnaître deux accès, établir un itinéraire d'évacuation et répartir les abris ; ouvrir un passage de retour avant l'inspection profonde.
- **Objectif principal :** confronter des traces de purge à un témoignage d'anciens membres de la Team Magma, puis faire arrêter une expérience locale sans provoquer une nouvelle décharge vers l'aval.
- **Quêtes secondaires :** « La réserve du refuge » : compter les besoins, sans payer une ressource obligatoire ; « Des lunettes à rendre » : retrouver le propriétaire d'une protection de chantier ; « La voix sous la cendre » : remettre une lettre d'excuses sans imposer son acceptation.
- **Révélation :** les premières mesures d'Horizon ont réellement évité un débordement mineur. Des alarmes ultérieures ont été reclassées en coût acceptable. Max reconnaît des relevés issus de ses anciens travaux ; son témoignage doit être recoupé.
- **Prérequis/verrous :** M3 ; enquête de ce chapitre et de phase 5 accessibles en parallèle. Validation du plan d'abri et arrêt local sûr avant l'épreuve d'Adriane ; M4 précède M5. La protection de chantier nécessaire est prêtée gratuitement ; aucun équipement rare exigé.
- **Récompense :** refuge fonctionnel, déviation ouverte, registre des alarmes et M4. Les conséquences climatiques motivent le nouvel accès sans remodeler toute la ville.
- **Badge lié :** M4 « Sang-froid » **[proposé]**, Adriane.
- **Personnages :** Adriane, Timmy, anciens membres Magma, Max, Iris **[proposition]**, habitants. Max n'est ni absous ni rendu responsable de tous les incidents.

**Scène de sortie.** Timmy refuse d'être seulement celui qu'on met à l'abri. Il propose un second trajet, le fait vérifier, puis conduit lui-même un petit groupe. Adriane le remercie pour son travail, sans discours sur sa fragilité.

## Chapitre 5 / phase 5 — À qui va la lumière

- **Lieu :** route 111, Lavandia et New Lavandia ; annexe électrique séparée **[proposition]**.
- **Objectif hors combat :** tracer les circuits, maintenir les services essentiels et isoler la dérivation expérimentale par une séquence de coupures annoncées. Énigme de continuité, différente des vannes du pilote.
- **Objectif principal :** arrêter le prélèvement clandestin d'énergie et obtenir un schéma exploitable des liaisons entre stations.
- **Quêtes secondaires :** « L'enseigne éteinte » : aider un atelier à choisir un horaire de maintenance sans horloge réelle ; « La pompe du jardin » : trouver une dérivation sûre ; « Trois batteries, trois usages » : identifier leur propriétaire, sans objet consommable exigé.
- **Révélation :** le réseau ne se contente pas d'observer ; il force les sites à répondre ensemble. La demande de puissance a été volontairement dissimulée dans les besoins de maintenance. Arthur fournit un journal maritime utile mais cherche à minimiser ses propres anciens prélèvements.
- **Prérequis/verrous :** M3 pour commencer ; enquête électrique, services préservés et M4 pour l'épreuve de Voltère et M5. Avoir résolu l'enquête en avance évite de la rejouer. Aucun paiement ni manipulation de Pokémon requis pour alimenter un appareil.
- **Récompense :** alimentation locale restaurée, schéma partiel des stations et M5 ; pas de nouvelle CS ni de cadeau légendaire.
- **Badge lié :** M5 « Continuité » **[proposé]**, Voltère.
- **Personnages :** Voltère, Pierre, Arthur, rival Flora/Brice, Timmy en relais, techniciens. Iris transmet un refus écrit de publication reçu de sa direction.

**Scène de sortie.** Une ville éclairée fait place à une fenêtre noire sur le schéma : les stations forestières ne répondent plus au laboratoire, mais continuent de recevoir des ordres.

## Chapitre 6 / phase 6 — Lire entre les pluies

- **Lieu :** routes 119–120, Institut Météo, Cimetronelle et sentiers de canopée proposés.
- **Objectif hors combat :** rétablir trois relevés indépendants et comparer leurs marges d'erreur ; baliser les sentiers sans dépendre de la météo en cours.
- **Objectif principal :** reconstituer le réseau ancien et démontrer la rétroaction des dispositifs modernes ; remettre une preuve publique contrôlable aux responsables du circuit.
- **Quêtes secondaires :** « Le pluviomètre penché » : corriger une installation ; « Une lettre au-dessus des arbres » : réunir deux correspondants ; « Le sentier des absents » : mettre à jour un passage abandonné, sans personne disparue à sauver sous délai.
- **Révélation :** les ouvrages répartissaient les contraintes ; la synchronisation imposée les amplifie. Iris **[proposition]** a signalé ce défaut. Aster **[proposition]** l'a maintenu en connaissance des risques locaux, persuadé d'éviter une catastrophe plus grande. Le modèle a besoin d'un signal de référence étudié à Algatia.
- **Prérequis/verrous :** M5 ; trois relevés, confrontation des résultats et chemin sécurisé avant Alizée. La météo réelle enrichit l'ambiance ; les données nécessaires sont conservées dans les instruments.
- **Récompense :** carte narrative du réseau avec incertitudes, alerte transmise à Marc, M6. L'affichage réel du PokéNav attend l'audit de capacité.
- **Badge lié :** M6 « Lecture » **[proposé]**, Alizée.
- **Personnages :** Alizée, Iris, Seko, rival Flora/Brice, personnel météo ; Timmy apporte des relevés obtenus par son propre itinéraire. Iris rend ses archives publiques et reste comptable de ses décisions antérieures.

**Scène de sortie.** Une alerte a été reçue par la Ligue avant la visite du joueur. Marc a lancé une vérification technique et gelé les essais, sans pouvoir annuler les engagements déjà pris par Horizon. Il demande une preuve sur le signal d'Algatia avant toute reprise.

## Chapitre 7 / phase 7 — Un ciel de référence

- **Lieu :** Nénucrique, chenaux vers Algatia et Centre Spatial ; embarcadère d'observation **[proposition]**.
- **Objectif hors combat :** confronter les autorisations de transport, protéger les observations indépendantes et préparer une expédition sans abandonner la liaison avec Hoenn.
- **Objectif principal :** identifier le rôle d'un fragment extraterrestre étudié par Horizon, puis préparer sa comparaison avec des traces du Site Météore, du Pilier Céleste et d'Aurore.
- **Quêtes secondaires :** « La lunette du quai » : rétablir un repère d'observation ; « Une caisse pour le concours » : réorienter un envoi sans modifier les concours ; « Les relevés du navigateur » : comparer deux routes sans imposer de traversée nocturne.
- **Révélation :** Horizon utilise la réponse du fragment comme référence de synchronisation. Cette référence est instable au contact du réseau. Il n'existe ni seconde météorite menaçant Hoenn ni apocalypse séparée. Le fragment ne commande pas Deoxys et n'est pas présenté comme une partie de son corps.
- **Prérequis/verrous :** M5 pour aider aux préparatifs ; M6, dossier météo et protocole d'observation pour l'épreuve de Lévy et Tatia. M7 ouvre la synthèse de l'interlude, pas une distribution Pokémon automatique.
- **Récompense :** dossier d'observation, moyen de transport proposé sous réserve de compatibilité et M7 ; aucune promesse de Ticket Aurore légalement qualifié.
- **Badge lié :** M7 « Vigilance » **[proposé]**, Lévy et Tatia, un badge unique pour leur arène.
- **Personnages :** Lévy, Tatia, Pierre, personnel du Centre Spatial, rival Flora/Brice, Iris et Aster **[propositions]**. Un personnage de concours peut aider à la logistique, sans changer son activité.

**Scène de sortie.** Aster défend une expérience décisive devant les responsables de la Ligue. Il présente ses courbes, puis demande : « Combien d'incertitude accepterez-vous la prochaine fois ? » Le joueur dispose désormais de mesures pour lui répondre.

## Interlude — La distance d'Aurore

- **Lieu :** Site Météore, Pilier Céleste, dossier d'Île Aurore ; visite de l'île sous réserve de la porte de légalité.
- **Objectif hors combat :** comparer trois traces indépendantes, replacer les notes anciennes dans leur contexte et établir une méthode d'arrêt progressive.
- **Objectif principal :** démontrer que le fragment ne peut servir de référence fixe ; comprendre comment désynchroniser les stations sans concentrer leur décharge sur une seule ville.
- **Quêtes secondaires :** « L'ombre du relevé » : dater un croquis ; « Un retour sans prélèvement » : restituer les outils d'étude sans emporter de pierre. L'exploration de Deoxys est facultative.
- **Révélation :** la variation est constitutive du signal. Les anciens comparaient des réponses ; ils ne recherchaient pas un ordre immuable. La réponse liée à Aurore confirme le même phénomène déjà observé à Hoenn. L'interlude répond au fil rouge commencé au pilote.
- **Prérequis/verrous :** M7 et dossier des trois comparaisons. **La preuve principale est l'analyse d'archives d'observation au Centre Spatial, mise en regard des deux sites de Hoenn.** Sa provenance doit être expliquée et vérifiable dans le récit. Si l'accès à Aurore est qualifié, la visite ajoute une observation directe, sans remplacer cette preuve ni changer la conclusion. Si l'accès reste bloqué, le chapitre principal se termine sur le même dossier ; aucun faux ticket n'est remis. Ce sont deux modalités d'accès à une annexe, pas deux fins.
- **Récompense :** protocole de désynchronisation et destination du sanctuaire ; ni capture ni objet d'événement requis pour poursuivre.
- **Badge lié :** aucun.
- **Personnages :** Pierre, Seko, rival Flora/Brice, Iris **[proposition]** ; Timmy assure le relais des résultats avec Marc. Aucun nouveau peuple ancien ou personnage d'une adaptation externe imposé.

**Annexe Deoxys, à qualifier séparément.** Respecter Île Aurore, puzzle et rencontre vanilla, niveau 30, forme Vitesse et toutes les contraintes Gen III. Ne pas réécrire leurs textes ici. Lire les états antérieurs : déjà capturé, rencontré, fuite, K.O., événement indisponible. Aucun reset, doublon ou cadeau de compensation. Le protocole est obtenu indépendamment. Un éventuel Ticket Aurore de quête ne peut être implémenté sans preuve de compatibilité ; ne jamais l'appeler distribution Nintendo authentique.

**Scène de sortie.** Pierre referme le dossier : « Nous cherchions une note tenue. C'est une conversation. » Le rival demande que les mesures brutes accompagnent le rapport. Le joueur choisit qui les présente ; le contenu et l'issue restent identiques.

## Chapitre 8 / phase 8 — La dernière mesure

- **Lieu :** chenaux 124–134, Atalanopolis et sanctuaire de décharge **[extension proposée, distincte des événements de l'Acte I]**.
- **Objectif hors combat :** reconnaître les issues, ouvrir une réserve de dissipation et tester le protocole sur une station isolée ; protéger les traversées existantes.
- **Objectif principal :** obtenir la preuve que le dispositif central d'Horizon vise le relais d'Éternara, puis gagner le huitième badge pour participer au circuit revu.
- **Quêtes secondaires :** « Les amarres hautes » : mettre à jour les refuges marins ; « La copie de Juan » : comparer deux versions d'un texte d'entretien ; « Un message pour la rive » : transmettre des nouvelles sans traversée dangereuse imposée.
- **Révélation :** Éternara est le point de commande moderne installé pour une démonstration publique pendant le nouveau circuit. Le sanctuaire était une issue du réseau, pas son centre absolu. Le registre de maintenance et un plan de câblage prouvent le lien avec la Ligue. Les badges ne sont ni des clés énergétiques ni des composants rassemblés par le joueur pour Aster.
- **Prérequis/verrous :** M7, protocole de l'interlude, station test sécurisée et dossier du sanctuaire ; épreuve de Juan ; M8. L'alerte part avant l'épreuve. Les adultes et les techniciens commencent la protection d'Éternara pendant que le joueur termine sa qualification sportive.
- **Récompense :** réserve opérationnelle, preuve de destination, M8 et accès sportif à la seconde Ligue. Aucune résolution générale anticipée.
- **Badge lié :** M8 « Mesure » **[proposé]**, Juan.
- **Personnages :** Juan, Marc à distance, Pierre, Timmy, Iris **[proposition]**, navigateurs. Marc confirme que la démonstration est interdite et le relais isolé ; Horizon conserve cependant un accès technique antérieur dont l'étendue n'est pas encore connue.

**Scène de sortie.** Juan ne promet pas que tout ira bien. Il constate que les moyens d'agir sont enfin prêts. Le dernier plan montre l'alerte reçue à Éternara, sans révéler encore le contournement du relais.

## Finale — Ce qu'un titre engage

- **Lieu :** Éternara, parcours de la seconde Ligue, couloirs de service et terrasse de maintenance proposés. Les installations d'origine restent reconnaissables.
- **Objectif hors combat :** suivre trois branches de secours dans l'ordre choisi : libérer une sortie, préserver les soins et transmettre les consignes aux stations. Puis atteindre le relais isolé par une voie de service.
- **Objectif principal :** achever le circuit revu, empêcher l'activation forcée d'Horizon et désynchroniser le réseau selon le protocole démontré. Une confrontation finale unique oppose le joueur à Aster **[antagoniste proposé]**.
- **Quêtes secondaires :** « Les équipes au repos » : retrouver les responsables de deux groupes ; « Les pages du Panthéon » : aider à conserver une copie documentaire, sans réécrire les données ; « Après la foule » : prendre des nouvelles des employés après la crise. Elles ne conditionnent aucune évacuation réussie dans l'histoire.
- **Révélation :** Aster a conservé un bypass de maintenance, préparé avant le gel des essais. Il a besoin du relais, pas du titre du joueur. Il utilise sa place de partenaire technique pour atteindre Marc, directeur provisoire du circuit. Le projet est un choix conscient de gouvernement du risque, pas un accident ou une possession.
- **Prérequis/verrous :** huit badges de maîtrise pour le circuit sportif ; Conseil 4 entièrement revu. L'exploration de secours commence lors de la rupture et reste praticable après défaite. Les alliés traitent les autres stations ; le joueur n'est pas téléporté de ville en ville pour répéter huit interrupteurs.
- **Récompense :** crise résolue, seconde reconnaissance sportive, épilogue et compétition récurrente. Premier titre, Panthéon et événements uniques conservés. Une défaite de gameplay permet une reprise ; ce n'est pas une fin alternative.
- **Badge lié :** aucun neuvième badge ; les huit maîtrises sont reconnues ensemble.
- **Personnages :** Marc, Conseil 4 historique aux équipes revues, Timmy, rival Flora/Brice, Seko, Pierre, Iris, Aster **[propositions]**, champions et habitants mobilisés. Max et Arthur apportent des moyens vérifiés, sans pardon collectif automatique.

### Déroulement final proposé

1. **Accueil.** Le joueur est présenté comme vainqueur de la première Ligue. Timmy est un autre qualifié du nouveau circuit. Leur duel se place avant l'entrée au Conseil 4, comme rencontre de participants ; Timmy n'occupe pas un siège inventé. Il conserve son équipe et son projet après sa défaite.
2. **Conseil 4.** Damien, Spectra, Glacia et Aragon disposent d'épreuves et d'équipes entièrement revues, à concevoir ailleurs selon Gen III. Les dialogues parlent de décision, de mémoire, d'appui et de mesure. Chaque victoire reste acquise pendant la crise ; sa persistance doit être qualifiée.
3. **Renversement.** Avant le combat de Maître prévu contre Marc, Aster exige qu'il laisse une dernière démonstration. Marc refuse ; leur affrontement oppose deux responsables de l'événement. Marc perd ce duel, mais le titre antérieur du joueur demeure. Aster active le bypass ; la rupture apparaît d'abord sur les appareils, puis dans les accès de service.
4. **Action commune.** Marc reste capable d'organiser l'évacuation. Le joueur traite les trois objectifs hors combat. Iris transmet les commandes ; Pierre vérifie les limites ; Timmy tient une liaison qu'il a lui-même choisie ; le rival recoupe les retours des stations. Les points de soin et la sortie restent accessibles.
5. **Confrontation.** Aster s'oppose à l'arrêt au relais central. Il veut gagner du temps pour stabiliser sa synchronisation. Le combat final est un combat Gen III classique ; pas de Pokémon fusionné, forme nouvelle ou mécanique moderne. Sa défaite libère l'accès à la commande. Le joueur confirme l'arrêt progressif déjà préparé. Les alliés exécutent leurs tâches en parallèle.
6. **Résolution.** Les relevés de plusieurs sites reviennent dans leur plage locale. Le réseau cesse d'amplifier les anomalies. Les dégâts limités exigent des réparations concrètes, sans bilan macabre. Le fragment est confié à une étude indépendante. Horizon cesse ses essais ; les preuves sont conservées. Aster accepte la réalité de son échec, pas le principe adverse : « Vous avez empêché cette activation. Vous n'avez pas aboli le prochain risque. » Il quitte le dispositif sous surveillance des responsables ; aucune fuite relançant la crise à la dernière image.
7. **Clôture sportive.** Après les secours et un repos explicitement proposé, Marc offre le combat de Maître interrompu. Il est joué, avec équipe revue, avant le générique ; le joueur choisit quand revenir, pas s'il existe une autre fin. La victoire achève officiellement la seconde Ligue. La confrontation de crise contre Aster reste le sommet narratif ; le duel contre Marc conclut le contrat sportif. Un échec au duel permet une revanche et ne réactive pas la catastrophe.
8. **Épilogue.** Visites libres : détour devenu passage ordinaire, balises en place, galerie confiée aux ouvriers, instruments ouverts aux chercheurs. Timmy prépare ses propres déplacements. Flora/Brice publie un relevé signé de ses contributeurs et annonce vouloir progresser comme dresseur ; aucun titre d'Acte III n'est attribué maintenant. Seko distingue « comprendre assez pour agir » de « tout prévoir ».
9. **Après-générique.** Deux stations désynchronisées mesurent, chacune à sa façon, une lente modification du littoral. Seko ouvre un dossier de suivi ordinaire. Aucune nouvelle urgence ni menace d'échec rétroactif : l'Acte II est résolu. L'Acte III peut explorer cette transformation ultérieure, sans nouvelle génération, retrait d'équipe ou carte III implémentés ici.

## Contrats de cohérence pour les textes suivants

- Le joueur agit parce qu'il a accepté la mission ; les secondaires lui laissent toujours répondre « Plus tard ».
- Le sigle, la présence d'un appareil et la preuve d'un choix risqué sont trois degrés différents de connaissance. Le carnet les distingue.
- Les données obligatoires sont copiées ou consignées, jamais conservées dans un objet jetable ou un Pokémon échangeable.
- Aucun personnage ne sait avant le chapitre prévu ce que seuls le joueur et le calendrier des révélations savent.
- Les annotations et accès proposés sont des données de conception. Ne pas réserver ici d'IDs natifs, injecter de faux objets officiels ou déclarer un sidecar déjà disponible.
- Les huit badges n'alimentent pas le réseau. Les services rendus établissent la confiance et les compétences requises pour le circuit.
- La Zone de Combat et les concours restent inchangés. Aucun lien externe, caméo obligatoire ou connaissance d'une adaptation n'est nécessaire.

## Vérification documentaire et point de reprise

**VERIFICATION réalisée pour cette version.** Lecture de la bible entière, de la charte, de la spécification du pilote, de la note atelier et des trois JSON du dossier pilote, puis du contrat de compatibilité. Comparaison des principes de progression et des éléments de continuité ; ce travail n'est pas une recette moteur. La liste explicite des invariants vérifiés est dans [REVEALS.md](REVEALS.md#vérification-explicite-contre-la-bible-v03).

**RISKS.** Toponymie pilote à arbitrer par le coordinateur ; accès Aurore, légalité, géographie, sauvegarde et rythme à qualifier par les chantiers compétents. La cible 20–25 h n'est pas mesurée. Aucun remplacement de champion ni contenu Acte III engagé.

**NEXT ACTION.** Relire les choix de noms et le mécanisme proposé, puis transformer les chapitres acceptés en spécifications d'événements. Conserver le pilote et ses réserves de qualification. Ne produire cartes, rencontres ou méthodes d'obtention qu'après leurs portes propres.
