# Acte II — Chapitres 7 et 8

Texte original français, 3 décembre 2026. **STATUS : proposition narrative ; non intégrée.** Autorité : [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md). Continuité : [trame](ACT2_OUTLINE.md), [casting](CAST.md), [révélations](REVEALS.md), [chapitres 4–6](CHAPTERS_04_06.md). Entre ces deux chapitres se place [l'interlude](INTERLUDE_AURORE.md). Suite : [finale](FINALE_ETERNARA.md). Les [secondaires](SECONDARY_QUESTS.md) restent facultatives.

## Conventions de production

**PROPOSITION.** Horizon, Aster, Iris, les nouveaux lieux, PNJ et noms de maîtrise restent proposés. `{RIVAL}` désigne Flora ou Brice. Les répliques sont originales. Les états `a2.*` sont des noms logiques, sans allocation native ni preuve de persistance. Une entrée de carte ne remplace jamais une lecture, une discussion ou un essai.

Les mêmes règles que dans CHAPTERS_01_03 s'appliquent : refus réversible, preuves conservées, récompense unique, rendez-vous local après départ d'un PNJ, pas de secondaire requise. L'intégration doit garantir soins et sortie gratuite sans CS dans l'équipe. Les accompagnements proposés n'altèrent pas les itinéraires et services vanilla. Aucun nouveau ticket officiel, objet natif, niveau sauvage adapté ou récompense Pokémon n'est créé par ces textes.

## Chapitre 7 — Un ciel de référence

### Situation, enjeu et parcours

Le Centre Spatial veut vérifier ce qui sert de référence aux commandes communes. À Nénucrique, le transport de matériel d'observation s'est mêlé aux envois ordinaires. La première tâche consiste à rendre l'expédition possible et contrôlable, avant de chercher une réponse spectaculaire dans le ciel.

**Objectif principal.** Établir le rôle du fragment, préparer les trois comparaisons de l'interlude et obtenir M7. **Objectif hors combat.** Vérifier les autorisations de transport, conserver une copie indépendante et organiser le retour de l'expédition. **Personnages centraux.** Lévy, Tatia, Pierre, `{RIVAL}`, Iris, personnel spatial, Maëlle ; Timmy maintient le lien avec les champions.

Parcours : Nénucrique → manifeste et embarcadère en ordre libre → protocole à Algatia → observation après M6 → réponse d'Aster et maintien du gel → épreuve de Lévy et Tatia. Les préparatifs sont accessibles avec M5. Les conclusions scientifiques et M7 exigent M6 et le dossier météo. Tous les contrôles anticipés sont reconnus sans répétition.

### C7.1 — Ce qui doit revenir

**Déclencheur.** Parler à Maëlle à l'embarcadère proposé de Nénucrique avec M5. Elle dispose du schéma électrique transmis, mais ne connaît pas encore la nature de la référence.

**Maëlle :** « Nous pouvons préparer le transport pendant que l'Institut termine son dossier. Le matériel partira avec une liste. Les personnes aussi auront un retour. »

Choix : **« Examiner le manifeste » / « Vérifier le retour » / « Plus tard »**, puis accord. C7-M est découvert avec ses deux objectifs logistiques seulement.

**{RIVAL} :** « Je garde une copie ici et une au Centre. Si nous nous trompons dans le transfert, nous pourrons retrouver où. »

**État.** `a2.c7.done.briefing`. Aucune mention de Deoxys ou d'Île Aurore au carnet à ce stade. Une ancienne visite d'Algatia par Vol n'acquiert aucun contrôle de transport.

### C7.2A — Deux signatures et une caisse

**Déclencheur.** Au bureau du quai, lire avec la responsable le manifeste de l'expédition et l'autorisation du Centre Spatial. Le joueur ne fouille aucune cargaison privée.

**Responsable :** « La caisse contient des instruments de lecture. Le fragment reste au laboratoire. Il n'y a aucune raison de le promener avec nous. »

Le joueur compare **destination / contenu déclaré / personne autorisée à réceptionner**. Une caisse de concours utilise le même quai, mais n'appartient pas à ce lot ; son éventuelle réorientation relève de C7Q2.

**Narration :** « Le manifeste et l'autorisation concordent. Les instruments seront reçus par le personnel désigné du Centre Spatial. Une copie reste au bureau du quai. »

**{RIVAL} :** « Je peux comparer les deux copies. Je veux aussi poursuivre mes propres combats. On peut apprendre à défendre un résultat et une équipe. »

**État.** `a2.c7.known.transport_manifest`, `a2.c7.known.reception_authority`, `a2.c7.done.local_copy`. Aucun permis sportif, événement Nintendo ou droit d'accès à Aurore ne découle du manifeste.

### C7.2B — La liaison qu'on garde ouverte

**Déclencheur.** Inspecter avec Maëlle le point de départ, le point de retour et le poste de messages. La traversée accompagnée vers Algatia conserve le trajet vanilla comme référence ; ses aménagements restent à qualifier.

**Maëlle :** « Nous n'attendrons pas qu'une nuit claire nous donne le droit de rentrer. Le retour est prévu avant l'observation. »

Timmy apporte les coordonnées narratives du relais des champions, sans numéros techniques ni donnée personnelle.

**Timmy :** « Je continue ma qualification. Entre deux étapes, je peux faire suivre les relevés. Dites-moi surtout ce qui doit être confirmé, pas seulement envoyé. »

Le joueur indique sur une fiche qui reçoit **le départ**, **une demande d'interruption**, **le retour**. Maëlle contrôle les trois correspondances. Un mauvais destinataire est corrigé avant validation.

**État.** `a2.c7.done.link_checks={departure,return,messages}`, puis `a2.c7.done.return_plan`. La liaison n'exige ni marée ni horaire réel. Les moyens d'Arthur peuvent être employés sous contrôle de Maëlle ; il ne possède ni route exclusive ni clé de l'interlude.

### C7.3 — Garder un témoin indépendant

**Déclencheur.** Deux préparatifs complets. Au Centre Spatial, Pierre reçoit les instruments. Sans M6, seule la préparation se joue ; la synthèse attend le dossier météo.

**Pierre :** « Nous avons le matériel et une copie de ce qui a été autorisé. Il nous faut maintenant un témoin qui ne suive pas la référence étudiée. »

**Lévy :** « Deux appareils peuvent être d'accord parce qu'ils se regardent. »

**Tatia :** « Gardons-en un qui mesure depuis sa propre fiche. Nous verrons ensuite ce que cet accord vaut. »

Le joueur vérifie trois engagements : **instrument indépendant / conditions de mesure conservées / copie hors de la validation Horizon**. Le personnel les confirme. Iris fournit une référence de laboratoire qu'elle est autorisée à communiquer ; l'équipe retrouve l'original, au lieu de prendre sa parole pour preuve.

**État.** `a2.c7.done.observation_protocol`, `a2.c7.known.lab_reference_checked`. Si M6 manque : **« Les contrôles sont prêts. Revenez avec la comparaison de l'Institut ; nous ne recommencerons pas les préparatifs. »** La fiche reste au carnet comme préparation, sans conclusion sur le fragment.

### C7.4 — Une référence qui bouge

**Déclencheur.** M6, rapport météo et protocole complet. L'observation utilise les données déjà conservées et un essai isolé de lecture, sans relancer le réseau gelé.

Le joueur examine **l'inventaire du laboratoire**, **le schéma de raccordement**, **les deux séries indépendantes**. Le fragment apparaît dans une enceinte de conservation ordinaire. Aucun effet ne le transforme en source de pouvoir magique.

**Narration :** « Le dossier décrit un fragment d'origine extraterrestre étudié au Centre Spatial. Le schéma Horizon utilise sa réponse comme référence commune. Les mesures indépendantes montrent que cette réponse varie. »

**Pierre :** « C'est la référence que nous cherchions. Ce morceau n'est pas une nouvelle menace qui arrive sur Hoenn. C'est l'usage que l'on en fait ici qui nous occupe. »

Choix : **« Le signal provoque-t-il les anomalies ? » / « Peut-on choisir une autre référence ? » / « Que comparer ensuite ? »**

- **Pierre, anomalies :** « Le fragment ne commande pas les sites à lui seul. Les dispositifs essaient de leur imposer sa réponse. Nous avons montré l'amplification de ce couplage. »
- **Personnel, autre référence :** « Remplacer une courbe par une autre ne démontre pas qu'on respecte les marges locales. Il faut comprendre ce que les anciens comparaient. »
- **Iris, comparaison :** « Site Météore, Pilier Céleste et un dossier d'observation conservé ici. Chaque source doit garder ses conditions de lecture. »

**État.** `a2.c7.known.fragment_inventory`, `a2.c7.known.reference_wiring`, `a2.c7.known.variable_series`. Le fragment n'est ni nommé Deoxys, ni décrit comme une partie de son corps. Aucune seconde météorite ne menace la région. La preuve de la variabilité intrinsèque et le protocole d'arrêt attendent les trois comparaisons de l'interlude.

### C7.5 — La démonstration refusée

**Déclencheur.** Trois lectures effectuées. Une réunion du Centre Spatial relie les scientifiques à Marc. Aster vient défendre sa demande de reprise ; aucun affrontement physique ni combat imposé ici.

**Aster :** « Vous avez mesuré une variation. Je propose d'ajuster la commande, pas de nier votre mesure. La démonstration du circuit devait prouver que nous pouvions agir ensemble. »

**{RIVAL} :** « Votre courbe ne montre pas ce que chaque site doit céder pour la suivre. Les feuilles locales, elles, le montrent. »

**Aster :** « Combien d'incertitude accepterez-vous la prochaine fois ? Le choix doit se faire avant la catastrophe. »

**Marc :** « Les essais restent gelés. Pas de démonstration sans protocole d'arrêt vérifié. Les responsables locaux recevront les mêmes pièces que nous. »

Choix du joueur : **« Présenter les séries » / « Montrer les conditions de mesure »**. Les deux conduisent au même refus de reprise, appuyé sur le dossier complet. La compétition n'est pas un vote pour ou contre Horizon.

**Iris :** « Nous allons vérifier le protocole ailleurs. Les observations resteront accessibles à ceux qui les ont prises. »

**État.** `a2.c7.known.circuit_demonstration`, `a2.c7.done.marc_refusal`, `a2.c7.done.synthesis`. Le partenariat et le projet public sont connus. Le lieu du relais réellement installé n'est pas encore prouvé. Aucun contournement technique n'est révélé avant la finale.

### C7.6 — Maîtrise : Vigilance

**Déclencheur.** M6, synthèse et protocole ; épreuve revue de Lévy et Tatia. Leur combat conserve le cadre des combats Duo Gen III. Une seule victoire de cette arène remet un seul badge M7.

**Lévy, avant :** « Nous pouvons regarder le même mouvement et préparer des réponses différentes. »

**Tatia, avant :** « Fais-les tenir ensemble sans cesser de regarder. »

**Après défaite du joueur, Tatia :** « Nos places n'ont pas changé. Tu peux revenir avec un autre plan. »

**Après victoire, Lévy :** « Tu as gardé plus d'un point de vue. » **Tatia :** « Voici le badge de maîtrise Vigilance. »

La remise unique engage `a2.m7`, `a2.c7.done.report`, le dossier d'observation et la clôture de C7-M. Le personnel ouvre ensuite la synthèse documentaire de l'interlude. Aucun Ticket Aurore, Pokémon ou neuvième étape sportive n'est remis ici.

### Carnet principal C7-M — « Un ciel de référence »

| Déclencheur | Objectif affiché | Indice acquis | État affiché |
| --- | --- | --- | --- |
| Briefing avec M5 | « Contrôler le manifeste et la liaison de retour. » | « Maëlle prépare une expédition accompagnée. » | « En cours — préparatifs » |
| Un lot complet | « Compléter l'autre contrôle logistique. » | « Une copie restera au point de départ. » | « En cours — liaison » |
| Deux lots complets | « Préparer l'observation indépendante au Centre Spatial. » | « Le fragment reste au laboratoire. » | « En cours — protocole » |
| Préparation sans M6 | « Revenir avec le dossier météo après l'épreuve d'Alizée. » | « Les préparatifs sont conservés. » | « En cours — comparaison attendue » |
| M6 et protocole | « Examiner l'inventaire, le raccordement et les séries. » | « Le Centre peut comparer les données sans relancer le réseau. » | « En cours — référence » |
| Trois lectures | « Présenter les résultats aux responsables. » | « Horizon utilise la réponse variable du fragment. » | « À rendre — réunion » |
| Refus de reprise | « Relever l'épreuve de Lévy et Tatia. » | « Marc maintient le gel de la démonstration. » | « En cours — maîtrise » |
| M7 remise | « Préparer les comparaisons proposées par Pierre. » | « Le dossier d'observation est prêt. » | « Terminé — référence identifiée » |

### Secondaires et annexes du chapitre 7

#### C7Q1 — La lunette du quai

**Déclenchement naturel.** Une observatrice à Nénucrique demande de vérifier le repère terrestre de sa lunette. **Observatrice :** « Je regardais toujours la même pointe. Le banc a bougé, pas la pointe. »

Inspecter le pied, la marque du banc et le rocher repère. Le personnel replace le banc ; le joueur lit le résultat d'un contrôle terrestre. Ciel clair et nuit ne sont pas requis. **Clôture :** « Demain, quelqu'un d'autre saura où poser le regard. »

**États.** `checks={foot,bench,rock}`, `bench_repositioned`, `control_read`. **Récompense :** croquis « Le bon point de vue ». L'instrument n'est pas requis pour les séries du laboratoire.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Vérifier les trois repères de la lunette. » | « Le banc ne correspond plus à sa marque. » | « En cours » |
| « Lire le contrôle après le déplacement du banc. » | « Le rocher est un repère visible de jour. » | « À conclure » |
| « La lunette possède de nouveau un repère expliqué. » | « Le contrôle ne dépend pas du ciel. » | « Terminé » |

#### C7Q2 — Une caisse pour le concours

**Déclenchement naturel.** Au quai, une employée montre un envoi destiné au personnel des concours. **Employée :** « Le panneau du dépôt a été déplacé. Cette caisse attend devant la mauvaise porte. »

Confirmer le destinataire au comptoir public, vérifier le bon de réception, puis transmettre l'indication au manutentionnaire. Il déplace lui-même la caisse. Un personnage de concours peut saluer le geste, sans nom ni caméo imposé. **Clôture :** « Les préparatifs reprendront par la bonne entrée. »

**États.** `recipient_confirmed`, `receipt_checked`, `redirected_by_staff`. **Récompense :** remerciement et annotation « La bonne entrée ». Aucun Ruban, score, accès, règlement ou installation de concours ne change.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Confirmer le dépôt auprès du destinataire. » | « La caisse n'appartient pas à l'expédition scientifique. » | « En cours » |
| « Indiquer le dépôt vérifié au manutentionnaire. » | « Le comptoir a confirmé le bon de réception. » | « À rendre » |
| « La caisse a été remise au bon dépôt. » | « Le concours conserve son fonctionnement. » | « Terminé » |

#### C7Q3 — Les relevés du navigateur

**Déclenchement naturel.** À Algatia, un navigateur demande de comparer deux descriptions du même retour. **Navigateur :** « J'ai noté un feu. Ma collègue décrit la côte. Je voudrais une fiche utilisable par tous les temps. »

Lire les deux relevés, observer deux amers terrestres depuis le quai, puis ajouter leurs noms à la fiche. Les indications nocturnes restent comme complément ; aucune traversée de nuit n'est demandée. **Clôture :** « Le feu nous aide. Il ne sera plus notre seule phrase. »

**États.** `logs={light,shore}`, `landmarks_checked`, `route_note_signed`. **Récompense :** fiche de retour consultable. La liaison principale reste disponible sans cette demande.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Comparer les descriptions et les amers depuis le quai. » | « Les deux relevés décrivent le même retour. » | « En cours » |
| « Faire valider la fiche complétée par le navigateur. » | « Deux repères terrestres complètent le feu. » | « À rendre » |
| « La fiche décrit le retour sans imposer la nuit. » | « Les sources restent séparées et signées. » | « Terminé » |

### Sortie et reprise du chapitre 7

`C7_LOGISTICS = briefing && transport_manifest && reception_authority && local_copy && link_checks_complete && return_plan && observation_protocol && lab_reference_checked`. `C7_READY = a2.m6 && a2.c6.done.report && C7_LOGISTICS && fragment_inventory && reference_wiring && variable_series && circuit_demonstration && marc_refusal && synthesis`. M7 exige la victoire de maîtrise et cette garde. M5 suffit aux préparatifs ; aucune conclusion n'est accordée avant M6. La synthèse après M7 renvoie à [INTERLUDE_AURORE.md](INTERLUDE_AURORE.md), sans exiger la visite d'Aurore.

## Chapitre 8 — La dernière mesure

### Situation, enjeu et parcours

L'interlude a fourni un protocole, pas encore son lieu d'application central. Juan propose l'étude d'une réserve de dissipation dans une annexe d'entretien d'Atalanopolis. Les navigateurs reconnaissent les chenaux 124–134 par secteurs, en conservant les étapes et les liaisons existantes. On ne crée pas une mer traversable en ligne droite pour servir le récit.

**Objectif principal.** Tester la désynchronisation sur une station isolée, identifier le relais d'Éternara et obtenir M8. **Objectif hors combat.** Vérifier les issues du sanctuaire, ouvrir sa réserve et protéger les retours des équipes maritimes. **Personnages centraux.** Juan, Pierre, Iris, Timmy, Maëlle, Seko et Marc à distance ; `{RIVAL}` transmet le protocole aux équipes.

Parcours : briefing à Atalanopolis → reconnaissance côtière et dossier d'entretien en ordre libre → réserve et station test → rapprochement du registre et du câblage → alerte reçue à Éternara → épreuve de Juan. Le sanctuaire proposé ne remplace ni la Grotte Origine ni les scènes Groudon/Kyogre. Aucun légendaire ne doit être réveillé, déplacé ou capturé.

### C8.1 — Ce que l'on peut laisser sortir

**Déclencheur.** Parler à Juan avec M7 et `a2.i.done.protocol`, obtenu par l'interlude commun. Aucune condition de visite ou capture à Aurore.

**Juan :** « Votre protocole laisse à chaque site le temps de retrouver sa marge. Il faut encore un endroit capable de recevoir ce qui se libère. »

**Pierre :** « Le sanctuaire était une issue. Nous cherchons sa capacité réelle, pas un centre ancien qui expliquerait tout. »

Choix : **« Examiner les issues » / « Lire le dossier » / « Plus tard »**, puis accord pour découvrir C8-M. Juan autorise l'inspection d'entretien, sans ouvrir de salle de l'Acte I déjà refermée par son histoire.

**État.** `a2.c8.done.briefing`. Les liaisons accompagnées aux points d'étude sont gratuites et réversibles ; l'entrée de l'annexe ne dépend pas d'une CS détenue dans l'équipe. Leur insertion cartographique reste à qualifier.

### C8.2A — Les retours de la mer

**Déclencheur.** Au rendez-vous de Maëlle, examiner les fiches des secteurs nord et sud. Les observations proches des chenaux 124–126 et celles des chenaux 128–134 se font par étapes depuis leurs escales existantes, avec retours indiqués avant chaque départ. Les secteurs intermédiaires conservent leurs connexions vanilla.

**Maëlle :** « Le courant peut aider à partir et compliquer le retour. Pour les équipes, j'ai prévu les deux séparément. »

Le joueur vérifie **l'accès de l'annexe**, **une sortie de réserve**, **le poste de retour maritime**. Le contrôle de chaque secteur est consultable sur place ; les navettes proposées évitent une boucle forcée par les courants. Ni Plongée ni la résolution d'une énigme des Regis n'est ajoutée à la garde narrative.

Timmy présente une voie de retour reconnue avec les navigateurs.

**Timmy :** « Je prends le poste de messages, si Maëlle valide ce trajet. Je peux recevoir les confirmations sans vous demander de revenir jusqu'à moi. »

**Maëlle :** « Le trajet est validé. Tu gardes aussi la consigne d'interruption. Un relais a le droit de signaler qu'il manque une réponse. »

**État.** `a2.c8.done.sea_checks={entry,outlet,return}`, `a2.c8.done.sea_return_verified`. Les abris complémentaires de C8Q1 ne sont pas requis. Les points vanilla de passage et de pêche restent ouverts selon leurs règles.

### C8.2B — Le registre de la réserve

**Déclencheur.** Avec le gardien de l'annexe, lire le plan ancien commenté et le registre moderne de maintenance. L'ordre par rapport à C8.2A est libre.

**Gardien :** « Le premier décrit ce qu'on entretenait. Le second dit ce qui a été ajouté. Ne donnons pas au premier les mots du second. »

**Narration, plan ancien :** « Plusieurs conduits aboutissent à une réserve ouverte sur des issues distinctes. Les annotations d'entretien préservent ces ouvertures. »

**Narration, registre moderne :** « Une station test peut être isolée du reste des commandes. Un renvoi mentionne une installation pour le circuit de la Ligue, avec un numéro de liaison. Le lieu complet n'est pas renseigné sur cette page. »

Choix : **« Copier les limites » / « Suivre le renvoi »**. Les deux lectures sont nécessaires. Le renvoi donne rendez-vous au tableau de câblage de l'annexe ; il ne suffit pas encore à conclure Éternara.

**État.** `a2.c8.known.reserve_plan`, `a2.c8.known.test_isolation`, `a2.c8.known.maintenance_reference`. La copie facultative de Juan en C8Q2 est une version de lecture destinée aux habitants, distincte de ces pièces principales.

### C8.3 — La station seule

**Déclencheur.** Reconnaissance maritime et dossier complets. Le personnel prépare la réserve selon le protocole de l'interlude. L'essai porte sur une station déjà isolable et un dispositif de test local ; il ne remet pas en marche le réseau régional gelé.

**Iris :** « Nous avons trois confirmations à garder : la réserve disponible, la commande locale isolée et les postes prévenus. Si l'une manque, nous ne lançons pas l'essai. »

Le joueur examine les fiches **réserve / isolement / postes**, puis choisit **« Vérifier les accords » / « Confirmer le test » / « Plus tard »**. « Confirmer » sans une fiche reçoit le nom de celle qui manque ; aucune décharge n'est engagée.

Le personnel libère les issues d'entretien autorisées et maintient un retour avant l'essai. Une ellipse montre la station quittant progressivement le réglage commun. Le joueur lit le contrôle de réserve et le retour du poste indépendant.

**Narration :** « La station retrouve sa marge locale. La réserve reçoit la dissipation dans les limites du test. Le poste indépendant ne signale pas de report au-delà du contrôle prévu. »

**Pierre :** « Le protocole est praticable ici. Ce n'est pas une garantie sans limite pour tout Hoenn. Nous transmettrons aussi les conditions où l'essai doit s'arrêter. »

**État.** `a2.c8.done.test_checks={reserve,isolation,posts}`, `a2.c8.done.reserve_open`, `a2.c8.done.test_run`, puis `a2.c8.known.test_results={reserve,independent}`. `a2.c8.done.test_verified` exige les deux résultats lus. Le sanctuaire est opérationnel ; la crise régionale n'est pas résolue.

### C8.4 — Une destination écrite deux fois

**Déclencheur.** Test vérifié. Au tableau d'entretien, comparer le numéro de liaison du registre à deux pièces autorisées : le plan de câblage actuel et l'accusé d'installation.

**Narration, plan :** « La liaison du registre rejoint un relais moderne. Destination : Éternara, service du circuit de la Ligue. »

**Narration, accusé :** « Montage réceptionné pour une démonstration de coordination Horizon. Le numéro de liaison correspond au plan et au registre de maintenance. »

**Juan :** « Ce n'est plus seulement un projet présenté en réunion. Deux pièces identifient la même installation. »

Choix : **« Prévenir Marc maintenant » / « Relire les pièces »**. La première transmission fait partie de la scène, avant toute invitation à l'arène. Relire ne retarde pas une alerte en temps réel ; l'histoire attend la clôture de la conversation.

**Seko :** « Je joins le protocole complet et les limites du test. Les responsables doivent pouvoir agir sans attendre notre arrivée. »

**État.** `a2.c8.known.eternara_wiring`, `a2.c8.known.installation_receipt`, `a2.c8.done.alert_sent`. Le relais est un ajout moderne. Ni les huit badges, ni les huit arènes, ni le Panthéon ne l'alimentent. Les badges du joueur n'ont jamais assemblé une arme pour Aster.

### C8.5 — Les réponses avant le badge

**Déclencheur.** Alerte envoyée. Marc confirme la réception des deux pièces et du protocole. `{RIVAL}` a déjà transmis les copies aux équipes désignées ; aucune course de courrier supplémentaire.

**Marc :** « La démonstration est interdite. Le relais identifié est isolé. Nous maintenons les soins et les voies de sortie pendant le contrôle des autres accès. »

**{RIVAL} :** « Les équipes ont les mêmes étapes, et leurs limites locales. Je comparerai leurs réponses quand l'arrêt commencera. »

**Iris :** « Les techniciens connaissent mon rôle : transmettre la séquence et recevoir leur accord. Je ne peux pas décider pour chaque poste. »

**Juan :** « Tu n'as pas à garder tout le monde immobile jusqu'à ton dernier badge. Ils travaillent déjà. Nous pouvons finir ton épreuve pendant qu'ils protègent le circuit. »

**État.** `a2.c8.done.marc_ack`, `a2.c8.done.relay_isolated`, `a2.c8.done.protocol_distributed`, `a2.c8.done.synthesis`. L'isolement traite le trajet identifié. L'étendue exacte des anciens accès techniques reste inconnue ; aucun personnage ne promet un contrôle absolu ou ne révèle le bypass avant sa découverte.

### C8.6 — Maîtrise : Mesure

**Déclencheur.** M7, protocole, test, preuves et accusé de Marc. Juan conserve son arène ; épreuve et équipe revues à spécifier ailleurs.

**Avant combat :** « Il reste une distance entre savoir agir et choisir le geste juste. Je t'attends sur ce terrain. »

**Après défaite du joueur :** « La réserve tient. Les équipes poursuivent leur travail. Tu peux reprendre notre épreuve sans recommencer le leur. »

**Après victoire :** « Tu as reconnu ce qui suffisait, et ce qui demandait encore une vérification. Voici le badge de maîtrise Mesure. »

Remise unique : `a2.m8`, `a2.c8.done.report`, copie du dossier de destination et clôture de C8-M. Les huit maîtrises ouvrent la seconde Ligue sur le plan sportif, sans effet CS ni obéissance. Aucune neuvième maîtrise n'est annoncée.

**Juan, sortie :** « Je ne te promets pas une mer immobile. Nous avons désormais de quoi répondre quand elle change. »

**Timmy :** « Je finis mon propre parcours. Nous nous retrouverons à Éternara comme participants. Le poste de retour restera tenu par la relève. »

### Carnet principal C8-M — « La dernière mesure »

| Déclencheur | Objectif affiché | Indice acquis | État affiché |
| --- | --- | --- | --- |
| Briefing accepté | « Vérifier les issues et consulter le dossier de réserve. » | « Le sanctuaire est une issue du réseau. » | « En cours — reconnaissance » |
| Un lot complet | « Compléter l'autre partie de l'inspection. » | « Le protocole exige une réserve disponible et un retour sûr. » | « En cours — préparation » |
| Deux lots complets | « Contrôler les trois accords avant le test. » | « La station test peut être isolée. » | « En cours — accords » |
| Test effectué | « Lire les deux résultats avec Pierre. » | « L'essai porte sur une station, sans reprendre les essais régionaux. » | « En cours — contrôle » |
| Test vérifié | « Comparer le renvoi du registre aux pièces de liaison. » | « La réserve accepte le test dans les limites prévues. » | « En cours — destination » |
| Destination prouvée | « Transmettre les pièces et recevoir la réponse de Marc. » | « Le relais moderne est installé à Éternara. » | « À conclure — alerte » |
| Accusé reçu | « Relever l'épreuve de Juan. » | « La démonstration est interdite et le relais identifié est isolé. » | « En cours — maîtrise » |
| M8 remise | « Rejoindre la seconde Ligue à Éternara. » | « Les équipes disposent du protocole ; les huit maîtrises sont réunies. » | « Terminé — moyens prêts » |

### Secondaires et annexes du chapitre 8

#### C8Q1 — Les amarres hautes

**Déclenchement naturel.** Une gardienne d'escale des chenaux demande de vérifier les panneaux de deux abris secondaires. **Gardienne :** « Le refuge existe encore. L'indication donne une amarre qui n'est plus utilisée. »

Depuis les quais sûrs, comparer deux panneaux à leurs fiches d'entretien, puis faire confirmer la correction par les gardiens. Aucun déplacement dans les courants imposé ; la liaison locale propose le retour. **Clôture :** « Nous accueillerons les mêmes gens au bon endroit. »

**États.** `shelters={east,west}`, `keepers_confirmed`, `signs_updated`. **Récompense :** page « Des amarres lisibles ». Les retours principaux de C8.2A étaient déjà assurés.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Comparer les panneaux des deux abris secondaires. » | « Une ancienne amarre n'est plus utilisée. » | « En cours » |
| « Faire valider les indications par les gardiens. » | « Les abris restent ouverts ; leurs accès ont changé. » | « À rendre » |
| « Les panneaux donnent les amarres actuelles. » | « Les gardiens ont confirmé les corrections. » | « Terminé » |

#### C8Q2 — La copie de Juan

**Déclenchement naturel.** Après C8.2B, Juan montre deux versions d'un texte d'entretien destiné aux visiteurs. **Juan :** « L'une dit de garder une issue. L'autre a oublié de dire laquelle. Nous devrions corriger la copie avant de la prêter. »

Comparer les versions avec le gardien, relever l'omission puis relire la version corrigée à Juan. Le plan principal et les limites du test sont déjà accessibles sans cette quête. **Clôture :** « Un mot ajouté peut rendre une consigne à ceux qui doivent l'utiliser. »

**États.** `versions_compared`, `omission_confirmed`, `copy_reviewed`. **Récompense :** copie annotée de lecture, sans objet clé officiel ni traduction absolue d'une civilisation.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Comparer les deux textes avec le gardien. » | « La copie courte omet le nom d'une issue. » | « En cours » |
| « Relire la correction à Juan. » | « La version de travail conserve la précision. » | « À rendre » |
| « Le texte de visite ne masque plus l'issue à garder. » | « Les deux versions restent consultables. » | « Terminé » |

#### C8Q3 — Un message pour la rive

**Déclenchement naturel.** Une ouvrière en escale veut prévenir un proche que son trajet de retour a changé. **Ouvrière :** « Il m'attendra au mauvais quai. Je voudrais qu'il sache où je rentrerai. »

Confirmer avec elle le quai qu'elle veut communiquer, porter la note au poste public, puis recueillir l'accusé du proche par ce poste. Une ellipse de liaison suffit ; aucune traversée dangereuse ou attente réelle. **Clôture :** « Il a répondu. Je peux finir ici sans le laisser chercher sur la côte. »

**États.** `message_confirmed`, `post_informed`, `reply_received`, puis rapport. **Récompense :** annotation « Une rive prévenue ». Ce message ne porte aucune preuve centrale réservée au joueur.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Confirmer puis transmettre le quai de retour au poste. » | « Le proche attend à l'ancien quai. » | « En cours » |
| « Rapporter l'accusé à l'ouvrière. » | « Le proche a reçu le lieu choisi. » | « À rendre » |
| « Les deux rives connaissent le même rendez-vous. » | « L'ouvrière a reçu la réponse. » | « Terminé » |

### Sortie et reprise du chapitre 8

`C8_READY = a2.m7 && a2.i.done.protocol && briefing && sea_return_verified && reserve_plan && test_isolation && maintenance_reference && reserve_open && test_checks_complete && test_verified && eternara_wiring && installation_receipt && alert_sent && marc_ack && relay_isolated && protocol_distributed && synthesis`. Les ensembles doivent être complets ; M8 exige la victoire contre Juan. Aucun état Aurore ou Deoxys n'entre dans cette garde. L'alerte, la réserve et la distribution du protocole persistent après défaite à l'arène.

## Vérification d'auteur et reprise

**FAIT documentaire.** Les fonctions des chapitres suivent R7 et R9 ; R8 est traitée dans l'interlude. Le dossier final ne révèle le contournement qu'à R10. Les services de transport, concours, arènes et événements vanilla gardent leurs propres états.

**HYPOTHÈSES.** Géographie des escales et du sanctuaire, séquençage cartographique, circuits d'accompagnement, représentation du protocole et persistance : non qualifiés. **RECOMMANDATION.** Reprendre à [Éternara](FINALE_ETERNARA.md) avec les huit maîtrises et les preuves conservées, sans attribuer au joueur la fin de la crise avant son exécution.
