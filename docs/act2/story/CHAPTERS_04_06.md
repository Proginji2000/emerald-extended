# Acte II — Chapitres 4 à 6

Texte original français, 3 décembre 2026. **STATUS : proposition narrative ; intégration non qualifiée.** La [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md) prime. Continuité : [trame](ACT2_OUTLINE.md), [chapitres 1–3](CHAPTERS_01_03.md), [voix](CAST.md), [révélations](REVEALS.md). Suite : [chapitres 7–8](CHAPTERS_07_08.md). Catalogue : [secondaires](SECONDARY_QUESTS.md).

## Conventions communes et ordre libre

**FAIT documentaire.** Après M3, les deux enquêtes de montagne et d'électricité s'ouvrent ensemble. M4 précède M5. M5 ouvre l'enquête météo et les préparatifs logistiques d'Algatia. Aucun des services rendus ne remet un badge sans victoire d'arène.

**PROPOSITION.** Horizon, Aster, Iris, les nouveaux PNJ, lieux et intitulés de maîtrise restent des noms proposés. `{RIVAL}` désigne Flora ou Brice. Les dialogues sont originaux. Les mentions de production et les noms `a2.*` ne sont pas du texte de jeu ni des flags natifs alloués. Les règles de preuves, de remise unique et de rendez-vous des chapitres 1–3 s'appliquent ici. Un résumé ne remplace jamais ses preuves sources.

Les parcours nouveaux sont des besoins à qualifier sur les cartes. Les routes vanilla restent disponibles. Les liaisons locales nécessaires proposent gratuitement aller, retour et soins, même sans CS dans l'équipe. Vol ne valide aucune enquête. Les protections requises sont prêtées sur place. Défaite, sortie, heure, saison et météo ne retirent aucune observation. Les données indispensables sont conservées dans les registres ou produites par un essai annoncé, sans attente réelle. Aucun niveau sauvage ne suit le palier des dresseurs.

## Chapitre 4 — La chaleur des abris

### Situation, enjeu et parcours

Une déviation proposée entre les secteurs des routes 113–114 et les accès de Vermilava sert aux équipes de montagne. Elle ne constitue pas un tunnel direct géographiquement validé. Le hameau des Cendres désigne un refuge de travail, pas une nouvelle ville imposée. Les habitants veulent savoir où attendre et par où rentrer. Certains remercient Horizon pour une première intervention. D'autres ont reçu des alarmes sans explication.

**Objectif principal.** Recouper l'historique des purges, obtenir un arrêt local sûr, puis M4. **Objectif hors combat.** Reconnaître deux accès et répartir les groupes entre des abris dont le retour a été vérifié. **Personnages centraux.** Adriane, Timmy, Iris, Max, deux anciens membres Magma, Pierre en consultation et personnel du refuge.

Parcours : briefing à Vermilava → deux reconnaissances en ordre libre → plan d'abri → inspection accompagnée → arrêt local et contrôle → synthèse → épreuve d'Adriane. Les témoins Magma ne détiennent ni accès exclusif ni preuve irremplaçable.

### C4.1 — Un abri ne suffit pas

**Déclencheur.** Parler à Adriane avec M3. Choix : **« Les accès » / « Les alarmes » / « Plus tard. »** Les deux premières réponses proposent l'enquête entière ; confirmation volontaire avant découverte de C4-M.

Une employée du refuge a dressé deux colonnes : places disponibles et personnes attendues. La seconde comporte encore des blancs.

**Adriane :** « On m'a demandé d'ouvrir un refuge. Je veux aussi savoir qui peut l'atteindre. »

**Employée :** « Le groupe du chantier connaît la montée. Les livreurs arrivent de l'autre côté. Si je leur donne le même panneau, certains tourneront en rond. »

**Timmy :** « J'ai commencé par le trajet des livreurs. Je peux vérifier sa sortie pendant que tu regardes l'autre accès. »

**Adriane :** « Propose ton chemin. Nous le lirons ensemble avant de faire partir qui que ce soit. »

Le prêt de protection est confirmé par l'équipe. Il est lié à l'accompagnement de chantier, sans nouvel objet tenu ou bonus de combat. **État.** `a2.c4.done.briefing`, `a2.c4.done.protection_available`. Reprise : « Les deux accès sont indiqués au refuge. Aucun groupe ne part avant le contrôle du retour. »

### C4.2A — Les traces du premier essai

**Déclencheur.** Avec l'équipe habilitée, lire la fiche de purge et examiner les marques à la sortie haute. L'accompagnement dispose dès l'entrée d'un retour gratuit.

**Ancienne membre Magma :** « La première fois, la rigole a tenu. J'étais ici. Je ne dirai pas le contraire parce que le matériel porte leur nom. »

**Narration :** « Une marque ancienne reste sous le seuil d'abri. Le registre associe cette purge à un essai Horizon. Une mesure prise avant l'essai figure sur la page précédente. »

Le joueur compare **avant / essai / contrôle aval**. La fiche du responsable local décrit un débordement mineur évité ; une copie du poste aval confirme qu'il n'a pas reçu de surcharge lors de cet essai. Le succès est local et documenté, sans prouver que toute intervention Horizon protège la région.

**Iris :** « Le premier compte rendu est complet. C'est sur celui-là que j'ai fondé mon résumé. Regardons aussi ceux qui ont suivi. »

**État.** `a2.c4.known.first_trial`, `a2.c4.known.high_marks`, `a2.c4.known.downstream_check`. Le témoignage est attribué séparément. Si le joueur le conteste, l'employée indique les registres ; aucune confiance imposée envers Magma.

### C4.2B — Le chemin de la relève

**Déclencheur.** Rejoindre Timmy sur le second accès, après le briefing. Il montre trois points : un panneau bas, un couvert stable et le raccord au trajet de retour.

**Timmy :** « Le chemin court passe devant une sortie chaude. J'ai cherché un retour qui ne la traverse pas deux fois. »

Inspecter les trois points, puis demander confirmation au responsable local. Si C1Q3 ou C3Q3 est terminée, Timmy ajoute : « J'ai laissé la légende avec le dessin. » Sinon : « Le dessin sera laissé ici. On doit pouvoir le lire sans moi. » Aucune variante n'accorde de preuve supplémentaire.

Une habitante décrit une alarme ultérieure. Le joueur lit le registre de permanence à côté d'elle.

**Habitante :** « Nous sommes montés. Puis la fiche a changé de catégorie. Personne n'est venu nous expliquer pourquoi. »

**Texte nouveau du registre :** « Signal local élevé. Classement ultérieur : redistribution admise. Consigne d'abri maintenue sans détail transmis aux riverains. »

**État.** `a2.c4.done.second_access_checks={sign,shelter,return}`, `a2.c4.known.later_alarm`, `a2.c4.known.reclassification`. Le responsable signe le contrôle de sortie. L'état `second_access_verified` exige les trois repères et sa validation.

### C4.3 — Des places pour des personnes

**Déclencheur.** Deux accès vérifiés : les marques hautes et le contrôle aval de C4.2A, plus `second_access_verified`. Revenir au tableau du refuge.

Deux groupes sont à répartir : ouvriers déjà sur le versant haut et livreurs au départ bas. Les fiches donnent pour chaque abri une capacité et un retour. Le joueur associe les groupes aux abris, puis désigne leur point de rassemblement. Le bon plan évite la sortie chaude et respecte les capacités. Les valeurs concrètes attendent le plan de carte ; aucune arithmétique cachée.

**Adriane, proposition incomplète :** « Ils tiennent dans l'abri. Maintenant, montre-moi comment ils en repartent. » Aucun groupe n'est envoyé sur une mauvaise route.

**Employée, plan correct :** « Je garde les noms et les étapes ensemble. La personne de relève saura qui manque à l'appel. »

**Timmy :** « Je peux conduire les livreurs jusqu'au couvert. Le responsable prendra le groupe à l'arrivée. »

Adriane vérifie le relais et donne son accord. Une ellipse montre l'arrivée puis le contrôle du retour. Timmy ne reçoit ni permission de voyager en général ni badge par association au joueur.

**État.** `a2.c4.done.shelter_plan`, puis `a2.c4.done.return_open` et `a2.c4.done.groups_checked`. Les habitants restent ensuite au refuge ou à leur poste sûr ; aucun sauvetage sous chronomètre.

### C4.4 — Ce que Max reconnaît

**Déclencheur.** Après le plan validé, lire avec Max et l'équipe les relevés d'entretien de l'annexe. Pierre est joint pour la comparaison des pièces, sans apparaître simultanément ailleurs.

**Max :** « Cette coupe est issue de nos anciens relevés. Elle décrivait le terrain. Elle ne demandait pas ce réglage. »

Choix : **« Le terrain a-t-il changé ? » / « Que manque-t-il à votre coupe ? »**

**Max :** « Les usages actuels. Ces abris n'y figurent pas. Une coupe exacte ne dit pas qui attend au-dessus. »

Le joueur examine **l'issue de purge**, **la limite de charge**, **la fiche de commande**. Le modèle de pièce relie l'installation à C3. Les alarmes originales, conservées sur place, contredisent le résumé rassurant envoyé après le premier essai.

**Iris :** « J'ai transmis le bon résultat. Je n'ai pas demandé les pages suivantes avant de le résumer. Gardons mon envoi avec elles. »

**Pierre :** « On peut reconnaître le premier succès et demander l'arrêt de ce nouvel essai. Les conditions ont changé. »

**État.** `a2.c4.known.inspection={outlet,load,command}`, `a2.c4.known.max_limits`, `a2.c4.known.iris_summary`. Les documents techniques corroborent Max. Sa parole seule ne valide pas l'inspection et ne l'absout pas de l'Acte I.

### C4.5 — Arrêter sans tout envoyer plus bas

**Déclencheur.** Plan d'abri, retour ouvert, groupes contrôlés et inspection complète. La procédure locale du chantier permet d'interrompre le nouvel essai en gardant la purge et le contrôle aval.

**Adriane :** « Les gens sont au bon endroit. L'équipe peut arrêter l'essai. Nous lirons les deux repères avant de dire que c'est fini. »

Choix : **« Confirmer l'arrêt local » / « Relire les étapes » / « Plus tard. »** Le joueur surveille le repère haut ; l'équipe aval renvoie sa mesure. Une ellipse représente l'intervention professionnelle. Aucun geste industriel réel n'est décrit.

**Narration :** « La commande distante du site est suspendue. La purge garde sa marge. Le relevé aval ne montre pas de report de charge dans le contrôle prévu. »

**Adriane :** « Ici, nous pouvons rentrer. Pour les autres sites, il reste du travail. »

La lecture des deux résultats engage `a2.c4.done.local_stop_verified`. La synthèse acquiert `a2.c4.done.synthesis` et transmet le registre à Seko et Marc avant l'arène. Elle conserve succès, alarmes, reclassement et limites du témoignage de Max.

Si C5 est déjà enquêté : **« Voltère a reçu nos alarmes. Il pourra les mettre en regard de la dérivation que tu as trouvée. »** Sinon : **« Voltère cherche ce qui alimente ces commandes. Tu peux reprendre cette piste après l'épreuve. »** Aucune révélation sur le fragment, la rétroaction régionale ou Éternara.

### C4.6 — Maîtrise : Sang-froid

**Déclencheur.** Synthèse, arrêt local vérifié et M3. L'épreuve revue d'Adriane garde l'identité de son arène ; équipes et énigme restent à spécifier.

**Avant combat :** « Garde ton élan. Mais laisse-toi encore le temps de voir ce qui change. »

**Après défaite du joueur :** « Le refuge fonctionne toujours. Reviens quand tu voudras essayer une autre approche. »

**Après victoire :** « Tu as su agir sans envoyer les autres à l'aveugle. Voici le badge de maîtrise Sang-froid. »

La remise unique engage `a2.m4`, `a2.c4.done.report`, l'annotation du registre et la clôture de C4-M. Aucun effet CS, obéissance ou résistance à la chaleur. La déviation devient un passage ordinaire sous réserve de sa qualification.

**Timmy, sortie :** « J'ai donné mon croquis à la relève. Je peux continuer mon propre parcours maintenant. »

### Carnet principal C4-M — « La chaleur des abris »

| Déclencheur | Objectif affiché | Indice acquis | État affiché |
| --- | --- | --- | --- |
| Briefing accepté | « Reconnaître les deux accès du refuge. » | « Chaque groupe doit disposer d'un retour. » | « En cours — accès » |
| Un accès complet | « Vérifier l'autre accès et ses repères. » | « Les observations déjà recueillies sont conservées séparément. » | « En cours — comparaison » |
| Deux accès complets | « Répartir les groupes avec Adriane. » | « Les capacités et les retours figurent sur les fiches. » | « En cours — abris » |
| Groupes contrôlés | « Examiner le montage et les alarmes avec l'équipe. » | « Le premier essai et les alarmes suivantes n'ont pas eu le même résultat. » | « En cours — registre » |
| Inspection complète | « Confirmer l'arrêt local, puis lire les deux contrôles. » | « Une coupure brutale peut déplacer la charge. » | « En cours — arrêt » |
| Contrôles lus | « Présenter le registre complet à Adriane. » | « L'essai local est arrêté sans surcharge aval constatée au contrôle. » | « À rendre — synthèse » |
| Synthèse | « Relever l'épreuve d'Adriane. » | « Les alarmes ultérieures avaient été reclassées. » | « En cours — maîtrise » |
| M4 remise | « Poursuivre ou conclure l'enquête électrique à Lavandia. » | « Le refuge et le retour sont opérationnels. » | « Terminé — abris ouverts » |

### Secondaires et annexes du chapitre 4

#### C4Q1 — La réserve du refuge

**Déclenchement naturel.** Parler à l'intendante devant les caisses après C4.1. **Intendante :** « J'ai de quoi accueillir la relève. Je dois savoir ce qui est déjà promis aux ouvriers. Tu veux m'aider à compter ? » Accord ou « Plus tard » ; aucun don demandé au joueur.

Comparer deux inventaires autorisés, puis demander aux responsables combien de lots sont réservés. La réserve couvre les besoins ; il faut corriger la fiche, pas acheter des objets. **Clôture :** « Nous en avions assez. Nous n'avions pas compté les mêmes personnes. »

**États.** `inventories={shelter,worksite}`, `needs_confirmed`, puis rapport. **Récompense :** annotation « Une place à la relève ». Aucun objet ni avantage de combat. L'abri principal fonctionne sans cette quête.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Comparer les inventaires avec leurs responsables. » | « Certains lots sont déjà réservés. » | « En cours » |
| « Rapporter les besoins confirmés à l'intendante. » | « La réserve suffit après correction des doublons. » | « À rendre » |
| « La réserve et la relève utilisent la même fiche. » | « Personne n'a eu à fournir ses propres provisions. » | « Terminé » |

#### C4Q2 — Des lunettes à rendre

**Déclenchement naturel.** Examiner l'étui du vestiaire, puis parler à l'employé. Ce matériel appartient au chantier. **Employé :** « Une marque est gravée sur la branche. Deux équipes utilisent le même modèle. Je préfère demander. »

Consulter le registre de prêt, demander au propriétaire de décrire la marque, puis prévenir l'employé. Il rend lui-même les lunettes. Une erreur de nom propose de vérifier, sans confisquer l'étui. **Clôture :** « Elles retrouvent la bonne tête. Et notre registre, la bonne ligne. »

**États.** `loan_read`, `owner_confirmed`, puis `returned_by_staff`. **Récompense :** fiche de prêt corrigée consultable. Ces lunettes ne sont pas les Lunettes Sable vanilla et ne conditionnent aucune protection principale.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Identifier le propriétaire avec le registre de prêt. » | « Une marque distingue les lunettes. » | « En cours » |
| « Donner la confirmation à l'employé du vestiaire. » | « Le propriétaire a décrit la marque. » | « À rendre » |
| « Les lunettes ont été rendues par le chantier. » | « Le prêt est régularisé. » | « Terminé » |

#### C4Q3 — La voix sous la cendre

**Déclenchement naturel.** Une ancienne membre Magma demande à parler à l'écart, sans récompenser le silence. **Ancienne membre :** « J'ai écrit à quelqu'un que nous avons forcé à quitter son atelier. Je voudrais qu'elle puisse lire ma lettre. Elle ne me doit pas de réponse. »

Demander au destinataire s'il accepte de recevoir la lettre. Il la prend sans l'ouvrir devant le joueur. Rapporter seulement cette remise ; aucune option ne force un pardon ou une rencontre. **Destinataire :** « Je lirai quand je le voudrai. C'est tout ce que je peux promettre. »

**États.** `delivery_consent`, `letter_delivered`, puis retour à l'autrice. **Récompense :** annotation « Un message remis ». Ni réputation collective ni absolution ; l'histoire principale ne dépend pas du contenu de la lettre.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Demander au destinataire s'il accepte la lettre. » | « La remise n'exige aucune réponse. » | « En cours » |
| « Confirmer la remise à son autrice. » | « Le destinataire choisira quand la lire. » | « À rendre » |
| « La lettre a été remise sans réponse imposée. » | « Aucun pardon n'a été demandé au nom du joueur. » | « Terminé » |

### Sortie et reprise du chapitre 4

Garde proposée : `C4_READY = a2.m3 && briefing && protection_available && first_trial && high_marks && downstream_check && second_access_verified && later_alarm && reclassification && shelter_plan && return_open && groups_checked && inspection_complete && max_limits && iris_summary && local_stop_verified && synthesis`. Les noms sans préfixe désignent les états C4 ci-dessus ; `inspection_complete` exige les trois inspections. M4 exige cette garde et la victoire de maîtrise. Aucune secondaire n'y entre. Une reprise propose le contrôle ou le dossier restant. Les preuves C5 anticipées restent acquises.

## Chapitre 5 — À qui va la lumière

### Situation, enjeu et parcours

Une équipe de maintenance de la route 111 a signalé une consommation inexpliquée. Voltère ouvre l'examen d'une annexe proposée de New Lavandia. La demande vanilla concernant New Lavandia, son générateur et sa récompense conserve ses propres états. Ce chapitre ne la rejoue pas, ne la valide pas et ne prélève pas sa récompense.

**Objectif principal.** Documenter la dérivation cachée, l'isoler sans interrompre les services essentiels et obtenir M5. **Objectif hors combat.** Tracer les destinations, annoncer une relève d'alimentation, puis contrôler la continuité. **Personnages centraux.** Voltère, Pierre, `{RIVAL}`, Arthur, Iris, techniciens ; Timmy transmet un relevé de terrain.

Parcours : Lavandia → registre de la route 111 et annexe, en ordre libre → plan de continuité → intervention autorisée → dossier contradictoire → M5 après M4. Un schéma à connexions sert d'énigme ; on ne refait ni les vannes du pilote ni un simple jeu de boutons d'arrêt général.

### C5.1 — Une ville ne s'éteint pas d'un geste

**Déclencheur.** Parler à Voltère avec M3. Choix : **« Examiner les demandes » / « Voir les destinations » / « Plus tard. »** Les deux premières réponses ouvrent les mêmes deux pistes après accord et découvrent C5-M.

**Voltère :** « Une panne, cela se voit. Une demande rangée dans la mauvaise colonne, beaucoup moins ! »

Il replie son plan pour montrer seulement la zone d'étude.

**Voltère :** « Nous allons suivre les lignes. Les soins, les communications et la relève du quartier restent alimentés. Le reste attendra notre accord. »

**Pierre :** « Le schéma de Devon décrivait un appareil. Ici, nous cherchons ce qu'il consomme et ce qu'il relie. »

**État.** `a2.c5.done.briefing`. Aucune Clé Sous-Sol native créée. L'accès accompagné de l'annexe relève de ce briefing, avec retour gratuit ; il ne modifie aucun verrou vanilla.

### C5.2A — La colonne de maintenance

**Déclencheur.** Lire avec la technicienne les bons de demande et le relevé de charge à son poste proposé près de la route 111.

**Technicienne :** « Le total est juste. Le nom de la destination ne l'est pas. Ces heures ne correspondent à aucune maintenance chez nous. »

**Narration :** « Une annexe Horizon demande une puissance régulière sous la rubrique “maintenance locale”. Un relevé indépendant montre les mêmes appels hors des interventions annoncées. »

`{RIVAL}` compare les heures aux impulsions déjà connues. Il conserve les feuilles séparées.

**{RIVAL} :** « Nous savons quand le courant part. Pour savoir ce qu'il commande, il faut encore suivre la ligne. »

Arthur présente un journal de navigation. Son premier résumé omet des appels d'énergie liés à ses anciens équipements.

**Arthur :** « Mes gens relevaient déjà ces variations en mer. Tout n'a pas commencé avec leurs boîtiers. »

Choix : **« Lire la page entière » / « Demander le contrôle de Maëlle »**. Les deux pièces restent nécessaires et consultables. La copie du journal, autorisée par Arthur, est comparée à une copie du registre maritime reçue de Maëlle dans la scène ; aucune attente réelle.

**Arthur, après comparaison :** « Cette ligne-là était à nous. Je l'avais laissée hors du résumé. Gardez-la. Elle évitera de leur attribuer ce que nous avons fait. »

**État.** `a2.c5.known.requests`, `a2.c5.known.load_log`, `a2.c5.known.maritime_crosscheck`. Les pièces contemporaines prouvent la dissimulation Horizon sans faire d'Arthur une source innocente ou indispensable à croire sur parole.

### C5.2B — Les destinations derrière le mur

**Déclencheur.** Entrer avec le technicien dans l'annexe après le briefing. Il indique le poste de sortie avant l'observation.

Trois plaques sont inspectables : **services du quartier**, **réserve de relève**, **coupleur expérimental**. Les câbles se lisent par motifs et noms, jamais seulement par couleurs. L'observation s'effectue à distance des installations actives.

**Narration :** « La dérivation dessert un coupleur Horizon. Une commande commune part vers plusieurs stations. Elle ne sert pas au seul éclairage de l'annexe. »

**Technicien :** « La réserve peut porter les services pendant notre intervention. Elle ne doit pas servir à prolonger l'essai. »

**Pierre :** « Copions les destinations lisibles. Les branches non identifiées resteront en pointillé. »

**État.** `a2.c5.known.destinations={services,reserve,coupler}`, `a2.c5.known.common_command`. Le schéma reste partiel. Il n'indique ni un centre à Éternara ni l'origine de la référence. Le joueur peut repartir vers la montagne sans perdre ces lectures.

### C5.3 — La lumière pendant les travaux

**Déclencheur.** Relevés C5.2A et C5.2B complets. Au tableau, associer chaque service à une alimentation, puis choisir le moment de l'isolement sur une séquence de fiches.

Les fiches portent **prévenir les postes / confirmer la relève / isoler l'essai / contrôler les services**. La relève doit être confirmée avant l'isolement. L'annonce précède les manœuvres. Les services restent liés à une source à chaque étape ; les mots et les connexions rendent la solution lisible sans savoir électrique extérieur.

**Voltère, si la relève manque :** « Cette ligne disparaît ici. Qui prend le service pendant ce temps ? Reprenons la fiche précédente. »

Une erreur ne coupe rien. « Relire le plan » laisse les connexions déjà tracées. Le joueur confirme le plan ; le technicien l'exécute dans une ellipse, puis le joueur parle aux trois responsables : soins, communications et quartier.

**Responsable des soins :** « Nous avons reçu l'annonce. Le service n'a pas été interrompu. Je te donne notre contrôle, pas une impression depuis la fenêtre. »

**État.** `a2.c5.done.continuity_plan`, `a2.c5.done.trial_isolated`, `a2.c5.done.services_checked={care,communications,district}`. La dérivation ne se réactive pas quand le joueur sort. La continuité est prouvée après l'intervention, jamais déduite du seul bon choix au tableau.

### C5.4 — Une demande restée sans suite

**Déclencheur.** Retour à Voltère avec les trois contrôles. Iris apporte sa demande de publication et la réponse reçue de la direction.

**Iris :** « J'ai demandé que nos données accompagnent les décisions. Voici ma demande. Voici ce qu'on m'a répondu. »

**Texte nouveau de la réponse :** « Diffusion des relevés bruts suspendue. Utiliser la synthèse de direction jusqu'à validation du programme. »

**Pierre :** « Nous conserverons les deux lettres, avec les mesures que la synthèse ne montre pas. »

**Iris :** « Je prépare aussi les alertes techniques. Elles ne sont pas toutes dans ce dossier. Je ne veux plus vous faire prendre un résumé pour l'ensemble. »

Timmy transmet un relevé de terrain de son itinéraire, sans annoncer une victoire du joueur comme la sienne.

**Timmy :** « Mon contrôle rejoint celui du poste de quartier. Je poursuis mes épreuves de mon côté. Gardez ma légende avec la mesure. »

Si M4 manque : **Voltère :** « Notre dérivation est isolée. Adriane a encore besoin du dossier des abris. Je garde ton résultat ; nous ne referons pas les travaux à ton retour. » Si M4 existe, la synthèse commune est proposée immédiatement.

**État.** `a2.c5.known.publication_request`, `a2.c5.known.publication_refusal`, `a2.c5.done.inquiry_complete`. Cette scène établit une rétention de données ; la preuve du maintien conscient d'un réglage régional instable attend C6.

### C5.5 — Les stations qui ne répondent plus

**Déclencheur.** `inquiry_complete`, M4 et rapport C4. Aucun besoin de revisiter les plaques ou de répéter la coupure.

**Voltère :** « Le premier essai, les alarmes et la consommation : nous avons maintenant les trois feuilles. Nous savons qu'une commande part vers plusieurs sites. »

**{RIVAL} :** « Cela ne dit pas encore si elle les stabilise ensemble ou si elle aggrave leur réponse. L'Institut Météo peut comparer des stations qui ne dépendent pas du même appareil. »

**Pierre :** « Je transmets ce schéma à Marc. Les équipements de la Ligue seront examinés aussi. Ce n'est pas encore la preuve d'une installation centrale. »

Sur la copie, les stations forestières continuent de recevoir des ordres mais ne renvoient plus leurs données au laboratoire. Cette absence est consignée ; personne ne la remplace par un résultat inventé.

**État.** `a2.c5.done.synthesis`, `a2.c5.known.forest_gap`, ouverture de l'épreuve M5. Marc accuse réception du dossier et demande l'état des installations de la Ligue ; le gel régional des essais vient à la preuve C6.

### C5.6 — Maîtrise : Continuité

**Déclencheur.** M4, synthèse et services contrôlés. L'arène revue garde Voltère comme champion.

**Avant combat :** « Un bon relais permet au suivant d'agir. Voyons comment ton équipe passe la main ! »

**Après défaite du joueur :** « La relève n'a pas lâché pendant ton combat. Soigne ton équipe ; nous reprendrons ici. »

**Après victoire :** « Tu as changé d'appui sans perdre le fil. Voici le badge de maîtrise Continuité. »

Remise unique : `a2.m5`, `a2.c5.done.report`, schéma partiel et clôture de C5-M. Aucun don de CT, CS, Pokémon ou nouvelle récompense de New Lavandia vanilla.

### Carnet principal C5-M — « À qui va la lumière »

| Déclencheur | Objectif affiché | Indice acquis | État affiché |
| --- | --- | --- | --- |
| Briefing accepté | « Comparer les demandes de la route 111 et les destinations de l'annexe. » | « Les services essentiels doivent rester alimentés. » | « En cours — deux relevés » |
| Un lot complet | « Compléter l'autre relevé. » | « Le dossier distingue consommation et destination. » | « En cours — comparaison » |
| Deux lots complets | « Préparer la continuité avec Voltère. » | « Une réserve peut assurer la relève avant l'isolement. » | « En cours — plan » |
| Plan exécuté | « Contrôler les soins, les communications et le quartier. » | « La dérivation expérimentale est isolée. » | « En cours — services » |
| Trois contrôles | « Lire les courriers apportés par Iris. » | « Les contrôles confirment la continuité des services. » | « À rendre — dossier » |
| Dossier complet sans M4 | « Conclure l'enquête des abris avec Adriane. » | « Voltère conserve les travaux déjà accomplis. » | « En cours — rapprochement » |
| Dossier et M4 | « Rapprocher les deux enquêtes avec Voltère. » | « La consommation est dissimulée dans la maintenance. » | « À rendre — synthèse » |
| Synthèse | « Relever l'épreuve de Voltère. » | « Les commandes forestières ne fournissent plus leurs retours au laboratoire. » | « En cours — maîtrise » |
| M5 remise | « Rejoindre l'Institut Météo. » | « Le schéma partiel est transmis aux responsables du circuit. » | « Terminé — continuité assurée » |

### Secondaires et annexes du chapitre 5

#### C5Q1 — L'enseigne éteinte

**Déclenchement naturel.** Une artisane à Lavandia explique pourquoi son enseigne reste éteinte après la maintenance principale. **Artisane :** « Je peux fermer pendant une relève. Je voudrais prévenir mes clients avant. » L'accord ouvre la demande, sans payer une réparation.

Comparer deux fiches de fréquentation avec l'artisane, choisir un créneau narratif, puis prévenir la relève. « Pendant la livraison » suscite une correction expliquée ; « Après la fermeture annoncée » convient. Une ellipse permet la maintenance sans attendre l'heure réelle. **Clôture :** « La prochaine personne trouvera la porte fermée, et saura quand revenir. »

**États.** `schedules_read`, `slot_agreed`, `notice_confirmed`. **Récompense :** annotation « Un horaire partagé ». Aucun rabais, objet ni changement de RTC.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Convenir d'un créneau avec l'artisane. » | « Les livraisons doivent garder leur accueil. » | « En cours » |
| « Confirmer l'annonce à la relève. » | « L'intervention suivra la fermeture annoncée. » | « À conclure » |
| « L'enseigne fonctionne après la relève prévue. » | « Aucun temps réel n'a dû s'écouler. » | « Terminé » |

#### C5Q2 — La pompe du jardin

**Déclenchement naturel.** Sur la route 111, parler au jardinier devant une conduite de jardin distincte des circuits principaux. **Jardinier :** « Mon schéma se termine au mur. Celui de l'atelier commence derrière. Nous pourrions les regarder ensemble. »

Lire les deux plans autorisés, identifier le raccord de jardin, puis demander au technicien de valider la dérivation. Il réalise l'essai manuel consigné, sans pluie obligatoire. Une proposition branchée sur les soins est refusée avant exécution.

**États.** `plans={garden,workshop}`, `junction_identified`, `technician_test`. **Récompense :** dessin de la conduite corrigé, sans baie, CS ou cadeau Pokémon. **Clôture :** « Nous arroserons avec un plan qui va jusqu'au bout. »

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Comparer les deux plans du jardin. » | « Le raccord est documenté des deux côtés du mur. » | « En cours » |
| « Faire vérifier la dérivation par le technicien. » | « Le jardin possède une ligne distincte des soins. » | « À conclure » |
| « Le plan et l'essai de la pompe concordent. » | « La conduite est identifiée pour l'entretien. » | « Terminé » |

#### C5Q3 — Trois batteries, trois usages

**Déclenchement naturel.** Un magasinier de l'annexe cherche les propriétaires de trois accumulateurs de chantier. **Magasinier :** « Ils se ressemblent. Les fiches de prêt donnent leurs usages. On ne les teste pas au hasard. »

Interroger les trois responsables de matériel, puis associer numéro, usage et destinataire sur le registre. Aucun accumulateur n'entre dans le Sac ; une permutation demande une vérification sans dégâts. **Clôture :** « Tout est revenu à son poste. J'ai ajouté les noms aux numéros. »

**États.** `owners={survey,lighting,workshop}`, `assignments_checked`, puis remise par le magasinier. **Récompense :** registre de prêt annoté. Ce matériel est distinct de la réserve principale.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Faire confirmer les trois prêts. » | « Chaque numéro correspond à un usage déclaré. » | « En cours » |
| « Reporter les correspondances au magasinier. » | « Les responsables ont confirmé leurs fiches. » | « À rendre » |
| « Les accumulateurs ont rejoint leurs responsables. » | « Les prêts restent consultables. » | « Terminé » |

### Rencontre facultative C5-A — Le carnet et l'équipe

Après C5.4, `{RIVAL}` propose un combat amical dans un espace adapté : **« J'ai beaucoup fait travailler mon carnet. Mon équipe aimerait participer aussi. Tu veux essayer ? »** Choix **« Combattre » / « Se préparer » / « Plus tard »**. Victoire ou défaite n'accorde ni preuve, ni badge, ni objet unique. L'entrée facultative n'apparaît qu'à la proposition ; elle se clôt après un combat achevé, quel que soit son résultat. Les revanches relèvent du système de dresseurs à qualifier, sans état d'histoire supplémentaire. Aucun combat de ce type pendant les secours finaux.

### Sortie et reprise du chapitre 5

`C5_INQUIRY = briefing && requests && load_log && maritime_crosscheck && destinations_complete && common_command && continuity_plan && trial_isolated && services_checked_complete && publication_request && publication_refusal && inquiry_complete`. Les ensembles complets exigent tous leurs membres. `C5_READY = a2.m4 && a2.c4.done.report && C5_INQUIRY && synthesis && forest_gap`. M5 exige la victoire contre Voltère et cette garde. Ni la quête vanilla de New Lavandia ni C5-A n'intervient. Si C5 est fait avant C4, seul le rapprochement C5.5 reste à jouer au retour.

## Chapitre 6 — Lire entre les pluies

### Situation, enjeu et parcours

L'Institut Météo ne reçoit plus certaines stations forestières. Les appareils ont cependant gardé leurs relevés locaux. Alizée organise une tournée des routes 119–120 avec retour à Cimetronelle. Les sentiers de canopée proposés ne remplacent ni les ponts ni les événements originaux de ces routes.

**Objectif principal.** Démontrer la rétroaction du réseau, publier les pièces contrôlables et obtenir M6. **Objectif hors combat.** Récupérer trois relevés indépendants, documenter leurs incertitudes et baliser leur accès. **Personnages centraux.** Alizée, Iris, Seko, `{RIVAL}`, personnel météo ; Pierre participe à la lecture des montages, Timmy apporte son propre contrôle.

Parcours : Institut → trois postes en ordre libre → sentier de retour → comparaison → publication et accusé de Marc → arène de Cimetronelle. Les préparatifs d'Algatia peuvent être faits en parallèle ; ils ne donnent pas l'interprétation du fragment.

### C6.1 — Ce qui reste dans les appareils

**Déclencheur.** Présenter le schéma obtenu avec M5 au personnel de l'Institut. Choix **« Les postes » / « Les relevés manquants » / « Plus tard »**, puis accord pour découvrir C6-M.

**Responsable météo :** « Le silence de la liaison ne veut pas dire que la forêt s'est arrêtée de changer. Les appareils gardent leurs propres pages. »

**Alizée :** « J'ai repéré un retour pour chaque poste. Tu peux choisir par lequel commencer. Ne prends pas un pont fermé pour gagner une minute. »

**{RIVAL} :** « Nous comparerons des mesures de même période. Et nous noterons les limites avant d'assembler les courbes. »

**État.** `a2.c6.done.briefing`. Les trois postes deviennent objectifs connus, pas toute la carte du réseau. Les données sont présentes quelle que soit la météo actuelle. La pluie donne des variantes descriptives sans déplacer les capteurs requis.

### C6.2A — Le poste sous les feuilles

**Déclencheur.** Avec le personnel, lire le registre manuel d'un poste bas de la route 119. Examiner son abri et sa fiche d'horloge.

**Observatrice :** « Les feuilles retiennent parfois l'eau. J'ai gardé cette différence dans mes notes. Elle ne suit pas les impulsions du boîtier. »

**Narration :** « Le relevé manuel indique les averses locales et sa marge de lecture. La fiche de contrôle permet de le situer dans la même période que les enregistrements instrumentaux. »

Choix : **« Garder aussi la marge » / « Ne prendre que la moyenne »**. Au second, `{RIVAL}` explique : **« La moyenne cache ce que l'observatrice ne pouvait pas distinguer. Ajoutons sa marge avant de comparer. »** Aucune mesure n'est détruite par le choix.

**État.** `a2.c6.known.low_record`, `a2.c6.known.low_context`. Un témoignage manuel n'est pas inférieur par principe à un appareil ; sa méthode et sa limite sont visibles.

### C6.2B — La station qui continue d'écrire

**Déclencheur.** Au poste de canopée proposé, relever les pages locales et la fiche des commandes reçues. L'équipe autorise la lecture, sans remise en marche de l'essai.

**Technicienne :** « Elle n'envoyait plus ses données. Elle recevait toujours le réglage commun. Regardez les deux registres : ils ne passent pas par la même liaison. »

**Narration :** « Après plusieurs ordres communs, l'écart de réponse augmente. La fiche d'entretien situe le remplacement du limiteur avant ces observations. »

**Iris :** « J'ai envoyé une alerte sur cet écart. Je vous donnerai la copie et la réponse à l'Institut. Je ne demande pas que vous me croyiez avant de lire les relevés. »

**État.** `a2.c6.known.canopy_record`, `a2.c6.known.command_history`, `a2.c6.known.canopy_context`. L'alerte n'est pas encore considérée lue. Le poste ne livre pas le nom de la référence du signal ; il montre une commande commune et des réponses locales de plus en plus contraintes.

### C6.2C — Une mesure venue de l'autre sentier

**Déclencheur.** Au rendez-vous de la route 120, Timmy présente un enregistreur indépendant confié par l'Institut. Lire le relevé, sa fiche de contrôle et le repère du trajet.

**Timmy :** « Je ne l'ai pas réglé sur leur appareil. Le personnel m'a donné cette fiche avant le départ. On peut comparer ce qu'il a réellement vu. »

**Responsable du poste :** « La vérification est notée ici. Nous avons conservé le décalage d'horloge, au lieu de déplacer les chiffres après coup. »

**Narration :** « Une station gardée en mode local retrouve sa marge entre deux variations. Une station couplée, sur la même période corrigée, revient vers le réglage commun et accentue l'écart suivant. »

**Timmy :** « Mon trajet était plus long. J'ai pu retrouver le poste sans demander qu'on vienne me chercher. Je laisse les repères à ceux qui reprendront la tournée. »

**État.** `a2.c6.known.independent_record`, `a2.c6.known.independent_context`. L'apport de Timmy est complet sans C1Q3 ni C3Q3. Le carnet n'en déduit pas encore seul une causalité régionale.

### C6.3 — Un sentier pour la prochaine lecture

**Déclencheur.** Trois relevés et leurs contextes acquis. Rejoindre Alizée au panneau du parcours de retour.

Le joueur choisit trois repères pour relier **poste / abri / raccord au chemin public**. Un repère suspendu trop près d'une branche mobile est remplacé par une borne et une vue de terrain. Le chemin proposé reste lisible par ciel clair ; la pluie ne révèle aucun passage magique.

**Alizée :** « Je peux retrouver cette branche en volant. La personne qui viendra à pied doit pouvoir faire autrement. »

Le personnel installe les marques après validation. Le joueur vérifie le dernier raccord ; les deux autres confirmations arrivent du personnel déjà présent, sans déléguer une promenade invisible au joueur.

**État.** `a2.c6.done.path_plan`, puis `a2.c6.done.path_verified`. Ce sentier dessert la tournée principale. Le passage abandonné de C6Q3 est une autre annexe, jamais sa condition.

### C6.4 — Ce qui revient plus fort

**Déclencheur.** Trois lots complets et sentier vérifié ; parler au responsable à l'Institut. Les pièces C4 et C5 sont disponibles par leurs rapports, sans aller-retour imposé.

Le tableau propose **averse locale / commande reçue / réponse mesurée** pour chaque site. Le joueur place d'abord une feuille. Chaque ordre de présentation reçoit la même explication et conserve les trois séries séparées.

**{RIVAL} :** « Les averses expliquent une partie des changements. Elles n'expliquent pas ces écarts qui grandissent après le même ordre. »

**Pierre :** « À Mérouville, changer le réglage a changé la réponse. Ici, plusieurs sources montrent le même effet, avec des marges différentes. Nous pouvons relier les deux constats. »

Le personnel rejoue les relevés conservés sur un modèle de lecture, sans réactiver les installations. La comparaison inclut un site en mode local, la chronologie des commandes, les incertitudes et le résultat contrôlé C3. Elle étaye l'amplification régionale ; aucune nouvelle catastrophe naturelle n'est simulée en jeu réel.

**Seko, joint à la synthèse :** « Notre carte reste incomplète. Notre conclusion n'a pas besoin de cacher ce blanc : imposer la même réponse amplifie ce que l'on prétend réduire. »

**État.** `a2.c6.known.feedback_demonstrated`, `a2.c6.done.network_map`. La carte narrative porte sources et zones incertaines. Son affichage réel dans le PokéNav attend l'audit de capacité.

### C6.5 — Publier avec les erreurs

**Déclencheur.** Comparaison achevée. Iris remet sa note d'alerte complète et la réponse signée d'Aster, reçue avant cette réunion. La note cite les mêmes postes et les mêmes périodes que les relevés.

**Texte nouveau de l'alerte :** « Les réponses couplées accroissent l'écart entre stations. Suspendre le réglage commun et conserver les marges locales pendant l'examen. »

**Texte nouveau de la réponse :** « Réglage commun maintenu. Risques locaux admis au regard du risque régional de non-intervention. Direction du programme : Aster. »

**Iris :** « La réponse a maintenu le réglage après cette alerte. Mes anciennes fiches ont aidé son déploiement. Publiez-les aussi. »

Choix : **« Joindre tous les relevés » / « Vérifier les références » / « Relire la réponse »**. La clôture exige que les deux documents et leurs références aient été montrés. Les questions choisissent l'ordre ; elles ne permettent pas de retirer une pièce gênante.

**Responsable météo :** « Nous ouvrons la consultation des copies. Les originaux restent attribués à chaque poste. Iris participe désormais à cet examen, hors de la validation Horizon. »

La publication narrative est une action des personnages, sans accès réseau réel. Le joueur n'accepte ni ne signe un document à sa place. **État.** `a2.c6.known.warning`, `a2.c6.known.signed_response`, `a2.c6.done.public_dossier`.

### C6.6 — Un ordre de gel reçu

**Déclencheur.** Dossier public complet. L'Institut transmet les preuves à Marc. La scène fournit son accusé avant l'ouverture de l'épreuve.

**Marc :** « J'ai reçu les relevés et les deux lettres. Les essais sont gelés. L'examen des accès techniques de la Ligue commence maintenant. »

**Marc :** « Nous maintenons les installations dans leur état sûr contrôlé. Pas d'arrêt brutal des stations encore couplées. Donnez-nous un protocole avant toute reprise. »

Le gel interdit les nouveaux essais et changements de consigne. Il ne prétend pas avoir désynchronisé toutes les stations ; leur arrêt sûr reste à préparer. Les sites déjà isolés le restent. Le partenariat de démonstration avec Horizon est reconnu, sans conclure que le relais d'Éternara est installé.

**Seko :** « Le réglage suit une référence. Le Centre Spatial peut nous aider à identifier laquelle. »

**Alizée :** « Les équipes ont reçu l'alerte. Nous pouvons laisser les techniciens travailler et finir ton épreuve ici. »

**État.** `a2.c6.done.marc_ack`, `a2.c6.done.trials_frozen`, `a2.c6.done.synthesis`. Aucun silence institutionnel inventé pour attendre M8.

### C6.7 — Maîtrise : Lecture

**Déclencheur.** Synthèse, accusé de Marc et M5. Arène revue, équipes Gen III à concevoir ailleurs.

**Avant combat :** « Regarde la place de chaque mouvement. Le premier signe utile n'est pas toujours le plus visible. »

**Après défaite du joueur :** « Tu as de nouvelles choses à lire dans ce combat. Les relevés sont en sécurité ; prends le temps de revenir. »

**Après victoire :** « Tu as relié les indices sans effacer leurs différences. Voici le badge de maîtrise Lecture. »

Remise unique : `a2.m6`, `a2.c6.done.report`, copie de la synthèse et clôture de C6-M. Si C7 est déjà préparé : **« Le Centre Spatial a gardé tes contrôles de transport. Tu peux reprendre au protocole d'observation. »** Sinon : **« L'équipe d'Algatia connaît maintenant notre question. »**

### Carnet principal C6-M — « Lire entre les pluies »

| Déclencheur | Objectif affiché | Indice acquis | État affiché |
| --- | --- | --- | --- |
| Briefing accepté | « Recueillir les trois relevés avec leurs fiches de contrôle. » | « Les appareils gardent des données malgré le silence des liaisons. » | « En cours — postes » |
| Un ou deux lots complets | « Compléter les postes restants. » | « Chaque série garde son auteur, sa période et sa marge. » | « En cours — sources » |
| Trois lots complets | « Vérifier le retour de la tournée avec Alizée. » | « Les mesures peuvent être comparées sans attendre la pluie. » | « En cours — sentier » |
| Sentier vérifié | « Comparer les séries à l'Institut. » | « La commande commune et les averses sont consignées séparément. » | « À rendre — comparaison » |
| C6.4 | « Lire l'alerte d'Iris et la réponse signée. » | « Les commandes couplées amplifient les écarts. » | « En cours — décisions » |
| Dossier public | « Recevoir la réponse de Marc. » | « Le maintien du réglage malgré l'alerte est documenté. » | « À conclure — transmission » |
| Accusé reçu | « Relever l'épreuve d'Alizée. » | « Marc a gelé les essais et lancé l'audit. » | « En cours — maîtrise » |
| M6 remise | « Poursuivre la comparaison au Centre Spatial. » | « La nature du signal de référence reste à établir. » | « Terminé — réseau démontré » |

### Secondaires et annexes du chapitre 6

#### C6Q1 — Le pluviomètre penché

**Déclenchement naturel.** Une apprentie montre un appareil distinct des trois sources principales. **Apprentie :** « Celui-là penche. J'ai noté l'erreur au lieu d'effacer la ligne. Tu veux vérifier le support avec moi ? »

Inspecter le pied, la graduation et la fiche de pose. Le personnel remet le support à niveau puis verse un volume d'essai consigné. L'ancien relevé reste marqué comme incertain. **Clôture :** « Le prochain sera meilleur. Le précédent racontera encore pourquoi nous l'avons corrigé. »

**États.** `checks={base,scale,installation}`, `staff_adjustment`, `test_read`. **Récompense :** annotation « Une correction visible ». Aucun Pokémon de l'Institut, nouvelle capacité météo ou remplacement d'un cadeau vanilla.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Examiner l'installation avec l'apprentie. » | « Le support a bougé depuis sa pose. » | « En cours » |
| « Lire l'essai après la correction du personnel. » | « La mesure précédente conserve sa réserve. » | « À conclure » |
| « L'appareil corrigé possède un contrôle daté. » | « L'historique n'a pas été effacé. » | « Terminé » |

#### C6Q2 — Une lettre au-dessus des arbres

**Déclenchement naturel.** Une habitante de Cimetronelle demande de confirmer le point de remise d'un correspondant. **Habitante :** « Il a changé d'atelier, pas de nom. Ma dernière lettre est revenue. »

Lire l'avis de déplacement accessible, demander au correspondant son adresse choisie, puis rapporter sa réponse. Les deux personnes conviennent d'un dépôt local ; le joueur ne traverse pas de pont dangereux pour une remise. **Clôture :** « Je mettrai le lieu en toutes lettres. Les arbres se ressemblent depuis le sol. »

**États.** `notice_read`, `address_consent`, `reply_given`. **Récompense :** page de correspondance consultable, sans objet de courrier natif ni accès principal.

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Confirmer le nouveau point de remise. » | « Un avis signale le déplacement de l'atelier. » | « En cours » |
| « Rapporter l'adresse choisie à l'habitante. » | « Le correspondant accepte le dépôt local. » | « À rendre » |
| « Les correspondants ont convenu du même dépôt. » | « La réponse est conservée au carnet. » | « Terminé » |

#### C6Q3 — Le sentier des absents

**Déclenchement naturel.** Sur un panneau d'annexe, lire « ancien passage », puis demander à la garde locale ce qu'il desservait. **Garde :** « Les ateliers ont déménagé. Personne n'a disparu. Le panneau, lui, continue d'envoyer les gens là-bas. »

Vérifier deux anciens embranchements depuis leurs plateformes sûres, consulter l'avis de déménagement et proposer une correction. Le passage abandonné reste fermé à la circulation ; la nouvelle mention renvoie au chemin public existant. Aucun déblaiement dangereux.

**États.** `junctions={north,south}`, `relocation_read`, `sign_corrected_by_staff`. **Récompense :** croquis « Une destination à jour ». Aucun raccourci requis par C6.3. **Clôture :** « On sait désormais où ce chemin ne mène plus. »

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Vérifier les indications de l'ancien passage. » | « Les ateliers ont rejoint le chemin public. » | « En cours » |
| « Faire corriger le panneau par la garde. » | « L'avis et les embranchements concordent. » | « À rendre » |
| « L'ancien passage ne signale plus une destination absente. » | « Les voyageurs disposent d'une indication actuelle. » | « Terminé » |

### Sortie et reprise du chapitre 6

`C6_RECORDS = low_record && low_context && canopy_record && command_history && canopy_context && independent_record && independent_context`. `C6_READY = a2.m5 && briefing && C6_RECORDS && path_verified && feedback_demonstrated && network_map && warning && signed_response && public_dossier && marc_ack && trials_frozen && synthesis`. M6 exige cette garde et la victoire contre Alizée. Aucune secondaire ou préparation C7 n'est requise. L'alerte reste acquise après défaite à l'arène.

## Vérification d'auteur et reprise

**FAIT documentaire.** Les trois chapitres suivent les révélations R4–R6 et les voix de CAST. Les récompenses proposées sont des annotations et maîtrises séparées des données vanilla. Les remises et gardes décrivent une intention, pas une implémentation testée.

**HYPOTHÈSES.** Géographie des annexes, accompagnement, capacités des abris, affichage des schémas et persistance des ensembles restent à qualifier. Les équipes d'arène, les paliers chiffrés et la durée ne sont pas livrés ici. **RECOMMANDATION.** Conserver les preuves séparées lors du découpage en boîtes FR. Point de reprise : M6 ouvre la synthèse scientifique de [C7](CHAPTERS_07_08.md), en reconnaissant les préparatifs déjà faits.
