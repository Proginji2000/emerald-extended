# Acte II — Chapitres 1 à 3

Texte original français, 3 décembre 2026. **STATUS : rédaction proposée ; non intégrée et non testée en jeu.** La [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md) prime. Lire la continuité et la fin unique dans [ACT2_OUTLINE.md](ACT2_OUTLINE.md).

## Conventions de rédaction et de reprise

Les répliques ci-dessous sont du texte nouveau destiné au jeu. Les indications « Déclencheur », « État », « Beat » et « Reprise » sont réservées à la production. Elles ne s'affichent pas au joueur. Les boîtes de dialogue, limites de caractères et retours de ligne restent à adapter au moteur FR. `{JOUEUR}` et `{RIVAL}` sont des variables narratives proposées, pas une syntaxe de script déjà prise en charge. `{RIVAL}` désigne Flora ou Brice selon le personnage choisi ; aucun changement de personnalité n'est imposé par ce choix.

**HYPOTHÈSE de scénario.** Horizon, Aster et Iris sont des noms proposés. Iris travaille comme observatrice de terrain pour Horizon. Elle ne connaît pas tout le projet. Aster dirige le programme expérimental et constitue la proposition d'antagoniste. Tous les autres noms nouveaux de PNJ sont proposés. Les nouvelles annexes sont des besoins narratifs à qualifier géographiquement.

### Contrat des états proposés

Les noms `a2.*` sont des **flags logiques proposés**, sans allocation numérique ni modification de données. Le writer d'intégration choisira leur représentation après audit. Les ensembles de preuves servent de sources de vérité ; un résumé de chapitre se dérive de ces ensembles. Un simple passage sur une carte n'accorde jamais un témoignage, une lecture ou une victoire.

| Symbole de conception | Définition / acquisition réelle |
| --- | --- |
| `P_ACCEPTED`, `P_REPORTED` | Alias en lecture de `accepted` et `reported` du pack pilote V2. Aucun nouveau flag pilote, aucun changement des adresses existantes |
| `K_PILOT` | Relevé du pilote effectivement remis ; découle de `P_REPORTED`, pas d'une nouvelle inspection |
| `a2.cN.known.*` | Preuve lue, témoignage recueilli ou résultat personnellement constaté au chapitre N |
| `a2.cN.done.*` | Action durable effectuée ; ne se déduit pas de l'heure, de la météo ou d'une entrée de carte |
| `a2.m1` à `a2.m8` | Victoires et remises distinctes des badges vanilla ; noms symboliques seulement |
| `a2.s.CNQX.status` | `absent`, `active`, `ready`, `done` ; découverte par interaction, jamais liste visible de quêtes inconnues |
| `a2.s.CNQX.rewarded` | Reconnaissance documentaire remise une seule fois ; état terminal commun avec `done` |

**Règles communes.** Les observations et actions validées survivent à la défaite et à la sortie de carte. Un combat perdu n'accorde pas de victoire ; ses dialogues sont rejouables. Un abandon de conversation conserve l'étape précédente. Rapport, badge et récompense doivent être engagés ensemble pour la remise concernée, puis rester relisibles sans doublon. Ce sont des exigences narratives ; l'atomicité et le support sidecar ne sont pas déclarés implémentés. Les répliques de reprise rappellent seulement l'action restante.

Les secondaires peuvent être découvertes et terminées après le chapitre. Aucun échec définitif, heure limite, paiement ou objet consommable requis. Les conclusions principales ne dépendent d'aucune secondaire. Les accès nouveaux exigent leur autorisation ; Vol, Téléport ou Surf n'accordent aucun état d'enquête. La sortie et les soins restent accessibles avec une équipe sans CS et sans argent, via les liaisons locales à qualifier. Les trajets vanilla ne sont pas barrés pour forcer un détour Extended.

**Disponibilité des auteurs de demandes.** Un PNJ itinérant propose un rendez-vous confirmé depuis le carnet ; une ellipse le replace au point local, sans délai réel ni double présence. Cette solution reste à qualifier. À défaut, maintenir sa variante locale de rendez-vous jusqu'à remise. Les demandes d'Odile et de Timmy restent attribuées à leur auteur ; une lettre peut découvrir une demande, jamais la terminer à sa place. Aucun changement de chapitre ne retire un objectif secondaire accepté.

## Chapitre 1 — La même eau

### Situation, enjeu et parcours

Le relevé du pilote a été remis à Seko. L'annotation « Relevé du passage » existe déjà. On ne rejoue ni l'acceptation, ni les vannes, ni l'inspection, ni la récompense du pilote. Le départ de ce chapitre est une nouvelle conversation après la clôture du rapport, pas un remplacement de cette scène.

**Objectif principal.** Aider deux riverains, comparer leurs relevés, puis obtenir M1 auprès de Norman. **Objectif hors combat.** Préparer une livraison dont le retour reste sûr même si l'eau remonte. **Personnages centraux.** Seko, Norman, Timmy, `{RIVAL}`, Iris, Odile et Léonie, une livreuse proposée.

Parcours proposé : laboratoire → Clémenti-Ville → deux observations, dans l'ordre choisi → itinéraire de livraison → synthèse avec Norman → arène → lettre côtière. Un embranchement entre les routes 102–104 accueille les repères sans créer une liaison géographique supposée acquise. La validation du plan de carte doit précéder les scripts.

### C1.1 — Ce qu'un relevé ne dit pas

**Déclencheur.** Parler à Seko avec `P_REPORTED` et sans `a2.c1.done.briefing`.

**Beat.** Donner une suite humaine à la mission. Reconnaître la preuve déjà rapportée, sans faire d'un sigle une accusation.

Seko garde ouvert le carnet du joueur. À côté du relevé, deux feuilles sont posées, encore vierges.

**Seko :** « Ton relevé montre une chose : cet appareil est récent. Il ne dit pas encore pourquoi on l'a installé. »

**Seko :** « Norman m'a écrit. Des habitants près de Clémenti décrivent des mouvements d'eau très brefs. Je voudrais comparer leurs observations aux tiennes. »

Choix : **« Que sait Norman ? » / « Où commencer ? » / « Plus tard. »** Les deux premières réponses sont consultables dans n'importe quel ordre. « Plus tard » quitte la scène et ne change aucun accès vanilla.

- À « Que sait Norman ? » : « Deux endroits ont bougé presque en même temps. C'est tout. Il a besoin de quelqu'un qui pose des questions avant de tirer une conclusion. »
- À « Où commencer ? » : « Passe le voir à Clémenti. Tu gardes ton premier titre. Cette enquête n'est pas une nouvelle façon de te le faire mériter. »

Confirmation : **« Je vais le voir. » / « Plus tard. »** L'accord pose `a2.c1.done.briefing` et découvre l'entrée C1-M. Le refus reste réversible et ne recalcule jamais la difficulté déjà fixée au pilote.

**Reprise de Seko :** « Norman t'attend à Clémenti. Rapporte ce que tu constates, même si cela contredit notre première idée. »

### C1.2 — Le détour et le titre

**Déclencheur.** Parler à Norman au point de rendez-vous local après le briefing. S'il est rencontré en avance, il propose seulement de passer chez Seko ; son arène originale n'est pas réécrite par ce texte.

Léonie explique qu'elle a porté les mêmes colis deux fois. Une première trace d'eau était apparue côté intérieur. Une autre, près de la sortie vers la côte. Norman écoute jusqu'au bout avant de saluer le joueur.

**Norman :** « Ton titre te précède. Ici, il ne nous dira pas quel chemin choisir. »

**Léonie :** « Je peux prendre le chemin haut. Mais si l'on m'y envoie, j'aimerais savoir comment je reviens. »

**Norman :** « Va voir les deux repères. Demande à quelle heure chacun a changé, et ce qui se passait autour. Ensuite, nous déciderons avec elle. »

`{RIVAL}` arrive avec un carnet rempli de signes différents.

**{RIVAL} :** « J'ai noté les averses. Cela ne colle pas partout. Si l'on écrit seulement “il a plu”, on fait disparaître ce qui nous gêne. »

Timmy replie un croquis avant de choisir son propre départ.

**Timmy :** « Je vais comparer les repères du chemin haut. On pourra mettre nos trajets côte à côte quand je reviendrai. »

Il n'impose pas de détour au joueur. Sa demande facultative C1Q3 pourra être découverte sur l'embranchement ; cette rencontre principale suffit à établir qu'il mène aussi son parcours.

Le joueur peut demander d'abord **« Le repère intérieur »** ou **« Le repère côtier »**. Le choix règle seulement le dernier conseil affiché. Les deux lieux restent accessibles ; aucun ordre imposé par une cinématique.

**État.** `a2.c1.done.norman_briefing`. Les deux objectifs restent dans la même entrée du carnet ; aucune carte de tout l'Acte II n'est dévoilée.

### C1.3A — Le linge et la marque

**Déclencheur.** Sur le secteur intérieur, parler à la riveraine puis examiner son repère gravé. Ces deux interactions peuvent être espacées.

**Riveraine :** « J'étendais le linge. L'eau a touché le trait du milieu, puis elle est redescendue. Le soleil était encore là. »

Choix : **« Cela arrive souvent ? » / « Quel trait ? »**

**Riveraine, fréquence :** « Après de fortes pluies, oui. Mais pas de cette façon. Cette fois, la terre autour était encore sèche. »

**Riveraine, repère :** « Celui que nous avons gravé après la dernière grosse crue. Je préfère une marque qui reste à une impression qui change. »

À l'inspection : **Narration :** « Une ancienne marque de crue. Une trace fraîche la rejoint, puis s'interrompt. Le terrain plus haut est sec. »

Le témoignage donne `a2.c1.known.inland_witness`. L'inspection donne `a2.c1.known.inland_mark`. Aucune réplique ne désigne encore un réseau. Si le joueur n'a vu qu'un des deux : « Tu peux comparer sa parole à la marque, juste ici. »

Un promeneur peut proposer un combat de route selon le futur équilibrage. Son refus ou sa défaite ne supprime pas l'observation et ne ferme pas la sortie. Aucun nouveau set Pokémon n'est fixé par ce livrable.

### C1.3B — Le quai sans vent

**Déclencheur.** Examiner le repère côtier puis parler à Léonie près du point de retour. L'ordre est libre.

**Léonie :** « La corde s'est tendue d'un coup. J'ai cru qu'un bateau tirait dessus. Il n'y en avait pas. »

**{RIVAL}, si l'autre site est connu :** « L'heure correspond au premier témoignage. La pluie, non. »

**{RIVAL}, sinon :** « Je note l'heure. Il faudra une autre observation avant de comparer. »

**Narration, repère :** « La marque récente est courte. Elle ne ressemble pas aux lignes laissées par une montée lente. »

Une observatrice vérifie un boîtier posé hors du chemin. Elle se présente si le joueur lui parle ; sinon, sa présentation se fera lors de la synthèse obligatoire.

**Iris [proposition] :** « Je travaille pour Horizon. Nous suivons les variations depuis la crise. Je relève ce qui se passe ; je ne décide pas des essais. »

Choix : **« Ce sigle était au passage. » / « Vous avez vu la montée ? »**

**Iris, sigle :** « Cela peut être un de nos appareils. Le numéro de montage nous en dira davantage que le logo. »

**Iris, montée :** « Oui. Mon instrument a enregistré une impulsion. Je t'en donne une copie. Garde aussi le témoignage. Si l'appareil se trompe, il faut pouvoir le savoir. »

**État.** `a2.c1.known.coast_witness`, `a2.c1.known.coast_mark`. `a2.c1.known.iris_reading` et `a2.c1.known.horizon_name` sont acquis à la présentation ; ils sont rattrapés en C1.5 si elle n'a pas eu lieu ici. Le nom proposé est appris en jeu, jamais déduit automatiquement du logo.

### C1.4 — Une route qui ramène

**Déclencheur.** Les quatre preuves des deux sites sont connues ; parler à Léonie au panneau de livraison.

Deux itinéraires d'usage sont figurés sur un panneau local. Le bas traverse la zone marquée. Le haut rejoint un abri puis retrouve le chemin d'origine. Le joueur inspecte les trois points **départ / abri / retour** ; ils portent des formes et des mots, sans code fondé seulement sur une couleur.

**Léonie :** « Je n'ai pas besoin du chemin le plus court. Il me faut celui que je peux expliquer à la personne qui me remplacera. »

Choix : **« Le trajet bas » / « Le trajet haut » / « Je vérifie encore. »**

- Trajet bas : « Il passe dans la trace récente. Regarde où l'on pourrait attendre si l'eau revenait. » Aucun colis n'est perdu, aucun PNJ n'est envoyé au danger, aucun état n'est engagé.
- Trajet haut sans les trois repères : « L'abri me va. Il manque encore le point de retour sur ton relevé. »
- Trajet haut après les trois repères : « D'accord. Je prends cette fiche. On pourra la corriger si le terrain change. »

Une courte ellipse montre Léonie au point d'arrivée, jamais un escortage au pas ni une attente réelle. Elle salue, puis vérifie aussi le retour. Le chemin de berge facultatif peut devenir raccourci après accord, sous réserve du futur plan.

**État.** `a2.c1.done.route_checks = {start, shelter, return}` ; puis `a2.c1.done.delivery_safe`. Ce jalon est un service principal, distinct de la secondaire de courrier. La reprise n'impose pas de recommencer les inspections.

### C1.5 — Une concordance, pas un coupable

**Déclencheur.** Revenir à Norman avec les quatre preuves et `delivery_safe`. Iris et `{RIVAL}` rejoignent le point de rendez-vous. La scène est rejouable jusqu'à sa clôture.

**Norman :** « Qu'avons-nous pu comparer ? Et que nous apprend le relevé de Rosyères ? »

Choix de présentation : **« Les moments des variations » / « Le sigle » / « Je n'ai pas de lien certain. »**

- Moments : `{RIVAL}` pose les relevés côte à côte. « Les deux nouveaux témoignages concordent malgré des pluies différentes. À Rosyères, nous n'avons pas d'heure comparable. Nous avons le sigle et le montage. »
- Sigle : Iris répond. « Il relie des appareils à une organisation. Cela ne prouve pas qu'ils ont produit la montée. Comparons aussi les heures. »
- Incertitude : Norman répond. « Alors écrivons ce qui est certain et ce qui reste à chercher. » Le joueur présente ensuite les heures, sans pénalité.

**Iris :** « Voici ma copie. Horizon a posé des instruments sur la côte aussi. À Myokara, une navigatrice m'a signalé une balise déplacée. »

**Norman :** « Nous avons assez pour poursuivre. Pas assez pour accuser. »

**Norman, au joueur :** « Seko prépare avec les champions un circuit de maîtrise. Les huit badges que tu connais restent les tiens. Ceux-ci reconnaîtront d'autres épreuves. »

**Norman :** « La première est ici. Tu as pris le temps d'organiser un retour pour les autres. Viens maintenant défendre tes choix dans l'arène. »

**État.** `a2.c1.done.synthesis`, les connaissances d'Iris manquantes et l'ouverture narrative de l'épreuve M1. La scène ne révèle pas les noms ou titres des sept chapitres futurs. Le circuit est une coordination des champions, pas une autorisation délivrée par Horizon.

### C1.6 — Maîtrise : Discernement

**Déclencheur.** Parler à Norman dans la variante d'arène Acte II, après la synthèse et sans `a2.m1`. Épreuve et équipes revues à spécifier ailleurs ; aucune arène de l'Acte I ne change avant acceptation.

**Avant combat :** « Tu connais la valeur d'une attaque bien choisie. Aujourd'hui, je regarderai aussi ce que tu fais quand la première idée ne suffit plus. »

**Après défaite du joueur :** « Nous pouvons reprendre quand ton équipe sera prête. Le relevé n'a pas disparu parce que ce combat t'a échappé. » Le joueur retrouve les soins accessibles ; aucun retrait de preuve ou de badge original.

**Après victoire du joueur :** « Tu as changé de décision sans abandonner ton objectif. C'est ce que je voulais voir. Voici le badge de maîtrise Discernement. »

**Norman :** « Tu as déjà prouvé que tu savais gagner. Cette fois, montre-nous ce que ta victoire permet de protéger. »

La remise engage une seule fois `a2.m1`, le dossier de comparaison et `a2.c1.done.report`. Norman remet le contact de Maëlle, navigatrice à Myokara. L'entrée C1-M se clôt. Une lecture ultérieure donne : « Maëlle a reçu le résumé. Tu peux te présenter quand tu le souhaites. »

### Carnet principal C1-M — « La même eau »

Chaque ligne remplace l'objectif courant. Les indices acquis restent dans l'historique ; les autres restent invisibles.

| Déclencheur | Objectif affiché | Indice affiché après acquisition | État affiché |
| --- | --- | --- | --- |
| Accord C1.1 | « Rejoindre Norman à Clémenti-Ville. » | « Seko a reçu le relevé du passage de Rosyères. » | « En cours — rendez-vous » |
| C1.2 | « Comparer les deux repères indiqués par Norman. » | « Demander quand l'eau a bougé et regarder les traces. » | « En cours — observations » |
| Un site complet | « Examiner l'autre secteur. » | « Un témoignage est associé à une marque récente. Il reste à comparer. » | « En cours — comparaison » |
| Deux sites complets | « Préparer avec Léonie un trajet de livraison sûr. » | « Les variations semblent simultanées malgré des pluies différentes. » | « En cours — trajet » |
| Livraison confirmée | « Présenter les relevés à Norman. » | « Le trajet haut dispose d'un abri et d'un retour. » | « À rendre — synthèse » |
| C1.5 | « Relever l'épreuve de maîtrise de Norman. » | « Horizon utilise des instruments sur plusieurs sites. Leur rôle reste à établir. » | « En cours — maîtrise » |
| M1 remise | « Poursuivre l'enquête côtière si vous le souhaitez. » | « Maëlle, à Myokara, a signalé un autre incident. » | « Terminé — dossier comparé » |

### Secondaires et annexes du chapitre 1

#### C1Q1 — Le détour d'Odile

**Déclenchement naturel.** Après le rapport du pilote, parler de nouveau à Odile à Rosyères. Ne pas modifier son dialogue du pack : ajouter une interaction ultérieure à qualifier. Si elle n'est plus disponible sur cette variante, une lettre signée placée auprès de l'assistante peut découvrir la même demande, sans valider sa résolution.

**Odile :** « On sait de nouveau passer. Mon amie, à Clémenti, ne le sait peut-être pas. Elle continue à faire le grand tour pour me porter mes nouvelles. »

Choix : **« Je la préviendrai. » / « Une autre fois. »** L'accord crée `a2.s.C1Q1.status=active`. La lettre est consignée, pas ajoutée comme objet natif. Le joueur parle à l'amie près du repère intérieur, puis revient à Odile.

**L'amie :** « Je peux reprendre l'ancien trajet ? Bien. Je demanderai tout de même au technicien avant de partir. »

**Odile, clôture :** « Tu as pensé à revenir. Un passage, cela sert aussi à recevoir une réponse. »

**États.** `notified` à la conversation avec l'amie ; `ready` ensuite ; `done/rewarded` au retour. **Récompense :** remerciement et annotation « Deux rives, deux nouvelles », sans avantage de combat. **Annexe :** banc de correspondance proposé, jamais verrou de progression.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Le détour d'Odile » | « Prévenir son amie à Clémenti que le passage a été rétabli. » | « Elle habite près du repère intérieur. » | « En cours » |
| Même titre | « Rapporter sa réponse à Odile. » | « Elle vérifiera le trajet auprès du technicien. » | « À rendre » |
| Même titre | « Les deux amies ont repris contact. » | « Odile a reçu la réponse. » | « Terminé » |

#### C1Q2 — Une adresse au sec

**Déclenchement naturel.** Examiner une caisse de courrier à l'abri, puis parler à Léonie. La boîte seule montre une étiquette abîmée ; aucune entrée de quête avant qu'elle explique la demande.

**Léonie :** « Le nom est lisible. Le numéro, beaucoup moins. Je préfère rendre ce courrier à son expéditeur que le déposer au hasard. »

Le joueur peut interroger un habitant ou lire le panneau des adresses, dans l'ordre choisi. Les deux renvoient à un atelier proposé près de la route 104. Le destinataire confirme lui-même son nom ; aucune déduction arbitraire par un choix unique.

**Destinataire :** « C'est bien moi. La dernière fois, j'ai oublié d'ajouter l'entrée haute. L'erreur commence souvent avant le départ. »

**États.** `identity_confirmed`, puis clôture auprès de Léonie. Une mauvaise proposition reçoit « Vérifions le nom complet » sans perdre la lettre. **Récompense :** carnet des adresses locales consultable ; pas d'ouverture nécessaire à la livraison principale. **Annexe :** atelier de réparation, accès libre après découverte.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Une adresse au sec » | « Identifier le destinataire du courrier abîmé. » | « Le panneau des adresses et les voisins peuvent aider. » | « En cours » |
| Même titre | « Confirmer la livraison auprès de Léonie. » | « L'atelier utilise désormais l'entrée haute. » | « À rendre » |
| Même titre | « L'adresse a été corrigée avec son destinataire. » | « Les adresses locales restent consultables. » | « Terminé » |

#### C1Q3 — Le repère de Timmy

**Déclenchement naturel.** Parler à Timmy sur un embranchement facultatif après C1.2. Il compare deux dessins du même arbre. Il n'attend pas d'être sauvé.

**Timmy :** « Je voudrais choisir mes étapes moi-même. Mais ce repère ressemble à trois autres sur mon croquis. Tu veux vérifier avec moi ? »

Trois détails proches sont inspectables sans combat : arbre, borne et vue sur le pont. Le joueur choisit celui qu'il conseillerait. Timmy explique pourquoi la borne reste reconnaissable si les feuilles changent, puis ajoute aussi la vue sur le pont. Tous les choix aboutissent après cette discussion.

**Timmy :** « Je garde les deux. Un seul signe peut m'échapper. Merci de m'avoir laissé décider de la suite. »

**États.** Ensemble `landmarks={tree,stone,bridge}` ; la discussion se conclut après les trois observations. **Récompense :** croquis annoté « Un trajet choisi » ; dialogue supplémentaire au chapitre 3. L'absence de quête n'empêche pas son arc principal. **Annexe :** belvédère sans nouvelle rencontre sauvage promise.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Le repère de Timmy » | « Comparer trois repères avec Timmy. » | « Un bon repère reste reconnaissable si le paysage change. » | « En cours » |
| Même titre | « Échanger vos observations avec Timmy. » | « La borne et la vue du pont se complètent. » | « À conclure » |
| Même titre | « Timmy a tracé son propre itinéraire. » | « Le croquis garde deux repères distincts. » | « Terminé » |

### Sortie et reprise du chapitre 1

Garde proposée : `C1_READY = P_REPORTED && briefing && norman_briefing && inland_witness && inland_mark && coast_witness && coast_mark && delivery_safe && synthesis`. `a2.m1` exige `C1_READY` et la victoire de maîtrise ; il ne se déduit jamais de la possession du badge Équilibre original. La navigation vers Myokara peut déjà exister en vanilla ; la scène C2.1, elle, exige M1. Aucune secondaire n'entre dans cette garde.

## Chapitre 2 — Ce que garde la côte

### Situation, enjeu et parcours

Maëlle reçoit le dossier de Norman. La côte reste praticable, mais un balisage local ne correspond plus aux repères fixes. Une faute de lecture pourrait faire passer un petit bateau trop près des rochers. Le danger est expliqué avant le départ ; aucun accident obligatoire ne punit le joueur.

**Objectif principal.** Relier les observations côtières au dossier, puis obtenir M2. **Objectif hors combat.** Corriger le balisage et copier une instruction ancienne sans altérer son support. **Personnages centraux.** Maëlle, Bastien, Iris, `{RIVAL}`, artisan de Myokara proposé.

Parcours : Myokara → deux relevés côtiers en ordre libre → balisage confirmé → terrasse accessible de Grotte Granite → synthèse → arène → dossier pour Devon. La halte des Amarres est une annexe proposée, pas un lieu existant attesté. Une traversée locale accompagnée et gratuite permet les observations requises sans Pokémon avec CS ; son implantation attend la qualification des chenaux. Les traversées d'origine restent disponibles selon leurs règles.

### C2.1 — Lire la côte depuis la terre

**Déclencheur.** Parler à Maëlle à Myokara avec M1, après présentation volontaire du contact.

**Maëlle :** « Norman m'a envoyé ton résumé. Je peux te montrer ce qui a changé. Je ne te demanderai pas d'aller vérifier en nageant. »

**Maëlle :** « Deux balises donnent maintenant des indications contraires. Les pointes de roche, elles, sont toujours là. On commencera par ce qui n'a pas bougé. »

Choix : **« Le cap » / « La halte des Amarres » / « Plus tard. »** Les deux premiers découvrent C2-M et ouvrent les mêmes deux objectifs. Le joueur choisit sa première visite. Le départ est confirmé à chaque traversée, avec retour proposé avant l'embarquement.

**Bastien, au quai :** « On peut être fort et mal prendre appui. Sur l'eau aussi. Quand ton relevé sera prêt, nous le lirons ensemble. »

**État.** `a2.c2.done.briefing`. Aucune durée en mer ou marée réelle n'est utilisée comme condition.

### C2.2A — Le cap fixe

**Déclencheur.** Inspecter depuis la terre deux alignements puis le pied de la balise. Maëlle indique les repères par forme et position.

**Maëlle :** « La pointe fendue, le sommet bas, puis la balise. Avant, ils formaient une ligne depuis ce rocher. »

**Narration :** « Les deux roches sont alignées. La balise est décalée vers l'intérieur. Sa base porte une trace fraîche. »

Choix : **« Une vague l'a déplacée ? » / « Quelqu'un l'a réglée ? »**

**Maëlle :** « Les deux sont possibles. Nous avons une trace, pas encore son histoire. Note la position. »

Iris consulte une fiche de maintenance.

**Iris :** « Un essai a eu lieu le même jour. Le registre ne note pas de déplacement de balise. Cette absence mérite une question ; ce n'est pas une réponse. »

**État.** `a2.c2.known.cap_alignment`, `a2.c2.known.cap_base`, `a2.c2.known.test_date`. Les trois s'acquièrent à leurs interactions ; la scène d'Iris se propose à nouveau si interrompue. Le registre observé ne nomme pas encore Aster.

### C2.2B — La halte et le retour

**Déclencheur.** Parler au gardien de la halte, lire son registre d'accostage et inspecter le second repère. Le lieu dispose d'un retour immédiat vers le quai de départ.

**Gardien :** « J'avais beau montrer le feu, les visiteurs hésitaient. Leurs deux indications ne racontaient plus la même côte. »

**Gardien, registre :** « J'ai gardé l'heure de chaque accostage. Celle-là, je l'ai soulignée : nous avons retenu le bateau au quai. »

**Narration :** « Une ligne du registre mentionne une traction brève, puis un retour au calme. Son heure rejoint celle du dossier de Clémenti. »

`{RIVAL}` relève le second alignement.

**{RIVAL} :** « Même si l'heure correspond, je garde les deux feuilles séparées. Si l'une est fausse, nous devons pouvoir le retrouver. »

**État.** `a2.c2.known.halt_log`, `a2.c2.known.halt_alignment`. La copie reste au carnet ; le registre n'est pas emporté. Une lecture anticipée avant M1 peut fournir une description locale, pas valider le rapprochement de l'enquête avant son briefing.

### C2.3 — Déplacer un repère, pas le danger

**Déclencheur.** Revenir à Maëlle après les cinq observations des deux sites.

Sur la table du quai, trois positions sont décrites par leurs alignements. Le joueur choisit une position, puis indique le point de contrôle au retour. La bonne position est celle qui correspond aux deux alignements fixes et garde le chenal dégagé. La carte et ses repères devront rendre cette déduction visible ; aucune coordonnée n'est inventée ici comme donnée existante.

**Maëlle :** « Si l'on corrige un côté sans vérifier l'autre, on déplace seulement l'erreur. »

Une proposition incompatible reçoit : **« Depuis le cap, cela paraît juste. Depuis la halte, la balise masque encore le passage. Comparons les deux vues. »** Aucune installation dangereuse n'est effectuée. « Je vérifie encore » permet de relire les relevés.

Quand les deux vues concordent, Maëlle fait déplacer la balise par son équipe. Le joueur inspecte le résultat depuis le quai. Une ellipse montre un bateau effectuant le trajet de contrôle ; le passage est confirmé au retour.

**Maëlle :** « Nous avons une route lisible. Ce qui a tiré sur la balise reste à comprendre. »

**État.** `a2.c2.done.buoy_plan`, puis `a2.c2.done.buoy_verified`. Aucune réussite automatique au choix de dialogue : l'inspection après pose engage la vérification. Pas de nouvelle énigme de vannes, de bouton à rythme ou de CS obligatoire.

### C2.4 — Une ouverture sous la bride

**Déclencheur.** Bastien reçoit le compte rendu du balisage et propose une visite accompagnée d'un secteur accessible de Grotte Granite. `buoy_verified` est requis pour cette visite d'enquête, jamais pour quitter la grotte ou visiter ses lieux vanilla.

**Bastien :** « Un artisan m'a montré une pierre près d'un appareil neuf. Si elle dit quelque chose d'utile, mieux vaut la lire avant de la déplacer. »

Dans la galerie d'observation proposée, une bride moderne passe devant une ouverture ancienne. Le joueur peut examiner **la pierre**, **la fixation**, **la sortie d'eau** dans l'ordre choisi.

**Narration, pierre :** « Des marques se répètent autour de plusieurs ouvertures. Un passage ancien comporte un signe de sortie. »

**Artisan :** « Je ne sais pas traduire tout le texte. Mais les dessins d'entretien se répondent. Celui-ci indique une issue à conserver. »

**Narration, fixation :** « Une bride récente porte une référence de montage. Elle correspond au modèle noté dans le relevé du passage. »

**Narration, sortie :** « La bride réduit l'ouverture. Une trace fraîche suit son bord, puis rejoint une autre rigole. »

Iris rejoint l'inspection. Elle ne fournit pas une traduction miraculeuse.

**Iris :** « Je peux confirmer le modèle de notre fixation. Pour le texte ancien, gardons ce qui est lisible et marquons le reste comme incertain. »

Choix : **« Copier les signes » / « Demander une dépose contrôlée » / « Revenir au quai »**. Copier est nécessaire au dossier. La demande de dépose conduit Bastien à contacter l'équipe habilitée ; le joueur n'arrache rien. Le retour reste libre. L'examen suffit pour l'intrigue ; la dépose est suivie par les professionnels sans créer un autre puzzle principal.

**État.** `a2.c2.known.outlet_pattern`, `a2.c2.known.mount_model`, `a2.c2.known.outlet_trace`, puis `a2.c2.done.rubbing` lors de la copie. Le calque est une annotation proposée, pas un objet clé officiel.

### C2.5 — Ce que l'on peut envoyer

**Déclencheur.** Parler à Bastien avec la vérification du balisage, les trois observations de grotte et le calque.

**Bastien :** « Résumons ce que nous avons. »

Choix de première pièce : **« La route corrigée » / « La fixation » / « Les signes anciens »**. Le joueur choisit l'ordre de présentation ; les trois pièces sont finalement discutées, sans score caché.

**{RIVAL} :** « Les heures rapprochent les incidents. Les pièces rapprochent les installations. Il manque leur fonction. »

**Iris :** « Horizon les décrit comme des dispositifs de suivi. Ici, leur pose a changé le passage de l'eau. J'envoie une demande de vérification. »

**Bastien :** « Et nous envoyons les mêmes relevés à Devon. Deux regards valent mieux qu'une promesse. Pierre pourra nous aider à lire les pièces. »

**Bastien, au joueur :** « Tu as fait tenir ensemble deux points de vue sans effacer l'un des deux. Viens me montrer comment tu prends appui au combat. »

**État.** `a2.c2.done.synthesis`, ouverture M2. Le message à Devon ne constitue ni une réponse instantanée de Pierre ni une preuve anticipée de complot.

### C2.6 — Maîtrise : Appui

**Avant combat :** « Cherche ton appui. Puis garde assez de liberté pour en changer. »

**Après défaite du joueur :** « On reprend son souffle et l'on revient. Les balises, elles, sont toujours à leur place. »

**Après victoire du joueur :** « Tu as tenu sans t'enfermer. Voici le badge de maîtrise Appui. »

**Bastien :** « Le dossier est prêt pour Mérouville. N'emporte pas la pierre : emporte ce que nous savons en lire. »

La remise engage `a2.m2`, `a2.c2.done.report` et la clôture de C2-M. Une copie du dossier attend le joueur, sans exemplaire d'objet natif ni récompense Pokémon. Le trajet vers Mérouville réutilise d'abord les accès ordinaires ; aucun raccourci nouveau n'est présumé qualifié.

### Carnet principal C2-M — « Ce que garde la côte »

| Déclencheur | Objectif affiché | Indice affiché après acquisition | État affiché |
| --- | --- | --- | --- |
| C2.1 | « Relever les indications au cap et à la halte. » | « Maëlle conseille de comparer les roches fixes aux balises. » | « En cours — deux vues » |
| Un site complet | « Compléter le relevé de l'autre site. » | « Une balise ne correspond plus à son alignement. » | « En cours — comparaison » |
| Deux sites complets | « Proposer à Maëlle un balisage cohérent depuis les deux rives. » | « Le registre mentionne une traction à l'heure des autres incidents. » | « En cours — balisage » |
| Plan posé | « Vérifier le nouveau balisage depuis le quai. » | « La pose seule ne confirme pas le trajet de retour. » | « En cours — contrôle » |
| C2.3 terminée | « Rejoindre Bastien pour examiner la pierre et la fixation. » | « La route est sûre ; l'origine du déplacement reste inconnue. » | « En cours — inspection » |
| Inspections complètes | « Copier les signes et présenter le dossier à Bastien. » | « Une fixation récente réduit une issue ancienne. » | « À rendre — dossier » |
| C2.5 | « Relever l'épreuve de maîtrise de Bastien. » | « Devon pourra comparer les pièces à ses documents. » | « En cours — maîtrise » |
| M2 remise | « Porter le dossier à Mérouville. » | « Le modèle de fixation relie les installations ; sa fonction reste à établir. » | « Terminé — relevé côtier » |

### Secondaires et annexes du chapitre 2

#### C2Q1 — Deux sacs, deux quais

**Déclenchement naturel.** Sur le quai de Myokara, un manutentionnaire replace deux étiquettes tombées. Parler au PNJ après avoir regardé la scène découvre la demande ; assister à l'animation ne l'accepte pas.

**Manutentionnaire :** « Les sacs sont identiques. Les propriétaires, beaucoup moins. Je préfère leur poser la question plutôt que me fier au poids. »

Le joueur parle à une réparatrice à Myokara et au gardien de la halte. Chacun décrit son contenu : outils de couture ou petit matériel d'amarrage. Après ces deux confirmations, le joueur attribue les étiquettes au quai. Une inversion reçoit une demande de vérification, sans perte d'objet ni traversée punitive.

**Manutentionnaire, clôture :** « Voilà. On pourra leur dire ce qu'on a envoyé, pas seulement que quelque chose est parti. »

**États.** `owners={repairer,keeper}` ; `labels_confirmed` ; `done/rewarded`. **Récompense :** page de carnet des quais et remerciement. **Annexe :** remise d'amarrage accessible, sans butin rare ou accès principal.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Deux sacs, deux quais » | « Demander aux deux propriétaires ce qu'ils attendent. » | « L'un est à Myokara ; l'autre garde la halte. » | « En cours » |
| Même titre | « Replacer les étiquettes avec le manutentionnaire. » | « Couture pour la réparatrice ; amarrage pour la halte. » | « À conclure » |
| Même titre | « Les deux envois sont identifiés. » | « Les indications des propriétaires sont conservées. » | « Terminé » |

#### C2Q2 — Le carnet de marée

**Déclenchement naturel.** Après avoir lu le registre principal, demander au gardien pourquoi une page est restée vide. Cette conversation facultative distingue clairement le carnet ancien des observations obligatoires.

**Gardien :** « Mon père a laissé une page blanche au milieu de ses relevés. Je croyais qu'il avait oublié. Une note dit qu'il avait changé de point d'observation. Peux-tu regarder ? »

Le joueur examine deux bornes proches sur la terre ferme. Le décalage d'altitude explique pourquoi les chiffres ne se comparent pas directement. Une note au dos du carnet confirme l'hypothèse ; elle est relue avec le gardien.

**Gardien :** « Il n'avait pas perdu une journée. Il avait refusé de faire semblant que deux mesures étaient la même. »

**États.** `benchmarks={old,new}`, `back_note`, puis rapport. **Récompense :** annotation « Mesurer au même endroit » ; aucun nouveau indice principal indispensable. **Annexe :** ancien poste d'observation, météo et marée actuelles sans effet sur la solution.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Le carnet de marée » | « Comparer les deux anciens points d'observation. » | « La page vide suit un changement de poste. » | « En cours » |
| Même titre | « Lire avec le gardien la note au dos du carnet. » | « Les bornes ne sont pas à la même hauteur. » | « À rendre » |
| Même titre | « La page blanche conserve la trace d'un changement de méthode. » | « L'absence de chiffre était volontaire. » | « Terminé » |

#### C2Q3 — La pierre qui chante

**Déclenchement naturel.** Dans l'annexe de grotte, un artisan écoute une petite cavité. Le son attire le joueur ; parler à l'artisan découvre la quête. Prévoir un indice textuel équivalent si le son est coupé.

**Artisan :** « Le vent y passait autrement. Je voudrais savoir ce qui a changé, sans détacher la pierre. »

Le joueur inspecte deux fissures et une touffe de végétation qui encombre un conduit moderne voisin. Il demande à l'artisan de dégager ce conduit ; il ne détruit pas une formation naturelle. Un essai manuel de soufflet, opéré par l'artisan, permet le constat sans vent réel obligatoire.

**Artisan :** « Nous n'avons rien ajouté au chant. Nous lui avons rendu de la place. »

**États.** `checks={crack1,crack2,conduit}`, `cleared_by_artisan`, `heard_or_read_result`, puis clôture. **Récompense :** dessin de la cavité dans le carnet, sans nouvel asset audio exigé pour la rédaction. **Annexe :** alcôve d'artisan, indépendante de l'inscription principale.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « La pierre qui chante » | « Examiner les ouvertures avec l'artisan. » | « Un conduit récent rejoint les fissures. » | « En cours » |
| Même titre | « Demander un essai après le dégagement du conduit. » | « L'essai peut se faire même sans vent. » | « À conclure » |
| Même titre | « Le passage d'air a été rétabli sans déplacer la pierre. » | « Le dessin de la cavité reste au carnet. » | « Terminé » |

### Sortie et reprise du chapitre 2

Garde proposée : `C2_READY = a2.m1 && briefing && cap_alignment && cap_base && test_date && halt_log && halt_alignment && buoy_verified && outlet_pattern && mount_model && outlet_trace && rubbing && synthesis`. `a2.m2` exige cette garde et la victoire contre Bastien. Le jeu ne doit pas confondre M2 avec le badge Poing vanilla. Aucune collecte de sac, note ancienne ou écoute secondaire n'est requise. En reprise, Maëlle propose directement la vérification ou le site restant, pas un nouveau départ de l'enquête.

## Chapitre 3 — Les pièces manquantes

### Situation, enjeu et parcours

Les pièces paraissent venir de Devon, mais une pièce achetée légalement ne raconte pas l'usage qui en a été fait. Pierre cherche à établir la chaîne de montage. Roxanne insiste pour conserver les versions des documents. Aster apparaît ici comme responsable scientifique en activité, pas comme un inconnu qui révèle aussitôt tout son projet.

**Objectif principal.** Établir la fonction active du montage, obtenir sa mise en sécurité locale et M3. **Objectif hors combat.** Comparer archives et équipement, puis organiser une inspection sûre. **Personnages centraux.** Pierre, Roxanne, Iris, Aster, Timmy, archiviste Élise et contremaître Marin, tous deux proposés.

Parcours : Devon → archives et chantier, dans l'ordre choisi → montage sécurisé → comparaison contradictoire → épreuve de Roxanne → deux pistes nouvelles. La galerie est une annexe d'entretien proposée vers le secteur de la route 115, pas une mine canonique découverte par ce document. Le positionnement et le chemin côtier attendent le relevé des cartes.

### C3.1 — La bonne pièce, le mauvais usage

**Déclencheur.** Présenter à l'accueil de Devon le dossier acquis avec M2. Sans M2, l'accueil conserve ses services originaux et une visite anticipée ne donne aucune autorisation d'inspection.

**Pierre :** « Bastien a envoyé une copie. La fixation ressemble à une pièce de chez nous. Il faut maintenant savoir ce qu'on lui a fait tenir. »

**Roxanne :** « Les documents ne sont pas là pour défendre un nom. Ils doivent permettre de retrouver une décision. »

Choix : **« Voir les archives » / « Voir l'installation » / « Plus tard. »** Les deux premiers découvrent C3-M et donnent accès aux deux lots d'enquête. Aucun groupe ne suit le joueur en permanence. Les PNJ se retrouvent aux points de rendez-vous.

**Pierre :** « Élise te montrera les pièces que Devon a livrées. Marin t'accompagnera sur le chantier. Ce qui n'est pas à nous ne doit pas disparaître de notre rapport. »

**État.** `a2.c3.done.briefing`. Autorisation locale explicite et limitée ; aucun acte d'effraction exigé.

### C3.2A — Trois feuilles, deux versions

**Déclencheur.** Parler à Élise dans les archives après le briefing. Elle présente un bordereau, un schéma de limiteur et un avenant Horizon. Chaque document est inspecté séparément.

**Élise :** « Le bordereau dit ce qui est parti. Le schéma dit ce que la pièce devait faire. L'avenant dit ce que le client a voulu changer. Ne remplaçons pas l'un par l'autre. »

**Texte nouveau du bordereau :** « Fourniture de supports, capteurs et limiteurs locaux. Destination : programme de suivi côtier. Les modifications de commande ne font pas partie de cette livraison. »

**Texte nouveau du schéma :** « Limiteur local : laisse une marge de décharge propre au site. Les relevés restent indépendants. »

**Texte nouveau de l'avenant :** « Prévoir une commande distante et un réglage commun. Validation du programme : Aster. »

**Roxanne :** « Deux versions ont existé. Écrire seulement “matériel Devon” serait exact et insuffisant. »

**État.** `a2.c3.known.delivery`, `a2.c3.known.limiter_plan`, `a2.c3.known.amendment`. La lecture de l'avenant donne le nom proposé d'Aster en jeu ; si le chantier est visité d'abord, son nom sera présenté là-bas. Les copies sont annotées, jamais soustraites aux archives.

### C3.2B — Avant d'entrer

**Déclencheur.** Parler à Marin à l'entrée de l'annexe de chantier. Il vérifie l'autorisation issue du briefing, indépendamment de la lecture des archives.

**Marin :** « Nous pouvons regarder. Nous ne passerons pas sous une charge tant que le retour n'est pas prêt. »

Le joueur inspecte **l'accès**, **le point de délestage**, **la sortie haute**. Une petite plaque d'entretien indique dans quel sens l'équipe peut déplacer la charge sans condamner l'issue. Marin effectue la manutention ; aucune force de Pokémon ou CS précise exigée.

Timmy apporte le relevé de la sortie extérieure. Il a demandé sa propre autorisation.

**Timmy :** « J'ai vérifié le retour depuis l'autre côté. Je peux te montrer le point que l'on voit des deux entrées. »

- Si C1Q3 est terminée : **« Cette fois, j'ai gardé deux repères avant de partir. »**
- Sinon : **« Je préfère deux repères qui se répondent. Je peux manquer le premier. »**

**Marin :** « Très bien. Nous avons un aller, un endroit où arrêter la charge, et un retour. Je lance la mise en sécurité. »

**État.** `a2.c3.done.safety_checks={entry,load,exit}`, puis `a2.c3.done.site_safe`. L'exécution montre une ellipse courte et un passage stable. Un mouvement de charge ne peut bloquer le joueur pendant une sauvegarde ou une sortie ; cette exigence devra être testée par l'intégrateur. L'itinéraire haut reste une sortie, jamais une récompense qui s'ouvre seulement après combat.

### C3.3 — Ce que fait le boîtier

**Déclencheur.** Inspecter le montage avec Marin et Iris après `site_safe`. Pierre peut rejoindre la conclusion, même si les archives ne sont pas encore lues.

Trois observations sont disponibles : la plaque du support, le trajet du câble, la graduation locale. Le joueur ne touche pas à une alimentation active.

**Narration, support :** « La référence correspond au modèle côtier. Deux trous neufs entourent l'emplacement d'une pièce déposée. »

**Narration, câble :** « Le câble rejoint un boîtier de commande, pas seulement un appareil d'enregistrement. »

**Narration, graduation :** « La commande revient au même réglage après chaque impulsion. Le repère de décharge locale n'est plus relié au mécanisme. »

**Iris :** « Ce montage peut agir sur le site. Je n'aurais pas dû le décrire comme un simple suivi. C'est le terme qui figure sur ma fiche de terrain. »

**Marin :** « Alors nous gardons aussi ta fiche. Elle explique ce que les équipes pouvaient croire en arrivant. »

**Pierre :** « Ne le coupons pas au hasard. Demandons le passage en mode local avec la procédure du chantier. Puis vérifions ce qui change. »

Si les archives manquent : **« Le boîtier commande quelque chose. Pour comprendre ce qui a été remplacé, il nous faut encore les versions des plans. »** Le joueur peut revenir en ville ; l'inspection reste acquise.

**État.** `a2.c3.known.support_plate`, `a2.c3.known.command_cable`, `a2.c3.known.local_scale`, `a2.c3.known.iris_field_sheet`. Aucun de ces textes ne révèle le signal extraterrestre ou le relais d'Éternara.

### C3.4 — Le mode local

**Déclencheur.** Parler à Marin avec les trois pièces d'archives et les quatre observations du montage. La comparaison fait apparaître la procédure de mode local déjà documentée par le chantier.

**Marin :** « Nous avons la procédure et les limites. Je peux retirer la commande distante sans fermer la décharge locale. Tu surveilles le repère ; Iris note l'heure. »

Choix : **« Prêt. » / « Relire la procédure. » / « Plus tard. »** Aucune pression de temps. La procédure est une ellipse de technicien, pas une opération réelle détaillée.

Le réglage local est rétabli. Le joueur inspecte la graduation ; la prochaine observation consignée par l'appareil montre une réponse différente, sans exiger d'attendre un phénomène météo. Les relevés de test sont produits dans la scène d'essai contrôlé.

**Iris :** « La réponse a changé alors que les autres conditions du test sont les mêmes. Cela ne décrit pas tout Hoenn. Cela prouve ce que ce montage faisait ici. »

**Pierre :** « Exactement. Une preuve locale solide vaut mieux qu'une explication générale trop tôt. »

**État.** `a2.c3.done.local_mode`, puis `a2.c3.known.controlled_result` à la lecture du résultat. La mise en sécurité n'est pas annulée par le départ du joueur. Ce mode local ne désactive ni ne résout toutes les stations de l'Acte II.

### C3.5 — Une objection en plein jour

**Déclencheur.** Présenter à Roxanne le dossier complet et le résultat contrôlé. Pierre, Iris et Aster assistent à la discussion dans une salle de travail publique de Devon. La scène est obligatoire avant M3 ; elle ne dépend d'aucune secondaire.

Aster arrive avec la demande de vérification reçue après Myokara. Il salue les équipes avant de répondre au joueur.

**Aster [antagoniste proposé] :** « J'ai signé la modification. Les anciens limiteurs n'ont jamais été conçus pour les variations que nous venons de connaître. Attendre comporte aussi un risque. »

**Pierre :** « Vos équipes ont reçu un document qui parlait seulement de suivi. Elles ne pouvaient pas évaluer ce que vous leur demandiez. »

**Aster :** « J'ai fait simplifier les fiches. Elles devaient permettre le déploiement. Je vois maintenant ce qu'elles ont masqué. »

Choix : **« Le test a changé la réponse. » / « Qui a accepté le risque ? » / « Pourquoi ne pas tout arrêter ? »** Les trois questions sont consultables. La scène conclut après la question choisie et un résumé des points communs, sans mauvais choix qui libère l'appareil.

- **Réponse sur le test :** « Je ne conteste pas votre résultat local. Je conteste ce qu'un arrêt général ferait au système. Nous devons le calculer avant de le provoquer. »
- **Réponse sur le risque :** « Moi. Le programme prévoit une redistribution transitoire des contraintes. Je pensais ce coût inférieur à celui d'une nouvelle catastrophe. »
- **Réponse sur l'arrêt :** « Parce que le danger ne disparaît pas avec l'instrument qui le mesure. Donnez-moi un protocole d'arrêt qui protège aussi les autres sites. »

Roxanne montre l'avenant et la note jointe au dossier, désormais rendue publique par son signataire.

**Texte nouveau de la note :** « Maintien du programme malgré les écarts locaux observés. Redistribution transitoire admise sous responsabilité de la direction. »

**Roxanne :** « Une responsabilité signée doit pouvoir être discutée par les personnes exposées. Elles n'avaient pas cette note. »

**Iris :** « Je demande que les relevés de terrain soient joints à chaque décision. Pas résumés à notre place. »

**Aster :** « Joignez-les. Ce module restera en mode local pendant l'examen. Je ne renonce pas au programme. »

**Pierre, après son départ :** « Nous avons une preuve et un désaccord. Il nous faut maintenant les alarmes de montagne et la consommation du réseau électrique. S'il existe un arrêt sûr, nous allons le chercher. »

**État.** `a2.c3.known.risk_note`, `a2.c3.done.public_review`, `a2.c3.done.suspension_local`, puis ouverture de l'épreuve M3. Le joueur apprend qu'Aster accepte le risque ; il ne connaît pas encore l'amplification à l'échelle régionale ni le refus documenté d'Iris. Aucun combat de sbires ne sert à voler l'avenant.

### C3.6 — Maîtrise : Mémoire

**Déclencheur.** Roxanne dans la variante d'arène Acte II, dossier public et station en mode local. Équipes et épreuve revues à qualifier ailleurs.

**Avant combat :** « Une bonne réponse doit pouvoir être retrouvée. Montre-moi comment tu t'appuies sur ce que le combat t'apprend. »

**Après défaite du joueur :** « La prochaine tentative ne commence pas sans mémoire. Garde ce que tu viens d'observer. Le dossier, lui, reste ouvert. »

**Après victoire du joueur :** « Tu as donné un sens aux informations, puis tu as su agir. Voici le badge de maîtrise Mémoire. »

**Roxanne :** « Nous conserverons les deux versions des plans et les résultats du test. Personne n'aura à nous croire sur parole. »

La remise engage `a2.m3`, `a2.c3.done.report`, une copie du dossier et la clôture de C3-M. Pierre propose deux pistes : les alarmes vers Vermilava et la dérivation de New Lavandia. Le joueur peut commencer l'une ou l'autre. La remise de M4 précède M5 ; l'enquête électrique faite en avance reste acquise.

**Timmy, à la sortie :** « Je pars vérifier le chemin des refuges. Je vous enverrai mon relevé. Si tu prends l'autre piste, on aura des choses à se raconter. »

**Pierre :** « Tu n'as pas à courir derrière chaque incident. Nous allons nous répartir les recherches. »

### Carnet principal C3-M — « Les pièces manquantes »

| Déclencheur | Objectif affiché | Indice affiché après acquisition | État affiché |
| --- | --- | --- | --- |
| C3.1 | « Comparer les archives de Devon et le montage du chantier. » | « Élise montre les livraisons ; Marin accompagne l'inspection. » | « En cours — deux dossiers » |
| Archives complètes seules | « Inspecter le montage avec Marin. » | « Le limiteur local et la commande distante appartiennent à deux versions. » | « En cours — terrain » |
| Terrain complet seul | « Retrouver les versions des plans avec Élise. » | « Le câble rejoint une commande active. Sa fonction doit être rapprochée du schéma. » | « En cours — archives » |
| Deux lots complets | « Préparer le mode local avec l'équipe du chantier. » | « Le repère de décharge a été retiré de la commande. » | « En cours — mise en sécurité » |
| Mode local engagé | « Lire le résultat du test contrôlé. » | « Le montage est sécurisé ; sa réponse reste à consigner. » | « En cours — vérification » |
| Résultat lu | « Présenter les preuves à Roxanne et à Pierre. » | « Le test confirme une action du montage sur ce site. » | « À rendre — examen public » |
| C3.5 | « Relever l'épreuve de maîtrise de Roxanne. » | « Aster maintient le programme malgré les écarts locaux. Le module inspecté reste arrêté à distance. » | « En cours — maîtrise » |
| M3 remise | « Choisir entre l'enquête des alarmes et celle de l'énergie. » | « Le dossier public conserve plans, note de risque et résultat local. » | « Terminé — fonction établie » |

### Secondaires et annexes du chapitre 3

#### C3Q1 — Les noms sur la plaque

**Déclenchement naturel.** À l'entrée du chantier, examiner une plaque à demi recouverte puis parler à Marin. Ce sont les noms de l'équipe de remise en état, pas un mémorial de catastrophe.

**Marin :** « La plaque a changé de place pendant les travaux. L'archive conserve les noms complets. On pourrait la remettre sans écorcher ceux qui étaient là. »

Le joueur demande à Élise une copie du registre, compare deux initiales et la date, puis rapporte la copie. Aucune ancienneté héroïque n'est inventée. L'équipe fixe la plaque à côté du passage sûr.

**Marin, clôture :** « On voit surtout la pierre. Il faut parfois un nom pour se souvenir du travail. »

**États.** `register_read`, `names_checked`, puis `restored_by_team`. **Récompense :** annotation « Les mains du chantier ». **Annexe :** renfoncement d'entrée ; aucun fossile offert.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Les noms sur la plaque » | « Consulter le registre de l'ancienne équipe avec Élise. » | « La date et les initiales de la plaque sont encore lisibles. » | « En cours » |
| Même titre | « Rapporter les noms vérifiés à Marin. » | « Le registre confirme l'équipe de remise en état. » | « À rendre » |
| Même titre | « La plaque a retrouvé un emplacement lisible. » | « Les noms ont été recopiés sans modification. » | « Terminé » |

#### C3Q2 — La caisse sans destination

**Déclenchement naturel.** Dans l'espace public des livraisons, une employée cherche une consigne sur une caisse non ouverte. Parler avec elle découvre la quête ; le joueur ne fouille pas les envois.

**Employée :** « Le client a annulé l'installation. Le matériel est revenu, mais pas la consigne de retour. Il faut demander avant de le remettre dans le circuit. »

Élise retrouve le numéro de dossier. Le contremaître confirme que cette caisse n'a jamais été installée. Le joueur revient à l'employée, qui la place en réserve de contrôle. Son contenu n'est pas le fragment extraterrestre ; aucune révélation future n'y est cachée.

**Employée, clôture :** « Elle attendra ici. Cette fois, on sait pourquoi elle n'est pas partie. »

**États.** `file_matched`, `unused_confirmed`, puis `returned_to_store`. **Récompense :** historique d'acheminement consultable. **Annexe :** magasin de livraison ; pas de cadeau ni appropriation des pièces.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « La caisse sans destination » | « Retrouver le dossier du retour avec Élise. » | « Le numéro de transport est encore lisible. » | « En cours » |
| Même titre | « Faire confirmer l'absence d'installation par Marin. » | « Le dossier mentionne une annulation. » | « En cours — confirmation » |
| Même titre | « Donner la consigne vérifiée à l'employée. » | « Le matériel doit rejoindre la réserve de contrôle. » | « À rendre » |
| Même titre | « La caisse est conservée avec son historique. » | « Aucun matériel n'a été remis en circulation sans contrôle. » | « Terminé » |

#### C3Q3 — Une mesure pour demain

**Déclenchement naturel.** Après la mise en sécurité du chantier, Timmy observe deux repères dans une petite annexe extérieure. La discussion principale peut avoir eu lieu sans cette quête.

**Timmy :** « Si l'on repasse dans un mois, comment saura-t-on que ce lieu a changé ? Je voudrais laisser un relevé qui ne dépende pas de ma mémoire. »

Le joueur note avec lui une distance entre deux points stables et une légende de croquis. Il demande ensuite à Marin si le point choisi restera accessible aux ouvriers. Le premier emplacement envisagé est trop proche d'un stockage ; un second convient. La correction est une discussion, pas un échec caché.

**Timmy :** « Je pensais surtout au prochain voyageur. Marin a pensé à ceux qui travaillent ici chaque jour. Je vais l'ajouter au dessin. »

**États.** `stable_points_read`, `legend_written`, `worker_review`, puis `record_left`. **Récompense :** double du relevé signé par Timmy et l'équipe ; aucune attente d'un mois réel. **Annexe :** repère de suivi du chantier, sans flag météorologique.

| Titre PokéNav | Objectif | Indices acquis | État |
| --- | --- | --- | --- |
| « Une mesure pour demain » | « Préparer un relevé reproductible avec Timmy. » | « Deux points stables et une légende permettront de le relire. » | « En cours » |
| Même titre | « Demander à Marin de vérifier l'emplacement. » | « Le relevé doit rester utilisable pendant les travaux. » | « À conclure » |
| Même titre | « Le relevé a été laissé à l'équipe du chantier. » | « Un double signé reste au carnet. » | « Terminé » |

### Sortie et reprise du chapitre 3

Garde proposée : `C3_READY = a2.m2 && briefing && delivery && limiter_plan && amendment && site_safe && support_plate && command_cable && local_scale && iris_field_sheet && local_mode && controlled_result && risk_note && public_review && suspension_local`. `a2.m3` exige cette garde et la victoire contre Roxanne, jamais le seul badge Roche original. Les trois secondaires restent hors garde.

## Matrice de continuité à transmettre à l'intégration

| Situation | Comportement narratif exigé | Limite de cette rédaction |
| --- | --- | --- |
| Pilote rapporté avant installation des chapitres | Commencer C1.1 sans nouvelle récompense ni nouveau réglage de vannes | Migration et lecture des états à qualifier |
| Joueur va d'abord à Clémenti ou utilise Vol | Rendez-vous conditionné au briefing ; exploration originale libre | Aucun warp ni flag natif écrit ici |
| Joueur visite le second site en premier | Même qualité d'information ; comparaison seulement après les deux | Parcours explicités, pas testés en jeu |
| Défaite ou sortie entre deux observations | Garder les preuves apprises ; rappeler la pièce restante | Atomicité, ancre de soins et retour à tester ailleurs |
| Refus d'une demande facultative | Pas d'entrée de quête acceptée ; nouvelle proposition possible | Présence des PNJ à stabiliser dans le graphe |
| Secondaire terminée après M3 | Remise unique et réplique adaptée au travail déjà accompli | Ne pas supprimer l'annexe dans une variante ultérieure |
| Rapport relu ou arène revisitée | Résumé, aucun badge ni annotation supplémentaire | Politique de revanches à spécifier séparément |
| Jour/nuit, saison, météo ou équipe changés | Mêmes preuves obligatoires et sorties disponibles | Variantes d'ambiance possibles, pas de verrou temporel |
| Sauvegarde originale ou état Extended inconnu | Ne pas inventer `P_REPORTED`, preuves ou badges | Refus/migration sûre selon architecture qualifiée |

## Vérification de rédaction

**FAITS vérifiés dans les sources.** Le pilote V2 comporte Rosyères, le sigle, le rapport à Seko et une annotation unique ; aucun badge. Les chapitres rédigés démarrent après ce rapport. L'ordre Norman → Bastien → Roxanne suit les trois premières phases proposées par la bible. Les récompenses nouvelles de ces textes sont documentaires ou liées au circuit de maîtrise ; aucune obtention Pokémon, forme, évolution ou capacité nouvelle n'est prescrite.

**RECOMMANDATION.** Valider le rythme en lecture avec les futurs plans, puis découper en boîtes FR. Les gardes sont une proposition explicite, pas du code ni une preuve de persistance. Contrôles de sauvegarde, géographie, rendu, combats et durée : **NOT MEASURED**. Aucun test de code requis ou exécuté pour cette rédaction.
