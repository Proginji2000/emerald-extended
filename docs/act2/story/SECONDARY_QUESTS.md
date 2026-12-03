# Acte II — Catalogue des quêtes secondaires

Texte original français, 3 décembre 2026. **STATUS : catalogue narratif proposé ; non intégré.** Autorité : [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md) et [contrat de compatibilité](../../EMERALD_EXTENDED_COMPATIBILITY.md). Périmètre : toutes les demandes secondaires nommées par la [trame](ACT2_OUTLINE.md) et les chapitres rédigés, soit **29 quêtes**, plus **deux activités facultatives** : duel amical et annexe Aurore/Deoxys. Les pistes d'obtention non qualifiées de la bible sont recensées en fin de catalogue, sans devenir des quêtes actives.

## Contrat commun : découverte, carnet et récompenses

**FAIT documentaire.** Les chapitres 1–3 donnent des récompenses documentaires. Ce catalogue les conserve sans ajouter rétrospectivement d'objet ou de Pokémon. Les nouvelles quêtes suivent ce choix. Les maîtrises appartiennent aux huit objectifs principaux, jamais à une secondaire.

**PROPOSITION.** Tous les noms nouveaux restent proposés, dont Horizon, Aster et Iris. Les annotations, croquis et fiches sont des contenus consultables du carnet Extended à qualifier. Ils ne deviennent pas des objets clés ajoutés au Sac vanilla. Une lettre, une caisse, des lunettes de chantier ou un accumulateur décrit une interaction de PNJ, pas un nouvel objet officiel. Aucun effet de combat, CT, CS, Ruban, évolution, espèce, capacité ou distribution n'est accordé par ce catalogue.

**Légalité Gen III des récompenses retenues.** Aucune quête ne génère ni ne modifie de données Pokémon ou d'objet natif. Elle ne forge donc aucune origine, rencontre ou distribution. Ce choix évite une nouvelle méthode d'obtention à démontrer ; il ne démontre pas la compatibilité du stockage du carnet. Annotations, accès d'annexe et dialogues doivent rester séparés des données vanilla selon l'architecture qualifiée. Pas de faux événement Nintendo. L'annexe Deoxys conserve sa porte propre et ne peut pas être déclarée légale par une récompense de récit.

Les états logiques communs sont `a2.s.<ID>.status = absent / active / ready / done`, avec `rewarded` lors de la clôture unique. `absent` n'est jamais affiché : aucune liste de quêtes inconnues. L'accord après une demande découvre l'entrée. « Plus tard » laisse la proposition disponible. Les sous-états indiqués ci-dessous conservent les interactions réalisées ; une reprise affiche seulement la prochaine action utile. `ready` correspond à « À rendre » ou « À conclure ». La remise de la reconnaissance engage `done` et `rewarded` ensemble, sans doublon à la relecture.

**Lecture des lignes de carnet.** Les flèches indiquent la succession des objectifs visibles, jamais un chemin de carte. L'historique garde les indices acquis ; aucune ligne future n'apparaît en avance. Les objectifs à plusieurs observations restent « En cours » tant qu'une pièce manque. Aucun titre de quête future n'est montré au joueur avant sa découverte.

Toutes les quêtes restent découvrables et terminables après leur chapitre. Un PNJ itinérant conserve un rendez-vous local confirmé sans délai réel ni double présence, ou une variante locale jusqu'à remise si ce système n'est pas qualifié. Les pauses de la crise renvoient à un point sûr ; elles ne suppriment aucune demande. Aucun seuil de complétion, paiement, don, capture, sacrifice de Pokémon, consommable, saison ou attente réelle n'est requis. Les conclusions principales disposent de leurs propres preuves. La Zone de Combat et les concours restent inchangés.

## Chapitre 1 — Clémenti-Ville et routes 102–104

Source des scènes et dialogues : [CHAPTERS_01_03.md](CHAPTERS_01_03.md).

### C1Q1 — Le détour d'Odile

- **Déclencheur :** après le rapport du pilote, reparler à Odile à Rosyères. Une lettre signée auprès de l'assistante peut découvrir la demande si nécessaire, sans la conclure ni modifier le pack pilote.
- **Actions et états :** accord → `active` ; parler à l'amie près du repère intérieur → `notified`, `ready` ; revenir à Odile → `done/rewarded`.
- **Carnet :** « Prévenir son amie à Clémenti que le passage a été rétabli. » — En cours → « Rapporter sa réponse à Odile. » — À rendre → « Les deux amies ont repris contact. » — Terminé.
- **Indice acquis :** l'amie vérifiera le trajet auprès du technicien avant de partir.
- **Récompense Gen III retenue :** remerciement et annotation « Deux rives, deux nouvelles ». Aucun objet ni deuxième « Relevé du passage ».

### C1Q2 — Une adresse au sec

- **Déclencheur :** examiner la caisse de courrier à l'abri, puis écouter la demande de Léonie. La caisse seule ne crée aucune entrée.
- **Actions et états :** accord → `active` ; voisins ou panneau dans l'ordre choisi ; confirmation personnelle du destinataire → `identity_confirmed`, `ready` ; retour à Léonie → `done/rewarded`.
- **Carnet :** « Identifier le destinataire du courrier abîmé. » — En cours → « Confirmer la livraison auprès de Léonie. » — À rendre → « L'adresse a été corrigée avec son destinataire. » — Terminé.
- **Indice acquis :** l'atelier proche de la route 104 utilise l'entrée haute. Une erreur demande vérification sans perdre la lettre.
- **Récompense Gen III retenue :** carnet des adresses locales consultable. L'accès principal de livraison ne dépend pas de cet atelier facultatif.

### C1Q3 — Le repère de Timmy

- **Déclencheur :** après C1.2, parler à Timmy sur l'embranchement facultatif.
- **Actions et états :** accord → `active` ; `landmarks={tree,stone,bridge}` ; trois observations → `ready` ; discussion avec Timmy → `done/rewarded`.
- **Carnet :** « Comparer trois repères avec Timmy. » — En cours → « Échanger vos observations avec Timmy. » — À conclure → « Timmy a tracé son propre itinéraire. » — Terminé.
- **Indice acquis :** une borne et une vue du pont se complètent quand les feuilles changent.
- **Récompense Gen III retenue :** croquis « Un trajet choisi » et variante de dialogue au chapitre 3. Aucun bonus ni condition à son arc principal.

## Chapitre 2 — Myokara et chenaux 105–109

Source : [CHAPTERS_01_03.md](CHAPTERS_01_03.md). Les traversées accompagnées nécessaires gardent un retour gratuit ; pas de marée réelle attendue.

### C2Q1 — Deux sacs, deux quais

- **Déclencheur :** parler au manutentionnaire du quai après sa scène d'étiquettes tombées ; regarder l'animation ne vaut pas accord.
- **Actions et états :** `active` ; confirmations `owners={repairer,keeper}` ; `labels_confirmed` avec le manutentionnaire → clôture `done/rewarded`. Une inversion reçoit une correction avant l'envoi.
- **Carnet :** « Demander aux deux propriétaires ce qu'ils attendent. » — En cours → « Replacer les étiquettes avec le manutentionnaire. » — À conclure → « Les deux envois sont identifiés. » — Terminé.
- **Indice acquis :** couture pour la réparatrice, amarrage pour la halte.
- **Récompense Gen III retenue :** page de carnet des quais, remerciement et consultation de la remise annexe. Aucun sac ajouté au Sac du joueur.

### C2Q2 — Le carnet de marée

- **Déclencheur :** après lecture du registre principal, demander au gardien pourquoi une page ancienne est vide.
- **Actions et états :** `active` ; `benchmarks={old,new}` ; lecture `back_note` avec le gardien → `ready`, puis rapport `done/rewarded`.
- **Carnet :** « Comparer les deux anciens points d'observation. » — En cours → « Lire avec le gardien la note au dos du carnet. » — À rendre → « La page blanche conserve la trace d'un changement de méthode. » — Terminé.
- **Indice acquis :** les bornes n'ont pas la même hauteur ; l'absence de chiffre est volontaire.
- **Récompense Gen III retenue :** annotation « Mesurer au même endroit ». Le dossier principal possède déjà son registre indépendant.

### C2Q3 — La pierre qui chante

- **Déclencheur :** parler à l'artisan devant la cavité annexe de Grotte Granite. Un indice écrit accompagne le son.
- **Actions et états :** `active` ; `checks={crack1,crack2,conduit}` ; dégagement autorisé `cleared_by_artisan` ; essai `heard_or_read_result` → `ready`, puis clôture.
- **Carnet :** « Examiner les ouvertures avec l'artisan. » — En cours → « Demander un essai après le dégagement du conduit. » — À conclure → « Le passage d'air a été rétabli sans déplacer la pierre. » — Terminé.
- **Indice acquis :** un conduit moderne encombré rejoint les fissures ; l'essai au soufflet évite d'attendre le vent.
- **Récompense Gen III retenue :** dessin de la cavité. Aucun prélèvement, objet sonore ou Pokémon sauvage offert.

## Chapitre 3 — Devon et route 115

Source : [CHAPTERS_01_03.md](CHAPTERS_01_03.md). Les archives et chantiers gardent leurs autorisations locales.

### C3Q1 — Les noms sur la plaque

- **Déclencheur :** examiner la plaque d'entrée à demi recouverte puis parler à Marin.
- **Actions et états :** `active` ; registre avec Élise → `register_read` ; date et initiales → `names_checked`, `ready` ; équipe → `restored_by_team`, `done/rewarded`.
- **Carnet :** « Consulter le registre de l'ancienne équipe avec Élise. » — En cours → « Rapporter les noms vérifiés à Marin. » — À rendre → « La plaque a retrouvé un emplacement lisible. » — Terminé.
- **Indice acquis :** la plaque nomme une équipe de remise en état, sans mémorial de catastrophe inventé.
- **Récompense Gen III retenue :** annotation « Les mains du chantier ». Aucun fossile ni cadeau Devon.

### C3Q2 — La caisse sans destination

- **Déclencheur :** parler à l'employée dans l'espace public des livraisons ; la caisse n'est pas ouverte par le joueur.
- **Actions et états :** `active` ; Élise → `file_matched` ; Marin → `unused_confirmed`, `ready` ; employée → `returned_to_store`, clôture.
- **Carnet :** « Retrouver le dossier du retour avec Élise. » — En cours → « Faire confirmer l'absence d'installation par Marin. » — En cours → « Donner la consigne vérifiée à l'employée. » — À rendre → « La caisse est conservée avec son historique. » — Terminé.
- **Indice acquis :** installation annulée, matériel jamais installé ; le contenu n'est pas le fragment extraterrestre.
- **Récompense Gen III retenue :** historique d'acheminement consultable. Aucune appropriation des pièces.

### C3Q3 — Une mesure pour demain

- **Déclencheur :** après mise en sécurité du chantier, parler à Timmy dans l'annexe extérieure.
- **Actions et états :** `active` ; `stable_points_read`, `legend_written` ; Marin → `worker_review`, `ready` ; dépôt `record_left`, clôture.
- **Carnet :** « Préparer un relevé reproductible avec Timmy. » — En cours → « Demander à Marin de vérifier l'emplacement. » — À conclure → « Le relevé a été laissé à l'équipe du chantier. » — Terminé.
- **Indice acquis :** le point doit rester utilisable pendant les travaux. Aucune attente d'un mois n'est demandée.
- **Récompense Gen III retenue :** double du relevé signé par Timmy et l'équipe. Aucun flag de météo nécessaire.

## Chapitre 4 — Vermilava et routes 113–114

Source des scènes : [CHAPTERS_04_06.md](CHAPTERS_04_06.md).

### C4Q1 — La réserve du refuge

- **Déclencheur :** après C4.1, écouter l'intendante devant les caisses du refuge.
- **Actions et états :** `active` ; `inventories={shelter,worksite}`, `needs_confirmed` → `ready` ; rapport à l'intendante → clôture.
- **Carnet :** « Comparer les inventaires avec leurs responsables. » — En cours → « Rapporter les besoins confirmés à l'intendante. » — À rendre → « La réserve et la relève utilisent la même fiche. » — Terminé.
- **Indice acquis :** certains lots sont déjà réservés ; la correction retire un double compte, pas une pénurie à payer.
- **Récompense Gen III retenue :** annotation « Une place à la relève ». L'abri principal fonctionne sans cette demande.

### C4Q2 — Des lunettes à rendre

- **Déclencheur :** examiner l'étui du vestiaire puis parler à l'employé.
- **Actions et états :** `active` ; `loan_read`, `owner_confirmed` → `ready` ; `returned_by_staff`, clôture.
- **Carnet :** « Identifier le propriétaire avec le registre de prêt. » — En cours → « Donner la confirmation à l'employé du vestiaire. » — À rendre → « Les lunettes ont été rendues par le chantier. » — Terminé.
- **Indice acquis :** le propriétaire décrit la marque gravée, avant qu'on lui remette l'étui.
- **Récompense Gen III retenue :** fiche de prêt corrigée consultable. Aucun exemplaire des Lunettes Sable vanilla et aucune protection de combat.

### C4Q3 — La voix sous la cendre

- **Déclencheur :** parler à l'ancienne membre Magma qui demande une remise de lettre à l'écart.
- **Actions et états :** `active` ; accord du destinataire `delivery_consent` ; `letter_delivered` → `ready` ; retour à l'autrice → clôture.
- **Carnet :** « Demander au destinataire s'il accepte la lettre. » — En cours → « Confirmer la remise à son autrice. » — À rendre → « La lettre a été remise sans réponse imposée. » — Terminé.
- **Indice acquis :** le destinataire choisit quand lire. La remise n'est ni acceptation des excuses ni pardon.
- **Récompense Gen III retenue :** annotation « Un message remis ». Aucune réputation de faction ou absolution collective.

## Chapitre 5 — Lavandia et route 111

Source : [CHAPTERS_04_06.md](CHAPTERS_04_06.md). Aucune de ces quêtes ne termine la mission vanilla de New Lavandia.

### C5Q1 — L'enseigne éteinte

- **Déclencheur :** après la maintenance principale, parler à l'artisane de Lavandia au sujet de son enseigne.
- **Actions et états :** `active` ; `schedules_read`, `slot_agreed` → `ready` ; `notice_confirmed` avec la relève, ellipse puis clôture.
- **Carnet :** « Convenir d'un créneau avec l'artisane. » — En cours → « Confirmer l'annonce à la relève. » — À conclure → « L'enseigne fonctionne après la relève prévue. » — Terminé.
- **Indice acquis :** préserver l'accueil des livraisons ; le créneau est narratif, sans modification de l'horloge.
- **Récompense Gen III retenue :** annotation « Un horaire partagé ». Aucun rabais ou objet consommable.

### C5Q2 — La pompe du jardin

- **Déclencheur :** écouter le jardinier de la route 111 devant la conduite locale, distincte du réseau principal.
- **Actions et états :** `active` ; `plans={garden,workshop}`, `junction_identified` → `ready` ; `technician_test`, clôture.
- **Carnet :** « Comparer les deux plans du jardin. » — En cours → « Faire vérifier la dérivation par le technicien. » — À conclure → « Le plan et l'essai de la pompe concordent. » — Terminé.
- **Indice acquis :** une ligne propre au jardin existe ; la proposition qui utiliserait les soins est refusée avant exécution.
- **Récompense Gen III retenue :** dessin de conduite corrigé. Aucune baie, CS ou intervention sur le RTC.

### C5Q3 — Trois batteries, trois usages

- **Déclencheur :** parler au magasinier devant les accumulateurs de chantier de l'annexe.
- **Actions et états :** `active` ; `owners={survey,lighting,workshop}` → `ready` ; `assignments_checked`, remise par le magasinier et clôture.
- **Carnet :** « Faire confirmer les trois prêts. » — En cours → « Reporter les correspondances au magasinier. » — À rendre → « Les accumulateurs ont rejoint leurs responsables. » — Terminé.
- **Indice acquis :** numéros et usages des trois fiches, sans essayer du matériel au hasard.
- **Récompense Gen III retenue :** registre de prêt annoté. Aucun accumulateur comme objet natif ni énergie à fournir par un Pokémon.

## Chapitre 6 — Institut Météo, Cimetronelle et routes 119–120

Source : [CHAPTERS_04_06.md](CHAPTERS_04_06.md). Les trois sources principales restent complètes sans ces annexes.

### C6Q1 — Le pluviomètre penché

- **Déclencheur :** parler à l'apprentie devant l'appareil annexe, distinct des relevés requis.
- **Actions et états :** `active` ; `checks={base,scale,installation}` ; `staff_adjustment` → `ready` ; `test_read`, clôture avec l'apprentie.
- **Carnet :** « Examiner l'installation avec l'apprentie. » — En cours → « Lire l'essai après la correction du personnel. » — À conclure → « L'appareil corrigé possède un contrôle daté. » — Terminé.
- **Indice acquis :** le support a bougé ; l'ancien relevé reste conservé avec sa réserve.
- **Récompense Gen III retenue :** annotation « Une correction visible ». Le cadeau Pokémon vanilla de l'Institut ne change pas.

### C6Q2 — Une lettre au-dessus des arbres

- **Déclencheur :** une habitante de Cimetronelle demande de confirmer le nouveau point de remise d'un correspondant.
- **Actions et états :** `active` ; `notice_read`, `address_consent` → `ready` ; `reply_given` à l'habitante, clôture.
- **Carnet :** « Confirmer le nouveau point de remise. » — En cours → « Rapporter l'adresse choisie à l'habitante. » — À rendre → « Les correspondants ont convenu du même dépôt. » — Terminé.
- **Indice acquis :** l'atelier a déménagé ; le dépôt public évite un pont dangereux.
- **Récompense Gen III retenue :** page de correspondance consultable. Aucun courrier natif, Pokémon porteur ou accès principal.

### C6Q3 — Le sentier des absents

- **Déclencheur :** lire le panneau d'ancien passage puis demander son histoire à la garde locale.
- **Actions et états :** `active` ; `junctions={north,south}`, `relocation_read` → `ready` ; `sign_corrected_by_staff`, clôture.
- **Carnet :** « Vérifier les indications de l'ancien passage. » — En cours → « Faire corriger le panneau par la garde. » — À rendre → « L'ancien passage ne signale plus une destination absente. » — Terminé.
- **Indice acquis :** les ateliers ont déménagé ; personne n'a disparu. Les observations se font depuis les plateformes sûres.
- **Récompense Gen III retenue :** croquis « Une destination à jour ». Aucun raccourci requis pour C6.3.

## Chapitre 7 — Nénucrique et Algatia

Source : [CHAPTERS_07_08.md](CHAPTERS_07_08.md). Ces demandes ne modifient pas les concours et ne délivrent aucun accès Aurore.

### C7Q1 — La lunette du quai

- **Déclencheur :** parler à l'observatrice devant la lunette de Nénucrique.
- **Actions et états :** `active` ; `checks={foot,bench,rock}` ; `bench_repositioned` par le personnel → `ready` ; `control_read`, clôture.
- **Carnet :** « Vérifier les trois repères de la lunette. » — En cours → « Lire le contrôle après le déplacement du banc. » — À conclure → « La lunette possède de nouveau un repère expliqué. » — Terminé.
- **Indice acquis :** le banc a bougé ; le rocher terrestre se contrôle sans nuit claire.
- **Récompense Gen III retenue :** croquis « Le bon point de vue ». Aucune observation principale n'est cachée dans cette lunette.

### C7Q2 — Une caisse pour le concours

- **Déclencheur :** parler à l'employée du quai devant l'envoi destiné au personnel des concours.
- **Actions et états :** `active` ; `recipient_confirmed`, `receipt_checked` → `ready` ; `redirected_by_staff`, clôture.
- **Carnet :** « Confirmer le dépôt auprès du destinataire. » — En cours → « Indiquer le dépôt vérifié au manutentionnaire. » — À rendre → « La caisse a été remise au bon dépôt. » — Terminé.
- **Indice acquis :** un panneau déplacé désigne la mauvaise porte ; ce lot n'appartient pas à l'expédition.
- **Récompense Gen III retenue :** remerciement et annotation « La bonne entrée ». Aucun Ruban, score ou modification d'activité.

### C7Q3 — Les relevés du navigateur

- **Déclencheur :** parler au navigateur d'Algatia qui compare deux descriptions du retour.
- **Actions et états :** `active` ; `logs={light,shore}`, `landmarks_checked` → `ready` ; `route_note_signed`, clôture.
- **Carnet :** « Comparer les descriptions et les amers depuis le quai. » — En cours → « Faire valider la fiche complétée par le navigateur. » — À rendre → « La fiche décrit le retour sans imposer la nuit. » — Terminé.
- **Indice acquis :** deux repères terrestres complètent le feu de navigation.
- **Récompense Gen III retenue :** fiche de retour consultable. Pas de traversée nocturne obligatoire ou de nouvelle route exclusive.

## Interlude — Météore, Pilier et dossier Aurore

Source : [INTERLUDE_AURORE.md](INTERLUDE_AURORE.md). Les archives principales restent vérifiées sans les deux quêtes suivantes.

### IQ1 — L'ombre du relevé

- **Déclencheur :** après découverte du dossier d'interlude, l'archiviste montre un croquis illustratif distinct des séries indispensables.
- **Actions et états :** `active` ; `legends_compared`, `shadow_checked`, `dated_entry_found` → `ready` ; correction avec l'archiviste, clôture.
- **Carnet :** « Comparer les légendes au carnet signé. » — En cours → « Faire corriger la date par l'archiviste. » — À rendre → « Le croquis conserve sa date et l'histoire de sa correction. » — Terminé.
- **Indice acquis :** l'ombre conteste une annotation ; seule l'entrée attribuée donne la date retenue.
- **Récompense Gen III retenue :** annotation « Une date retrouvée ». Aucun droit de visite de l'île.

### IQ2 — Un retour sans prélèvement

- **Déclencheur :** après une visite d'étude au Site Météore ou au Pilier, parler à la responsable du matériel au Centre Spatial. Aurore n'est pas requis.
- **Actions et états :** `active` ; `loan_read`, `return_list_checked`, `no_sample_confirmed` avec Pierre → `ready` ; rapport, clôture.
- **Carnet :** « Comparer les prêts et les retours de l'expédition. » — En cours → « Confirmer le compte rendu avec Pierre. » — À rendre → « Le retour respecte la mission annoncée. » — Terminé.
- **Indice acquis :** l'équipe a rapatrié les outils ; les fiches documentent l'absence de prélèvement.
- **Récompense Gen III retenue :** copie du retour d'expédition. Aucun fossile, pierre, outil ou objet Pokémon reçu.

## Chapitre 8 — Atalanopolis et chenaux 124–134

Source : [CHAPTERS_07_08.md](CHAPTERS_07_08.md). Les retours principaux et le test de station ne dépendent pas de ces trois demandes.

### C8Q1 — Les amarres hautes

- **Déclencheur :** parler à la gardienne d'escale au sujet des panneaux de deux abris secondaires.
- **Actions et états :** `active` ; `shelters={east,west}`, `keepers_confirmed` → `ready` ; `signs_updated`, clôture.
- **Carnet :** « Comparer les panneaux des deux abris secondaires. » — En cours → « Faire valider les indications par les gardiens. » — À rendre → « Les panneaux donnent les amarres actuelles. » — Terminé.
- **Indice acquis :** une amarre est désaffectée, les abris restent ouverts. Observations depuis les quais sûrs.
- **Récompense Gen III retenue :** page « Des amarres lisibles ». Aucun accès aux ruines ou événement unique des chenaux.

### C8Q2 — La copie de Juan

- **Déclencheur :** après C8.2B, reparler à Juan au sujet des deux versions de texte destinées aux visiteurs.
- **Actions et états :** `active` ; `versions_compared`, `omission_confirmed` → `ready` ; `copy_reviewed` avec Juan, clôture.
- **Carnet :** « Comparer les deux textes avec le gardien. » — En cours → « Relire la correction à Juan. » — À rendre → « Le texte de visite ne masque plus l'issue à garder. » — Terminé.
- **Indice acquis :** le plan principal est complet ; seule la copie courte omet le nom de l'issue.
- **Récompense Gen III retenue :** copie annotée de lecture. Aucune clé du sanctuaire ni preuve de destination réservée à cette quête.

### C8Q3 — Un message pour la rive

- **Déclencheur :** écouter l'ouvrière en escale qui veut prévenir un proche du changement de quai.
- **Actions et états :** `active` ; `message_confirmed`, `post_informed`, `reply_received` → `ready` ; rapport à l'ouvrière, clôture.
- **Carnet :** « Confirmer puis transmettre le quai de retour au poste. » — En cours → « Rapporter l'accusé à l'ouvrière. » — À rendre → « Les deux rives connaissent le même rendez-vous. » — Terminé.
- **Indice acquis :** le proche attendait à l'ancien quai ; il a reçu le lieu choisi par l'ouvrière.
- **Récompense Gen III retenue :** annotation « Une rive prévenue ». Aucune traversée risquée ou attente réelle.

## Finale — Éternara

Source : [FINALE_ETERNARA.md](FINALE_ETERNARA.md). Toutes les évacuations et tous les soins de l'histoire réussissent sans ces quêtes.

### FQ1 — Les équipes au repos

- **Déclencheur :** après ouverture des secours F.5, ou plus tard dans le monde résolu, parler à l'agente au poste sûr.
- **Actions et états :** `active` ; `leaders={preparation,maintenance}`, `relief_confirmed` → `ready` ; rapport, clôture.
- **Carnet :** « Confirmer les deux responsables aux postes sûrs. » — En cours → « Rapporter les confirmations à l'agente. » — À rendre → « La liste de relève porte les bons responsables. » — Terminé.
- **Indice acquis :** les groupes sont déjà pris en charge ; seuls les noms de relève manquent à la liste.
- **Récompense Gen III retenue :** annotation « La relève retrouvée ». Aucun secours conditionné à une demande facultative.

### FQ2 — Les pages du Panthéon

- **Déclencheur :** après inscription au second circuit, parler à l'archiviste de l'accueil public.
- **Actions et états :** `active` ; `notice_read`, `headings_agreed` → `ready` ; `copy_reviewed`, clôture.
- **Carnet :** « Préparer la notice avec l'archiviste. » — En cours → « Relire la copie explicative. » — À conclure → « La notice explique les premiers parcours. » — Terminé.
- **Indice acquis :** la notice est descriptive et respecte uniquement l'historique réellement présent.
- **Récompense Gen III retenue :** notice documentaire consultable. Aucun ajout, effacement ou réenregistrement du Panthéon natif ; aucune prétention de sauvegarde technique.

### FQ3 — Après la foule

- **Déclencheur :** après résolution vérifiée de la crise, parler à l'employée qui range l'accueil. Disponible avant ou après le générique.
- **Actions et états :** `active` ; `staff={care,exit,cleaning}`, `requests_recorded` → `ready` ; retour à l'accueil, clôture.
- **Carnet :** « Recueillir les besoins des trois postes. » — En cours → « Rapporter les demandes à l'accueil. » — À rendre → « La reprise des postes possède une fiche commune. » — Terminé.
- **Indice acquis :** réparations, vérifications et horaires sont nommés par leurs responsables.
- **Récompense Gen III retenue :** page « Après le dernier départ ». Aucun achat ou rétablissement des soins exigé après coup.

## Deux activités facultatives distinctes des 29 quêtes

### C5-A — Le carnet et l'équipe

- **Déclencheur :** proposition de `{RIVAL}` après C5.4. Accepter le combat ou le reporter ; entrée de rencontre seulement après la proposition.
- **États de carnet :** « Retrouver {RIVAL} pour un combat amical. » — Proposé → « Préparer le combat si vous le souhaitez. » — Disponible → « Le combat amical a eu lieu. » — Accompli après un combat achevé, victoire ou défaite. Une sortie avant combat conserve la proposition.
- **Récompense Gen III retenue :** dialogue de progression du rival. Aucun objet, badge, preuve ou état de finale. Expérience et éventuels gains ordinaires suivent seulement les règles Gen III du combat qualifié ; aucun bonus de quête ajouté.
- **Limite :** équipes et revanches à concevoir ailleurs. Le duel principal de Timmy à Éternara, les arènes et Marc ne sont pas des secondaires et ne sont pas comptés ici.

### I-A — Visite d'Aurore et rencontre éventuelle de Deoxys

- **Déclencheur :** question au personnel pendant l'interlude. La proposition de départ exige un accès déjà qualifié et un état de sauvegarde cohérent. Un document d'archive n'accorde aucun ticket.
- **États de carnet :** « Visite indisponible — dossier consultable au Centre. » si porte non qualifiée ; « Visite proposée » si accès démontré ; « Observation consignée — retour possible » après lecture directe. Si l'événement a déjà été capturé ou autrement résolu, afficher uniquement l'état réellement prouvé. Un état ambigu suspend l'annexe et garde le dossier commun accessible.
- **Récompense Gen III retenue :** observation au carnet. La capture n'est pas une récompense remise par PNJ. Si une rencontre est légalement disponible, conserver Île Aurore, puzzle et rencontre vanilla, **niveau 30, forme Vitesse et toutes les contraintes Gen III**.
- **Conservation :** déjà capturé, y compris après échange ou relâchement, n'autorise aucun doublon. Une fuite ou un K.O. n'accorde que les retours réellement autorisés par le contenu épinglé. Aucun reset, nouveau Deoxys compensatoire, modification d'origine ou faux événement Nintendo. Une visite refusée ou inaccessible n'affecte ni protocole, ni M8, ni finale.
- **Qualification :** **BLOCKED pour l'intégration de l'accès non démontré**, sans blocage de l'histoire principale. Méthode et provenance ne sont pas vérifiées par ce catalogue. Détails et matrice des états : [INTERLUDE_AURORE.md](INTERLUDE_AURORE.md).

## Pistes de la bible conservées en réserve

Ce registre évite de transformer des objectifs de complétion en promesses de récompenses. Ces pistes n'ont pas de déclencheur actif, pas d'entrée de carnet et ne font pas partie des 29 quêtes rédigées.

| Piste documentaire | État actuel du catalogue | Condition avant création d'une quête | Récompense qui peut être annoncée maintenant |
| --- | --- | --- | --- |
| Starters Kanto et Johto | Méthodes non définies ici | Méthode officielle compatible démontrée espèce par espèce ; pas de provenance inventée | Aucune |
| Échanges PNJ définitifs | Aucun échange ajouté | Qualification du Pokémon offert, de ses données et de son évolution éventuelle ; jamais restitution de celui donné | Aucune |
| Fouilles, fossiles et Devon | Pas de quête d'obtention ajoutée | Espèces et méthodes légales prouvées ; ne pas réinitialiser les résurrections ou récompenses uniques vanilla | Aucune |
| Mew, Lugia, Ho-Oh, Jirachi, Celebi | Arcs non rédigés sans méthode qualifiée | Contraintes officielles de version, langue, distribution et provenance documentées ; pas de faux accès Nintendo | Aucune |
| Regis | Événements vanilla préservés | Inventaire local avant toute extension ; aucune remise de légendaire pour le test C8 | Aucune nouvelle |
| Paliers Pokédex, dont seuil indicatif 50 | Récompenses à calibrer | Matrice des espèces et économie qualifiées, sans seuil principal ni farming forcé | Aucune nouvelle |
| Branches du pilote « Un passage à rétablir » | Pack existant conservé, hors réécriture | Audit du pack par le chantier compétent ; aucune nouvelle mission inventée pour compléter le catalogue | Annotation existante unique, aucune seconde remise |
| Zone de Combat et concours | Activités vanilla conservées | Aucun chantier de refonte autorisé par cette rédaction | Leurs récompenses d'origine seulement |

## Vérification de couverture et point de reprise

**FAIT vérifiable dans les textes.** Huit groupes de trois secondaires donnent 24 quêtes ; l'interlude en ajoute deux et la finale trois, soit 29. C5-A et I-A sont recensées séparément. Chaque fiche donne déclencheur, actions, états visibles et récompense. Les descriptions n'accordent aucun avantage de progression principal et ne prétendent pas qualifier une nouvelle obtention Pokémon.

**HYPOTHÈSES restantes.** Persistance du carnet, rendez-vous, stockage des récompenses documentaires et accès aux annexes. Géographie, durée, économie des combats et légalité effective de l'annexe Aurore sont non mesurées ici. **RECOMMANDATION / NEXT ACTION.** Après acceptation des textes, convertir ce catalogue en spécification de carnet, puis tester découverte tardive, reprise, refus, retour de PNJ et remise unique. Garder la qualification Aurore distincte de l'acceptation narrative.

## Trace de vérification de la livraison documentaire

**Preuves d'outils réellement obtenues le 3 décembre 2026.** Un contrôle local `python3` a trouvé les cinq nouveaux fichiers, 45 liens locaux dont les cibles existent, 29 identifiants/titres de quêtes identiques entre scènes et catalogue, les cinq champs de chaque fiche, les cinq objectifs hors combat, leurs carnets et reprises, au moins six scènes par chapitre et les huit maîtrises de la finale. Il a aussi contrôlé la présence des mentions niveau 30, forme Vitesse, états antérieurs et absence de doublon dans l'interlude. Résultat : zéro erreur structurelle. Il ne prouve pas le comportement décrit par ces mentions.

`git status --short --untracked-files=all` a listé uniquement les cinq fichiers demandés, tous nouveaux sous `docs/act2/story/`. `git diff --name-only` n'a signalé aucun fichier suivi modifié. `git diff --check` n'a rien signalé ; le contrôle Python a vérifié séparément les espaces finaux et fins de fichier des nouveaux documents. Aucun commit, accès GitHub ou appel réseau n'a été exécuté.

**Relecture d'auteur, distincte de ces preuves automatiques.** Comparaison avec les quatre documents narratifs existants, la bible, le contrat de compatibilité et la charte : ordre libre 4/5, remise M4 avant M5, préparatifs C7 avant M6, preuve Aurore sans visite, alerte avant M8, défaite de Marc sans transfert de titre, arrêt après le combat, clôture sportive avant générique. Le relais final emploie une série enregistrée avant le gel ; le fragment reste au Centre Spatial. Cette précision évite un transport inexpliqué entre Algatia et Éternara.

**Limites.** Lot auteur reçu via aw-engine, exécuté directement, sans nouvelle soumission ni sous-agent. Aucune relecture indépendante, exécution de scripts de jeu, mesure de durée, vérification de sauvegarde ou qualification d'obtention n'a eu lieu. L'absence d'erreur documentaire n'est pas l'acceptation du scénario ou de son intégration. Point de reprise : relire les cinq propositions, arbitrer les noms, puis spécifier les transitions et leurs contrôles dans un chantier autorisé séparé.
