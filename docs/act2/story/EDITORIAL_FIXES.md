# Revue éditoriale — chapitre 1, chapitres 1 à 3 et personnages

**Statut : PARTIAL.** Lecture éditoriale distincte de la rédaction initiale, mais réalisée dans le même lot que les réécritures et la directive : ce n'est **pas une revue indépendante par un autre lecteur**. Verdict humain indépendant et lecture en jeu restent à obtenir. Jugements sur des propositions non intégrées ; les citations sont celles des documents sources. Grille : [directive créative](../CREATIVE_DIRECTIVE.md).

## Les 207 entrées du chapitre 1

**Périmètre et méthode.** Les 207 entrées de `dialogues/ch01_dialogues.json` ont été lues, y compris les panneaux, variantes, défaites, carnets et historiques. L'unité comptée est l'entrée JSON, non la boîte ni la scène. Les critères applicables sont fonction/apport, voix/rythme, causalité/continuité et, à l'échelle des séries, identité/variété et lisibilité. Les critères visuels, combats d'équipe et légalité sont N/A pour ce texte seul. Les états et interactions ont été examinés d'après leurs descriptions, sans exécution des scripts. Une entrée est dite suffisante si tous les critères applicables lui paraissent à 2 ; toute entrée ci-dessous a au moins un 1. Aucun 0 identifié dans ce périmètre documentaire. Les catégories sont exclusives pour le comptage : un défaut dominant par entrée ; d'autres défauts peuvent coexister.

**Résultat estimé : 178/207 suffisantes (86,0 %) ; 29/207 à reprendre (14,0 %).** Ce pourcentage est un jugement éditorial de cette lecture, pas une mesure de qualité en jeu ni une acceptation indépendante. Les 178 autres entrées ne sont pas déclarées parfaites : elles ne justifient pas de réécriture ciblée à ce stade. Le carnet, par exemple `journal_m_3_cote`, est volontairement fonctionnel ; sa répétition structurante aide à reprendre l'objectif. Les habitants `local_lila` et `local_suzon` ont un détail Pokémon et une chute propre : leur apport et leur voix sont jugés suffisants.

Les identifiants ci-dessous portent tous le préfixe `a2.c1.dlg.`. La note indiquée s'applique au critère faible ; les autres critères applicables sont jugés à 2 dans la portée ci-dessus. Chaque entrée nommée est réécrite dans `dialogues/ch01_revisions.json`, avec le même identifiant et ses métadonnées d'origine. Le fichier est une copie complète du manifeste ; les 178 autres boîtes restent identiques.

| Catégorie dominante | Nombre | Critère / note ; preuve citée | Entrées à reprendre |
| --- | ---: | --- | --- |
| Règles internes dans la bouche d'un personnage ou sur un panneau | 10 | Voix/rythme **1/2** : `dresseuse_apres`, « Mon combat ne décide d'aucun accès » ; `norman_defaite_joueur`, « Le relevé n'a pas disparu » explique l'état plutôt que de parler au joueur. Les informations de reprise utiles restent sous une forme naturelle. | `seko_depart`, `norman_reprise_enquete`, `norman_defaite_joueur`, `norman_reessai`, `norman_apres`, `soins_accueil`, `dresseuse_apres`, `dresseuse_defaite_joueur`, `panneau_soins`, `panneau_maitrise` |
| Répliques de combat interchangeables | 8 | Identité/variété **1/2** : `promeneur_engagement` et `ornithologue_engagement` disent tous deux « Mon équipe est prête ; à toi de choisir la tienne. » Les quatre reprises répètent aussi « Si ton équipe est prête ». | `promeneur_engagement`, `ornithologue_engagement`, `pecheur_engagement`, `dresseuse_engagement`, `promeneur_reessai`, `ornithologue_reessai`, `pecheur_reessai`, `dresseuse_reessai` |
| Explication ou intention trop explicite | 6 | Voix/rythme **1/2** : `timmy_demande`, « Je veux choisir mes étapes moi-même », annonce son arc au lieu de le laisser agir ; `synthese_norman` cumule constat, règle du titre et présentation de l'épreuve. | `iris_presentation`, `synthese_sigle`, `synthese_norman`, `timmy_demande`, `timmy_remise`, `seko_reprise` |
| Formule fabriquée ou chute peu naturelle | 5 | Voix/rythme **1/2** : `seko_refus`, « poser la suite des questions » ; `local_abel`, « Les histoires restent souvent un peu plus longtemps », donne une chute abstraite à un détail concret. | `seko_refus`, `eloi_hors_quete`, `local_abel`, `local_paule`, `local_simon` |

**Points de contrôle à la reprise.** La variante `synthese_sigle` doit être relue avec les deux voies de rencontre d'Iris : elle conserve sa présentation et le caractère incertain du sigle. `synthese_norman` conserve les badges, l'incertitude et l'ouverture de l'épreuve. Les nouvelles répliques de dresseurs n'attribuent ni équipe précise supplémentaire ni victoire conditionnelle. Vérifier les retours à la ligne, les glyphes et la largeur réelle en moteur ; aucune interprétation de combat ni disponibilité des services n'a été testée. Les suppressions de rappels méta reposent sur les indications du carnet et l'accessibilité spécifiée, à vérifier à l'intégration.

## Chapitres 1 à 3

**Évaluation.** L'enchaînement eau → balisage → commande active constitue un fil causal. Les observations précèdent les conclusions et Aster défend une position plutôt qu'un mal gratuit. La répétition du triptyque « relevé / incertitude / retour sûr », des scènes de synthèse avant chaque badge et des formulations sur les preuves peut pourtant rendre les chapitres interchangeables. Les états ci-dessous sont des propositions : ne pas modifier la progression par simple retouche de voix.

| Passage | Diagnostic selon la grille | Correction concrète proposée |
| --- | --- | --- |
| C1.1, Seko : « Cette enquête n'est pas une nouvelle façon de te le faire mériter. » | Voix **1/2** : justification de règle adressée au joueur. | « Passe voir Norman à Clémenti. Il connaît les habitants mieux que moi. » Le titre est déjà protégé par le cadrage et d'autres mentions. |
| C1.2, rival : « Si l'on écrit seulement “il a plu”, on fait disparaître ce qui nous gêne. » | Rythme **1/2** : le sous-texte scientifique est formulé en leçon. | « Ici, il pleuvait. Là-bas, le linge séchait ! Je garde les deux notes. » Vérifier que le linge est connu dans cette scène avant de l'employer ; sinon : « Et là-bas, pas une goutte ! » seulement si le relevé l'établit. À défaut : « Les averses ne collent pas. Je garde les deux notes. » |
| C2.1 et C2.6, Bastien : « On peut être fort et mal prendre appui » ; « Tu as tenu sans t'enfermer. » | Identité/variété **1/2** : métaphore de maîtrise répétée, semblable aux conclusions de Norman et Roxanne. | Au quai : « Attention aux rochers ! Maëlle connaît le passage ; écoute-la bien. » Après combat : « Quel match ! Tu m'as fait changer de pied. Voici Appui ! » Ne pas attribuer une tactique non vérifiée à une partie réelle sans variante. |
| C2.2B, rival : « Si l'une est fausse, nous devons pouvoir le retrouver. » | Voix **1/2** : nouvelle maxime documentaire après C1. | « Deux feuilles, deux heures. Si ça ne colle plus, on saura où regarder ! » |
| C3.1, Roxanne : « Les documents ne sont pas là pour défendre un nom. » | Voix **1/2** : déclaration abstraite proche de Pierre et Iris. | « Commençons par la date de livraison. Ensuite, cherchons qui a demandé la modification. » |
| C3.4, Pierre : « Une preuve locale solide vaut mieux qu'une explication générale trop tôt. » | Rythme **1/2** : la réplique répète la réserve d'Iris. | « Voilà qui explique ce boîtier. Pour les autres sites, il faudra vérifier. » |
| C3.5, Aster : « J'ai fait simplifier les fiches. Elles devaient permettre le déploiement. Je vois maintenant ce qu'elles ont masqué. » | Motivation **1/2** : aveu très commode au premier échange ; risque de résoudre trop vite la responsabilité. | « J'ai demandé une fiche utilisable par les équipes. Montrez-moi ce qui manque : je veux voir la version qu'elles ont reçue. » Maintenir sa signature, l'avenant et la note de risque comme preuves, ainsi que l'arrêt local accepté. |

**À vérifier en conception.** Le second chapitre a déjà une mécanique de balisage liée à la côte ; le troisième peut davantage faire sentir le chantier et ses travailleurs. Éviter de substituer trois nouvelles listes d'objets à inspecter aux trois premières. L'implantation géographique, les indices visuels et le déroulement en jeu ne sont pas mesurés ici.

## CAST.md — voix et corrections proposées

**Évaluation.** Les désirs, limites de connaissance et trajectoires sont définis. En revanche, les voix reposent souvent sur « preuve », « relevé », « responsabilité » et sur des phrases équilibrées qui pourraient être échangées. Les exemples ci-dessous sont des propositions de voix, pas des répliques déjà intégrées. Les personnages historiques demandent une comparaison aux scènes françaises vanilla avant validation.

| Personnage | Ce qui sonne générique / correction concrète |
| --- | --- |
| Seko | Le discours sur les fiches le rapproche d'Iris. Préférer une curiosité chaleureuse : « Tiens, l'eau est montée sans pluie ? Allons demander à ceux qui l'ont vue ! » |
| Pierre | « Gardons une copie que quelqu'un d'autre pourra contredire » pourrait venir de tout le groupe. L'ancrer dans son œil de collectionneur : « Deux trous récents sur cette pièce... Quelque chose a été retiré. » |
| Marc | La phrase sur le titre expose une règle. Préférer un geste de responsable : « Faites sortir les visiteurs. Je reste ici avec l'équipe. » |
| Timmy | La progression est solide, mais ses demandes de permission peuvent la répéter. « J'ai repéré le pont depuis l'autre versant. Je vais vérifier si on voit aussi l'abri. » |
| Flora / Brice | Les chiffres et carnets dominent. Ajouter vivacité et relation : « Ton carnet est déjà trempé ? Le mien n'a pas fait mieux ! Comparons quand même. » |
| Aster | Le vocabulaire de la responsabilité peut devenir un slogan. Montrer un choix et son coût : « Si je ferme cette station, où va l'eau qu'elle retient ? Donnez-moi un autre passage. » Ne pas faire de cette inquiétude une excuse. |
| Iris | La copie et la fiche reviennent sans cesse. Sa voix doit gagner en assurance par une action : « Cette ligne manque sur ma fiche. Je demande le relevé entier. » |
| Norman | Le discernement devient une abstraction. « Léonie connaît sa tournée. Écoutons d'abord ce qu'elle en dit. » |
| Bastien | Trop de métaphores d'appui. « Maëlle, tu me montres ces rochers ? Je n'aimerais pas les rencontrer de trop près ! » |
| Roxanne | Éviter la maxime pédagogique. « Regarde les dates sur ces deux plans. Lequel est arrivé en premier ? » |
| Adriane | La responsabilité des abris peut lui donner la même voix que Marc. « Toi, à l'abri avec eux ! Je vérifie le dernier chemin. » |
| Voltère | Garder son énergie sans plaisanter pendant le danger : « Ah ! Cette ligne alimente aussi le Centre Pokémon. On la laisse tranquille. » |
| Alizée | Éviter une généralité sur les échelles. « D'en haut, la trouée s'arrête au ruisseau. Allons voir pourquoi. » |
| Lévy et Tatia | Deux voix distinctes, sans finir chaque phrase ensemble. Lévy : « Ce signal vient de l'est. » Tatia : « Et il revient trop vite. On vérifie ? » |
| Juan | Ne pas réduire sa voix à une maxime de contrôle. « Doucement. Si tu remues toute l'eau, tu ne verras plus le fond. » |
| Max | Éviter le témoin technique interchangeable : « La roche a cédé ici. Mes anciens relevés ne disent pas ce qui l'a poussée. » |
| Arthur | Rendre son assurance maritime puis son hésitation : « Ce courant, je le connais ! ... Attends. J'ai omis un prélèvement dans mon journal. » |
| Léonie, Maëlle, Marin, Élise et autres alliés | Leurs rôles sont concrets mais plusieurs parlent surtout d'un retour sûr ou de documents. Léonie : « Mes colis passent là-haut. Moi aussi, j'espère ! » Maëlle : « Aligne la pointe fendue avec ce rocher ; la balise devrait être entre les deux. » Marin : « Laissez-moi dégager cette charge. Gardez la sortie libre. » Élise : « Ce plan porte un autre numéro. Je vais chercher sa première version. » Pour Odile, conserver le texte du pilote ; pour les autres alliés, caractérisation à préciser lors de leur scène. |

### Autres rôles nommés ou collectifs du CAST

Ces exemples restent des propositions pour des apparitions futures. Ils ne remplacent aucun texte du pilote.

| Personnage ou rôle | Voix et correction concrète |
| --- | --- |
| Mère du joueur | Accueil simple : « Tu repars déjà ? Il reste du gâteau si tu veux en emporter. » |
| Odile | Sa relation avec son amie lui donne une voix propre : « Elle va encore prendre le grand chemin si personne ne la prévient ! » Ne pas retoucher sa scène du pilote. |
| Assistante du pilote | Pratique, sans confondre son rôle avec Iris : « La lettre est arrivée pour toi. Je l'ai gardée au sec. » |
| Mathis | Identité à relever dans le pilote avant de fixer sa voix. Proposition à confronter à l'existant : « Je reconnais ce passage ! Il a bien changé. » |
| Hugo | Identité à relever dans le pilote. Proposition : « Tu prends cette route aussi ? Bonne promenade ! » À singulariser après lecture de ses textes existants. |
| Solène | Identité à relever dans le pilote. Proposition : « Je m'arrête toujours ici pour regarder le chemin. » À singulariser après lecture de ses textes existants. |
| Gardien des Amarres | Attaché au registre, mais pas réduit aux chiffres : « Ce bateau aurait dû repartir. Je lui ai fait signe de rester au quai. » |
| Artisan de Myokara | Sens du matériau : « Cette rainure est lisse. L'eau y passe depuis longtemps ; je ne sais pas lire les signes. » |
| Personnel météo et spatial | Les fonctions collectives ne suffisent pas à créer des voix. Exemple météo : « Cette averse n'apparaît pas sur notre relevé d'hier. Je vais vérifier l'heure. » Attribuer une identité et une voix propres à chaque intervenant retenu. |
| Personnage de concours ou Meneur de Zone | Personnage non choisi : aucune voix définitive ne peut être évaluée. Après sélection, relever ses scènes vanilla et écrire une réplique liée à son activité. |

## Suite

Faire relire séparément les 207 entrées, les réécritures et les propositions ci-dessus par un lecteur indépendant. Arbitrer les corrections, puis vérifier les conditions, la chronologie, les boîtes et les voix dans le moteur. Ne pas importer automatiquement le manifeste de révision : il reste une proposition éditoriale avec IDs virtuels.
