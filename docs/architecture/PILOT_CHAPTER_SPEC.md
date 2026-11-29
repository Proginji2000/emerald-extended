# EE-015 — spécification du chapitre pilote

Date : 29 novembre 2026. Statut : proposition jouable à prototyper, aucun contenu produit.

## Cadre décidé et proposition narrative

**FAIT — bible.** Après la Ligue, préserver réveil, choix Latias/Latios et Passe Bateau. La mère indique que Seko souhaite voir le joueur ; l'acceptation reste volontaire. Le pilote doit couvrir route, accès modifié, petit donjon, PNJ, énigme, dresseurs, récompense, carnet, sauvegarde/reprise/export et FR/voxel sur Thor : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:18`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:64`.

**FAIT — backlog.** EE-015 dépend d'EE-001/002/013/014/021 et coordonne EE-022/023. EE-016 est son parent d'intégration, pas un prérequis : `docs/EMERALD_EXTENDED_BACKLOG.md:118`, `docs/EMERALD_EXTENDED_BACKLOG.md:126`.

**RECOMMANDATION — scénario révisable.** Titre de travail : « Un passage à rétablir ». Seko demande un relevé près de Clémenti. Un ancien ouvrage de drainage provoque un détour inhabituel. Un technicien veut sécuriser le passage, pas combattre un légendaire. Le joueur découvre un appareil de mesure moderne installé sur une structure ancienne. L'indice reste compatible avec Horizon sans dévoiler sa responsabilité. Aucun nom d'antagoniste ou remplaçant de champion n'est fixé.

Objectif du prototype : démontrer une boucle d'exploration, de résolution et de persistance. Il ne comprend ni nouvelle arène ni badge de maîtrise ni rencontre Pokémon inédite. La durée sera mesurée ; aucune promesse d'heures n'est déduite de ce chapitre.

## Déclenchement et périmètre géographique

1. Terminez les événements post-Ligue originaux. Présentez ensuite l'invitation de la mère, sans remplacer leur dialogue ou interrompre leur script.
2. Laissez le joueur visiter Seko quand il le souhaite. Décrivez la mission et la référence de difficulté avant son acceptation en jeu.
3. Sur acceptation, engagez la paire save/sidecar, `world_state=II`, `mission_accepted=true`, `difficulty_ref`, quête découverte et `pilot_step=1` dans une transaction.
4. Rendez visible un accès secondaire près de la sortie est de Clémenti, sur le secteur de la route 102. Vérifiez sa faisabilité physique dans les cartes source avant de le fixer. Préservez le trajet original.

**HYPOTHÈSE géographique.** L'ouvrage peut se situer sur un petit affluent sans contredire le relief existant. Aucune tuile, dimension ou connexion native de ce lieu n'a été relevée. Le positionnement est à valider, pas une description d'une carte existante.

| Élément proposé | Fonction | Limite de production |
| --- | --- | --- |
| Accès C | Signalétique et technicien près du chemin original | Variante post-acceptation ; avant II, géométrie et progression originales |
| Route R | Boucle courte, vue sur ouvrage, embranchement facultatif et repères | Une route nouvelle ; chemin de retour gratuit |
| Donjon D | Ouvrage à deux salles reliées par une passerelle haute | Un intérieur ; trois commandes, trois observations, annexe basse |
| Raccourci R → C | Retour lisible après résolution | Sens unique acceptable car C → R reste libre |
| Laboratoire H | Rapport et récompense | Réutilisation d'un lieu vanilla, sans nouveau bâtiment |

Références à mesurer avant cartographie : route 102 pour rythme et chemins, route 114 pour relief et ouvrage, Grotte Granite pour lisibilité d'un petit intérieur. Comparer dimensions, obstacles, niveaux, collisions, PNJ et temps de parcours. Il s'agit de références proposées, conformément à `docs/EMERALD_EXTENDED_LEVEL_DESIGN.md:11`, pas de métriques déjà recueillies.

## Parcours et objectifs hors combat

`C ↔ R ↔ D`, puis `R → C` après sécurisation. D dispose d'une passerelle haute toujours praticable, indépendante de l'eau, des vannes, des saisons et de l'équipe.

| Étape | Action du joueur | État durable et indice disponible |
| --- | --- | --- |
| 1 — départ | Parler au technicien sur R | Localiser le drainage ; objectif du carnet sans solution |
| 2 — observations | Lire les trois repères, sur route puis passerelle | Masque d'observations ; textes appris seulement |
| 3 — drainage | Régler trois vannes depuis la passerelle | Animation et état d'eau ; accès à l'annexe basse |
| 4 — relevé | Examiner l'appareil dans l'annexe | `pilot_surveyed=true`, relevé conservé dans le carnet |
| 5 — rapport | Parler à Seko | Rapport + annotation unique + quête résolue, en une transaction |

Le technicien explique l'usage des commandes. Une habitante décrit le détour et oriente sans donner la combinaison. Seko donne le contexte et reçoit le rapport. Pas de dialogue intégral ni de série de cinématiques à produire avant validation du parcours.

## Énigme déterministe

**RECOMMANDATION.** Trois vannes binaires A, B et C. A contrôle l'arrivée extérieure ; B la dérivation claire ; C la sortie vers un réservoir de décharge. Les repères portent à la fois formes et lettres, pour éviter une énigme reposant uniquement sur les couleurs.

Les observations expliquent : fermer l'arrivée A, ouvrir la dérivation B, puis permettre la décharge C. La commande ne demande aucune vitesse d'exécution. Solution finale unique : `A=0, B=1, C=1`, soit masque `0b110` si A occupe le bit 0. Les trois observations doivent être enregistrées. État initial : toutes fermées (`0b000`).

Un bouton change une seule vanne. Toute mauvaise combinaison donne un retour visuel et un message neutre ; aucune perte d'objet, dommage ou combat forcé. Le joueur peut revenir à `000` depuis chaque combinaison. Quand `observations=111` et `vannes=110`, un drainage se termine et un verrou mécanique maintient le passage bas ouvert. Stocker ce verrou dans `pilot_puzzle`, séparément des trois bits de vannes. Les commandes ne referment plus le passage une fois verrouillé ; leur texte l'explique.

Le relevé n'est acquis qu'à l'inspection de l'appareil après drainage. Lire un panneau n'accorde pas le relevé. Charger pendant l'animation reprend depuis l'état engagé : avant drainage ou après verrouillage, jamais sur une tuile d'eau sans issue. On peut sortir avant ou après le puzzle par la passerelle haute. Aucune CS, espèce, capacité, heure, météo ou saison n'est requise.

## Dresseurs et difficulté

**FAIT — bible.** Référence représentative figée à l'acceptation, paliers stables, plafond 100 et aucune adaptation arbitraire des captures : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:54`.

**RECOMMANDATION à mesurer.** Pour le pilote, `R` est la médiane des trois plus hauts niveaux non-œuf de l'équipe à l'acceptation ; avec moins de trois membres, prendre tous les membres non-œufs. Pour deux valeurs, arrondir leur moyenne au supérieur. Les Pokémon K.O. comptent ; leur état ne baisse pas la référence. Une équipe sans membre utilisable doit être soignée ou complétée avant départ, sans engager la transition. Les boîtes ne sont pas scannées pour imposer leur équipe au joueur. Montrer le palier proposé avant acceptation ; les changements d'équipe ultérieurs ne le recalculent pas.

| Dresseur | Rôle et emplacement | Équipe candidate, révisable | Niveau proposé |
| --- | --- | --- | --- |
| T1, promeneur | Branche facultative de R ; initiation au circuit | Linéon, Hélédelle | `min(100, R+3)` |
| T2, technicien | Rencontre scénarisée sur la passerelle haute ; un combat de contrôle | Magnéton, Békipan | `min(100, R+4)` |
| T3, exploratrice | Annexe facultative de R, sans bloquer la sortie | Gravalanche, Rosélia | `min(100, R+5)` |

Ces candidats n'engagent pas les équipes de la campagne. Les sets doivent provenir du moteur Gen III et être contrôlés avant prototype : pas de distinction physique/spécial moderne, nouveau talent ou capacité postérieure. Préférer attaques de type et une synergie simple, pas de chaîne punitive ou d'objet consommable rare imposé. Aucun set complet n'est déclaré validé.

Pour R=60, les trois paliers sont 63, 64 et 65. Aux références très hautes, le plafond 100 prévaut ; ne pas prolonger artificiellement la courbe. Tester aussi faibles niveaux, un seul membre, six membres et équipe modifiée après acceptation. La pression des combats et les soins intermédiaires restent à mesurer.

T2 peut exiger une victoire pour poursuivre l'inspection, mais jamais pour quitter D. Une défaite renvoie vers l'ancre de soins validée de Clémenti ; observations et drainage déjà engagés restent acquis. Chaque victoire a une clé durable distincte du flag d'un dresseur vanilla. Les revanches et gains d'argent suivent une règle explicite ; pas de réinitialisation par sortie de carte ou changement d'acte.

## Récompense, carnet et persistance

**RECOMMANDATION.** Une annotation unique de carnet, « Relevé du passage », récompense le rapport. Elle contient les observations apprises et la reconnaissance de Seko. C'est une donnée sidecar `reward:0x0100`, pas un objet clé Gen III ni un Pokémon. Elle ne donne pas accès à une distribution officielle et ne remplace pas un badge. L'unicité désigne une remise unique, même si le dialogue peut être relu.

La source est `source:0x0100`, le rapport à Seko. La transaction engage simultanément prix, `pilot_reported`, quête résolue et historique. Si elle échoue, aucun de ces effets ne devient durable. Rejouer la même transaction ne double rien. Le prix reste identifiable si le laboratoire ou le PNJ change de variante plus tard.

| Automate `pilot_step` | Condition d'entrée | Reprise |
| --- | --- | --- |
| 0 | Mission non acceptée | Monde I ; invitation possible, aucune route Extended chargée |
| 1 | Mission acceptée | R et D ouverts ; objectif d'observation |
| 2 | Trois repères connus | Objectif de drainage ; aucune solution supplémentaire révélée |
| 3 | Drainage verrouillé | Annexe ouverte ; inspection restante |
| 4 | Relevé acquis | Rapport chez Seko ; raccourci disponible |
| 5 | Rapport engagé | Annotation visible, quête résolue ; prix non répétable |

L'étape n'est pas une seconde source de vérité : elle est recalculable depuis observations, verrou, relevé et rapport. Refuser un état contradictoire au chargement. Les clés proposées figurent dans [ID_ALLOCATION.md](ID_ALLOCATION.md). La transaction et les sorties sûres suivent [SAVE_MIGRATIONS.md](SAVE_MIGRATIONS.md) et [ACT_STATES_AND_WORLD_GRAPH.md](ACT_STATES_AND_WORLD_GRAPH.md).

Pas de rencontre sauvage nouvelle dans ce pilote. Le DexNav de R/D indique l'absence de table active sans inventer d'espèces ; les tables de la route 102 restent leur propre chantier de qualification EE-010. Aucun lieu de rencontre officiel n'est attribué à la nouvelle route pour rendre artificiellement une capture légale.

## Tests d'acceptation à exécuter

Tous les résultats ci-dessous sont **NOT MEASURED**. Les IDs servent au rapport futur ; ils ne représentent pas des tests déjà présents dans le dépôt.

| ID | Cas | Résultat exigé |
| --- | --- | --- |
| P-01 | Save avant Ligue, invitation indisponible | Même progression, cartes et arènes I ; aucun ID Extended chargé |
| P-02 | Victoire Ligue, événements postgame, invitation différée/refusée | Choix Latias/Latios et Passe Bateau préservés ; postgame libre ; monde I |
| P-03 | Acceptation répétée, annulation ou échec d'écriture | Une seule transition ; référence figée ; échec laisse la paire I complète |
| P-04 | Marche, portes, raccourci et Vol vers Clémenti | Accès Extended gardé ; chemin vanilla et retour toujours disponibles |
| P-05 | Huit combinaisons des vannes, observations partielles/complètes | Seul `110` après trois observations engage le drainage ; aucun état piégeant |
| P-06 | Sauvegarde/reprise à chaque étape et pendant animation | Ancien ou nouveau commit complet ; étape cohérente ; aucun prix anticipé |
| P-07 | Défaite à chacun des combats ; équipe sans CS ; zéro argent | Soins accessibles ; retour gratuit ; aucune observation perdue ou victoire inventée |
| P-08 | Équipes faibles/fortes, un à six membres, œufs, changement après départ | Paliers stables ≤100 ; pas de recalcul continu ; expérience Gen III |
| P-09 | Rapport répété, interruption de remise, sidecar incompatible | Une annotation ; récupération contrôlée ; aucune remise par absence de sidecar |
| P-10 | Carnet avant découverte, indices successifs, reprise | Aucun chapitre futur ni compteur révélateur ; texte FR correspondant aux faits connus |
| P-11 | Export depuis R/D, ouverture ROM FR originale, sauvegarde puis réimport | Copie 128 Kio en position vanilla sûre ; équipe/boîtes/objets/Panthéon/provenance conservés |
| P-12 | Slot corrompu, sidecar absent, coupure à chaque publication, rollback | Refus ou paire récupérée cohérente ; aucun mélange ou duplication |
| P-13 | 2D puis voxel, jour/nuit, saisons OFF/manuelles, tactile/manette sur Thor | Collisions identiques ; puzzle lisible ; aucun passage critique dépendant du temps réel |
| P-14 | Relecture distincte du plan puis parcours humain Thor | Références mesurées, cohérence Hoenn, rythme et plaisir explicitement évalués |

Pour P-11, consigner les versions et empreintes de build, ROM cible locale et PKHeX sans publier les fichiers privés. Vérifier les Pokémon réellement présents ; une analyse seule ne certifie ni échange matériel ni origine authentique. Le pilote sans nouvelle obtention ne dispense pas du contrôle bidirectionnel EE-021.

## Rapport de cette passe et portes

**STATUS / RESULT :** conception documentaire préparée ; pilote jouable non réalisé.

**CHANGES :** contrat de parcours, automate, énigme, trois combats candidats et récompense sans item natif. Aucun script, carte, dialogue complet ou asset créé.

**VERIFICATION :** quatre référentiels lus ; contrôles statiques des points d'accroche décrits dans les documents associés. P-01 à P-14 non exécutés ; aucune relecture par un agent distinct ni qualification Thor dans cette tâche déjà orchestrée.

**RISKS :** P1 pour absence de preuve sauvegarde/export, mapping d'IDs ou sortie sûre. P0 si perte, duplication interne ou provenance altérée. La faisabilité du secteur et les sets des dresseurs restent à qualifier. Un avis esthétique seul ne clôture pas ces portes.

**NEXT ACTION :** qualifier EE-001/002/021 et l'arbre moteur/outillage EE-013 ; mesurer les trois références vanilla ; prototyper seulement R/D et leur boucle de persistance. Faire ensuite la relecture distincte et le parcours Thor exigés par `docs/EMERALD_EXTENDED_LEVEL_DESIGN.md:30`. Ne pas lancer la campagne complète sur un simple build réussi.
