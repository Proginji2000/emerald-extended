# Acte II — Finale : Ce qu'un titre engage

Texte original français, 3 décembre 2026. **STATUS : proposition narrative complète ; intégration non qualifiée.** Autorité : [bible V0.3](../../EMERALD_EXTENDED_ACT2_DESIGN.md). Continuité : [trame](ACT2_OUTLINE.md), [casting](CAST.md), [révélations](REVEALS.md), [chapitres 7–8](CHAPTERS_07_08.md), [interlude](INTERLUDE_AURORE.md). Les quêtes facultatives sont reprises dans le [catalogue](SECONDARY_QUESTS.md).

## Contrat de finale et de conservation

**FAIT documentaire.** Le joueur reste vainqueur de la première Ligue. Marc dirige provisoirement le circuit et doit offrir le duel de Maître interrompu après la crise, avant le générique. Aster ne reçoit jamais le titre du joueur en battant Marc. Les maîtrises ouvrent la compétition ; elles n'ont aucun rôle énergétique.

**PROPOSITION originale.** Horizon, Aster, Iris, les nouvelles annexes et les intitulés restent proposés. La finale possède une seule issue : crise arrêtée et vérifiée, moyens d'Horizon retirés, seconde Ligue achevée, épilogue autonome. Les priorités de secours, les questions et le choix du moment de reprise n'engendrent pas de fin alternative. Tous les dialogues sont nouveaux. `{RIVAL}` désigne Flora ou Brice.

**Objectif principal.** Achever la seconde Ligue et empêcher la synchronisation forcée. **Objectif hors combat.** Libérer la sortie de service, préserver les soins, transmettre les consignes aux stations, puis exécuter l'arrêt préparé. **Personnages centraux.** Marc, Damien, Spectra, Glacia, Aragon, Timmy, `{RIVAL}`, Pierre, Iris, Seko, Aster, personnel ; les champions coordonnent leurs sites.

Les états `a2.f.*` ci-dessous sont logiques, sans implémentation allouée. Ils doivent être séparés du Panthéon, des badges et des événements vanilla. Les huit maîtrises sont :

| Maîtrise | Champion | Service ayant précédé l'épreuve |
| --- | --- | --- |
| M1 Discernement | Norman | Livraison avec retour sûr |
| M2 Appui | Bastien | Balisage contrôlé depuis deux points |
| M3 Mémoire | Roxanne | Comparaison des versions et essai local |
| M4 Sang-froid | Adriane | Répartition des abris et arrêt local sûr |
| M5 Continuité | Voltère | Services maintenus pendant l'isolement |
| M6 Lecture | Alizée | Sources indépendantes et preuve régionale |
| M7 Vigilance | Lévy et Tatia | Observation indépendante et expédition préparée |
| M8 Mesure | Juan | Test de réserve et preuve de destination |

Les victoires du nouveau Conseil 4 sont conservées dans le parcours Acte II. La crise ne les retire jamais. Cette exigence de reprise ne réécrit pas le comportement du parcours vanilla. Les branches de secours validées et les preuves survivent à la défaite et à la sortie. Soins et sortie gratuite sont toujours disponibles ; les liaisons de service proposées ne nécessitent ni argent ni CS dans l'équipe. Aucun compte à rebours réel ne punit une sauvegarde, une pause ou un retour après défaite.

## F.1 — Un nom déjà inscrit

**Déclencheur.** Se présenter volontairement à l'accueil du second circuit avec M1–M8 et le rapport C8. Le bâtiment original et le premier Panthéon restent accessibles selon leurs règles. Une visite anticipée ne crée aucune inscription ni victoire.

**Accueil :** « Bienvenue. Votre première victoire figure toujours dans nos archives. Ce circuit reconnaît un nouveau parcours ; il n'annule pas le précédent. »

Choix : **« M'inscrire » / « Où en sont les protections ? » / « Plus tard »**. La question de sécurité donne l'état déjà connu : démonstration interdite, relais identifié isolé, contrôle des anciens accès en cours, soins et sorties maintenus. L'accord découvre F-M.

**Marc :** « Le gel tient. Les équipes disposent de votre protocole. Je reste responsable de ce qui a été autorisé ici, y compris avant vos preuves. »

**Marc :** « Si le contrôle exige une interruption, le circuit s'interrompra. Ton titre ne doit pas servir de raison pour prendre un risque. »

**État.** `a2.f.done.registration`. Les obligations techniques continuent pendant la compétition. Aucun public n'est installé devant un appareil actif pour attendre une démonstration interdite.

## F.2 — Timmy, autre participant

**Déclencheur.** Inscription, rendez-vous dans l'espace de préparation avant le Conseil 4. Timmy a terminé son propre parcours, confirmé par l'accueil ; ses badges ne sont pas dérivés de ceux du joueur.

**Timmy :** « J'ai fini mes épreuves. Je voulais te retrouver ici pour un vrai combat, pas seulement au bord d'un chantier. »

Choix : **« Combattre » / « Me préparer » / « Plus tard »**. Ce duel de participants appartient au parcours principal. Aucun siège du Conseil 4 n'est attribué à Timmy. Refuser pour l'instant laisse soins et sortie accessibles.

**Avant combat :** « Je connais mon équipe. Et je sais ce que je veux essayer avec elle. »

**Après défaite du joueur :** « Nous pouvons reprendre quand tu seras prêt. Je ne suis pas venu pour te fermer le chemin. » Le joueur revient au point de soins ; inscription et preuves restent acquises. La victoire n'est pas attribuée automatiquement.

**Après victoire du joueur :** « J'ai tenu mon plan plus longtemps. La prochaine fois, il faudra aussi que je voie quand le changer. Vas-y. J'ai une relève à rejoindre après le combat. »

**État.** `a2.f.done.timmy_duel` après victoire du joueur. Son propre projet et son rôle de relais continuent malgré sa défaite. Il reçoit des soins hors champ avant de rejoindre les secours ; aucune fragilité physique ne sert de suspense.

## F.3 — Le Conseil 4 revu

**Déclencheur.** Duel de participants gagné et inscription confirmée. Ordre : Damien → Spectra → Glacia → Aragon. Chaque salle propose une préparation et un rappel de sortie avant le combat. Les équipes, objets tenus et synergies seront entièrement revus dans la spécification de combat, selon Gen III et la référence stable de l'Acte II. Ils ne sont pas déclarés livrés par ce texte.

### F.3A — Damien : la décision suivante

**Avant combat :** « Tu arrives avec des réponses solides. Très bien. Je vais voir ce que tu fais quand la suivante ne vient pas tout de suite. »

**Après défaite du joueur :** « Tu as vu une partie de mon jeu. Reviens en faire quelque chose. »

**Après victoire :** « Tu n'as pas laissé une mauvaise lecture décider de tout le combat. Spectra t'attend. »

**État.** `a2.f.wins.damien`. Son identité et son thème Ténèbres restent reconnaissables. La victoire ouvre la salle suivante du nouveau circuit, sans toucher à une victoire vanilla.

### F.3B — Spectra : ce que l'on emporte

**Avant combat :** « Il y a ce qu'on garde, et ce qu'on ose changer avec. Montre-moi comment ton équipe fait les deux. »

**Après défaite du joueur :** « Nous sommes toujours ici. Tu peux reprendre sans perdre ce que tu as appris avant. »

**Après victoire :** « Tu n'as pas combattu seulement contre le souvenir du tour précédent. Glacia va te demander autre chose. »

**État.** `a2.f.wins.spectra`. Son thème Spectre ne devient ni possession d'Aster ni preuve d'une malédiction du réseau.

### F.3C — Glacia : tenir sans se figer

**Avant combat :** « La constance n'exige pas l'immobilité. Voyons combien de place ton plan laisse à une réponse nouvelle. »

**Après défaite du joueur :** « Prenez soin de votre équipe. La salle sera prête à votre retour. »

**Après victoire :** « Vous avez tenu votre ligne sans vous y enfermer. Aragon saura reconnaître cela. »

**État.** `a2.f.wins.glacia`. Le thème Glace et la voix formelle restent distincts des autres salles. Aucun changement de météo du monde ne dépend de sa victoire.

### F.3D — Aragon : jusqu'au retour

**Avant combat :** « Un capitaine ne juge pas la route au seul départ. Tu connais maintenant le prix d'un retour bien préparé. Voyons comment tu tiens le cap au combat. »

**Après défaite du joueur :** « Tu peux reprendre ici. Ne confonds pas le repos avec l'abandon du voyage. »

**Après victoire :** « Ton équipe peut aller au bout. Marc t'attend pour le dernier combat du circuit. »

**État.** `a2.f.wins.aragon`, puis `a2.f.done.council_complete` dérivé des quatre victoires. Le thème Dragon reste Gen III. Une sortie avant la salle de Marc conserve les quatre victoires ; elle ne déclenche pas la rupture à distance.

## F.4 — La salle qui ne devait plus servir

**Déclencheur.** Conseil complet, entrée volontaire dans la zone de rendez-vous du duel de Maître, sans `a2.f.done.rupture`. L'équipe du joueur est invitée à se préparer avant cette séquence.

Le personnel ferme la salle de démonstration au public. Aster est présent pour la réunion de clôture technique ; cette présence n'accorde aucun droit de commande. Il conteste le refus devant Marc. Le contrôle des anciens accès se poursuit dans une autre aile.

**Aster :** « Vous allez célébrer une nouvelle maîtrise. Vous refusez pourtant la seule expérience capable d'en faire une protection commune. »

**Marc :** « Nous avons reçu un protocole vérifiable. Votre démonstration est interdite. Quittez le poste de commande. »

**Aster :** « Alors opposez-vous à moi vous-même. Vous dirigez ce circuit. Prenez la responsabilité de l'arrêter. »

Marc lui fait face pour couvrir la fermeture des accès et maintenir Aster loin du pupitre. Il ordonne d'abord le dégagement du public. Leur duel n'est ni un pari sur la sécurité ni un combat pour le titre du joueur. Sa défaite scénarisée se raconte en quelques plans et répliques ; aucune cinématique protégée n'est reproduite. La présentation exacte reste à qualifier.

**Marc, après sa défaite :** « Les soins restent ouverts. Évacuez par la sortie indiquée. Personne n'attend mon résultat pour agir. »

Aster atteint une commande de maintenance locale sous une ancienne référence. Le relais identifié en C8 est bien isolé sur sa liaison normale. Une liaison antérieure, non renseignée dans le plan réceptionné, permet de contourner cet isolement. Aster l'a conservée avant le gel. Sa présence est constatée maintenant, pas connue puis ignorée par Marc.

**Technicienne :** « Ce trajet n'est pas celui que nous avons isolé. Le registre ancien le nomme autrement. Il commande encore le relais. Le pupitre conserve la série de référence enregistrée avant le gel. »

**Aster :** « La mise en commun ne peut pas attendre l'accord de chacun à chaque étape. Je termine l'activation. »

Une impulsion apparaît sur les instruments. Un accès de maintenance devient impraticable ; la sortie publique reste tenue par le personnel. Les stations signalent la reprise d'un ordre commun, sans séisme destructeur immédiat ni minuterie.

**État.** `a2.f.known.maintenance_bypass`, `a2.f.done.marc_defeated`, `a2.f.done.rupture`. L'incident suspend le duel de Maître sans remettre en jeu les titres. La scène n'est jouée qu'une fois ; le bypass découvert est ensuite surveillé et ne devient pas un accès illimité réutilisable après la résolution.

## F.5 — Trois choses à faire avant le relais

**Déclencheur.** Rupture constatée. Marc organise la réponse depuis le poste sûr, avec accès aux soins. Choix de priorité : **« La sortie » / « Les soins » / « Les stations » / « Relire le plan »**. Les trois branches s'ouvrent ensemble ; aucune mauvaise priorité ne sacrifie un groupe.

**Marc :** « Les équipes locales tiennent leur état sûr. Il nous faut la sortie de service, la continuité des soins et les accords des stations. Choisis par où commencer ; nous poursuivons les autres protections. »

Les personnages prennent des tâches distinctes. Les branches du joueur vérifient les raccords centraux ; elles ne lui font pas répéter huit interventions régionales. La foule est prise en charge par le personnel même si les secondaires de la finale sont ignorées.

### F.5A — Une sortie où l'on puisse se croiser

Au couloir de service proposé, examiner **la porte dégagée**, **le sens de circulation**, **le point de relève**. Un chariot inoccupé gêne le passage. Le joueur demande au responsable de le déplacer vers son emplacement prévu ; aucune CS de force ni porte fermée derrière un combat.

**Responsable :** « Si les équipes se croisent ici, la porte ne suffit pas. On sépare l'aller et le retour jusqu'au poste. »

Le joueur rapporte le sens retenu aux deux agents de relève, puis vérifie la porte. Une erreur de panneau est corrigée avant usage. **État.** `a2.f.done.exit_checks={door,direction,relief}`, puis `a2.f.done.exit_safe`. L'accès public déjà maintenu reste utilisable pendant cette opération ; cette branche ouvre la voie de service vers le relais.

### F.5B — Les soins pendant l'arrêt

Au poste de soins, rapprocher le schéma de continuité C5 et la fiche locale. Le personnel confirme **alimentation de relève**, **accueil accessible**, **communication avec la sortie**. L'action du joueur est la vérification des fiches et le rapport ; les techniciens manipulent le matériel.

**Personnel des soins :** « Nous pouvons traiter les équipes. La relève est confirmée, mais le panneau d'accès indique encore le couloir fermé. Aide-nous à faire suivre la correction. »

Le joueur informe le poste de sortie ; celui-ci confirme l'itinéraire. **État.** `a2.f.done.care_checks={supply,access,communication}`, puis `a2.f.done.care_safe`. Les soins existent dès la rupture ; cette branche garantit leur continuité pendant l'arrêt, sans les rendre payants ou conditionnels.

### F.5C — Recevoir ne veut pas dire acquitter

Au poste de messages, `{RIVAL}` garde les réponses séparées. Timmy tient le relais qu'il a reconnu et choisi. Iris transmet les consignes du protocole ; chaque responsable confirme ses conditions locales.

**Timmy :** « Mon retour est ouvert. J'ai reçu la consigne. Il me manque encore la confirmation du poste aval ; je ne la coche pas à sa place. »

Le joueur compare la liste des **destinataires**, celle des **messages reçus**, puis celle des **accords locaux**. Une réponse manque parce que le registre central utilise l'ancien nom d'un poste, comme le plan du bypass. Le responsable est retrouvé dans l'annuaire de service, pas à travers une quête secondaire ou un voyage supplémentaire. Le message est réadressé ; l'accord arrive dans la scène.

**{RIVAL} :** « Maintenant les signatures concordent. Nous n'avons remplacé aucune mesure par le nombre de gens qui nous répondent. »

**État.** `a2.f.done.station_checks={recipients,receipts,local_agreements}`, `a2.f.done.stations_ready`. Les autres champions maintiennent les marges, Maëlle les retours côtiers. Max fournit une logistique contrôlée par Adriane ; Arthur suit les consignes des navigateurs. Ni l'un ni l'autre n'est absous par son aide.

### Convergence des trois branches

Quand `exit_safe && care_safe && stations_ready`, Pierre vérifie les limites, Voltère confirme l'isolement électrique utile et Juan confirme la réserve du sanctuaire. Les confirmations reviennent par les liaisons déjà établies, sans déplacement obligatoire du joueur.

**Pierre :** « Les moyens sont prêts. Il reste à empêcher Aster de reprendre la commande pendant l'arrêt. »

**Marc :** « J'assure la coordination ici. Tu peux atteindre la terrasse de maintenance par la sortie de service. »

**État.** `a2.f.done.shutdown_ready`. Aucun badge n'est consommé. Sortir ou perdre un combat conserve les trois branches et leurs points sûrs.

## F.6 — La conviction au bout du couloir

**Déclencheur.** Arriver au relais par la voie sûre avec `shutdown_ready`. Avant la confrontation, le jeu propose **« Se préparer » / « Avancer » / « Revenir au poste »**. Aucun verrou à sens unique.

L'appareil utilise cette série enregistrée à partir du fragment avant le gel. Le fragment est resté au Centre Spatial, conformément au protocole d'Algatia. Aster croit pouvoir stabiliser les stations sur la série retenue ; les preuves montrent pourquoi imposer cette même réponse les contraint. Les techniciens retireront la référence enregistrée après l'arrêt. Le joueur n'a pas à casser une pierre pour gagner. Aster défend la commande, avec son équipe Gen III classique.

**Aster :** « Vous avez mobilisé une région entière pour refuser une commande commune. C'est précisément ce que je voulais rendre possible sans attendre votre présence. »

Choix du joueur : **« Les postes ont pu refuser » / « Votre réglage amplifie leurs écarts » / « Les issues sont prêtes »**. Chaque réponse lui oppose une preuve déjà obtenue. Aucune option ne le convainc miraculeusement et aucune ne change la fin.

**Aster :** « Vos mesures sont réelles. Je ne partage pas le risque que vous choisissez pour la suite. Si j'arrête maintenant, nous reviendrons à une prévention qui dépend de décisions dispersées. »

**Iris :** « Vous appelez cela dispersé. Ce sont les personnes qui peuvent vous dire que la limite est dépassée. Elles ont répondu. »

**Aster, avant combat :** « Alors il reste cette commande entre nous. Je ne vous laisserai pas l'atteindre. »

Le combat final reste Gen III : espèces I–III, capacités, objets et talents compatibles, aucune forme nouvelle, fusion, méga-évolution ou puissance du fragment ajoutée à une équipe. Le palier fixé pour l'Acte II ne se recalcule pas sur l'équipe amenée maintenant ; plafond 100. L'équipe précise et le rythme sont à concevoir ailleurs.

**Après défaite du joueur :** retour au poste de soins sûr. **Marc :** « Les stations tiennent leur état d'attente. La voie de service est ouverte. Reprends quand ton équipe sera prête. » Les victoires du Conseil 4 et les secours restent acquis. L'activation est contenue par les alliés ; le récit ne simule pas une catastrophe accomplie pendant la pause.

**Après victoire du joueur :** Aster ne peut plus barrer le pupitre. **Aster :** « Vous avez gagné l'accès. Cela ne rend pas votre avenir plus prévisible. »

**État.** `a2.f.done.aster_defeated`. Une victoire de combat ne pose ni `crisis_resolved` ni le résultat sportif. Le responsable de sécurité garde Aster à l'écart de la commande pendant la procédure suivante.

## F.7 — Faire ce que l'on avait préparé

**Déclencheur.** Aster vaincu et trois branches toujours confirmées. Examiner le pupitre. Le carnet propose **« Relire le protocole » / « Confirmer l'arrêt progressif » / « Revenir aux soins »**. Quitter ne régénère aucun adversaire ni incident.

Le joueur confirme les étapes déjà préparées, avec les acquittements d'Iris et les contrôles de Pierre : **issues disponibles / stations prêtes / relâchement progressif / lectures indépendantes**. Aucune nouvelle énigme arbitraire ou clé secrète n'est introduite. Les techniciens neutralisent le bypass après l'arrêt contrôlé, puis retirent l'accès Horizon au relais.

**Iris :** « Première confirmation reçue. Je garde les autres lignes ouvertes. »

**{RIVAL} :** « Les mesures locales ne sont pas identiques. Elles reviennent chacune dans leur plage. C'est ce que le protocole attendait. »

**Seko :** « Trois sources indépendantes concordent sur l'arrêt de l'amplification. Les autres postes confirment leur marge et leur retour sûr. Nous pouvons annoncer la résolution. »

Le tableau rend visibles au moins les retours **Lavandia — services maintenus**, **Cimetronelle — écarts qui cessent de croître**, **Atalanopolis — réserve dans ses limites**, avec les contrôles des autres secteurs conservés dans le dossier. L'ensemble des accords est reçu ; on ne déclare pas une région sauvée sur la seule baisse d'une aiguille.

**État.** `a2.f.done.shutdown_executed`, `a2.f.known.resolution_checks={power,forest,reserve,other_sites}`, `a2.f.done.bypass_disabled`, `a2.f.done.horizon_access_removed`, puis `a2.f.done.crisis_resolved`. La crise est effectivement arrêtée dans l'histoire. L'état sûr reste stable si le joueur sauvegarde ou quitte avant la scène suivante.

## F.8 — Ce qui doit répondre de ses actes

**Déclencheur.** Résolution confirmée. Le fragment est confié à une étude indépendante avec inventaire, conditions de conservation et droit d'arrêt partagé. Les archives Horizon sont conservées, y compris les fiches d'Iris et les responsabilités de Devon.

**Marc :** « Les essais cessent. Les accès sont retirés. Nous expliquerons aussi pourquoi cette installation a été autorisée ici. »

**Aster :** « Votre arrêt a fonctionné. Vous avez empêché cette activation. Vous n'avez pas aboli le prochain risque. Je refuse encore que ce soit notre seule réponse pour demain. »

**Pierre :** « Votre désaccord restera dans le dossier. Il ne vous donne plus le droit de commander les sites. »

Aster quitte le dispositif sous surveillance des responsables. Il n'est ni exécuté, ni possédé, ni pardonné, ni évadé dans un plan final. Son programme matériel est interrompu. Les réparations sont modestes mais concrètes : un accès, une signalétique et du matériel à contrôler. Aucun bilan macabre n'est imposé pour rendre la scène mature.

**Timmy :** « La relève a tout reçu. Je peux quitter mon poste. Cette fois, le retour est vraiment terminé. »

**État.** `a2.f.done.accountability`. Le carnet donne ensuite le repos et le rendez-vous sportif, sans annoncer que tout le jeu est achevé.

## F.9 — Le combat promis

**Déclencheur.** Crise résolue, responsabilités consignées. Après une ellipse de soins et de remise en état, Marc propose le duel de Maître interrompu. Choix **« Combattre » / « Me préparer » / « Revenir plus tard »**. Revenir plus tard suspend la progression sportive ; il ne crée pas une autre fin.

**Marc :** « Ce que tu as fait au relais dépasse le résultat d'un combat. Mais nous t'avions aussi promis un circuit complet. Je veux aller au bout de cet engagement. »

**Avant combat :** « Ton premier titre reste le tien. Aujourd'hui, défendons jusqu'au dernier tour le parcours que nous venons de construire. »

Son équipe de Maître est entièrement revue, Gen III, soignée après son duel contre Aster. Aucun handicap scénarisé ne diminue artificiellement ce combat. La crise ne revient pas si le joueur perd.

**Après défaite du joueur :** « Les salles sont prêtes. Notre prochain combat commencera ici ; nous ne rejouerons ni le Conseil ni les secours. »

**Après victoire :** « Les huit maîtrises et ce dernier combat forment désormais ton second parcours. Nous le reconnaissons sans effacer le premier. »

**État.** `a2.f.done.marc_victory`, `a2.f.done.circuit_complete`. Pas de neuvième badge. La confrontation contre Aster demeure le sommet narratif ; ce duel conclut le contrat sportif avant le générique.

### Panthéon et cérémonie

La scène de reconnaissance montre l'équipe réellement victorieuse du duel contre Marc. Elle n'écrase aucun enregistrement du premier Panthéon et ne relance aucun événement unique post-Ligue. Une éventuelle nouvelle entrée native exige un audit de capacité et de conservation. Si la conservation intégrale du premier historique n'est pas démontrée, garder le registre du second circuit dans les données Extended qualifiées et ne rien écrire dans le Panthéon natif. Aucun sidecar n'est déclaré disponible ici.

L'intégration doit qualifier une remise atomique entre victoire, reconnaissance et état Extended, avec reprise au point sûr sans doublon. Une panne ne doit ni supprimer le titre original ni attribuer une équipe différente. Ces prescriptions ne valent pas test de sauvegarde.

**Accueil :** « Votre premier parcours est conservé. Celui-ci est reconnu à sa suite. » **État.** `a2.f.done.recognition`. Le générique Acte II ne devient disponible qu'après crise résolue, victoire contre Marc et reconnaissance ; aucune annexe ou capture n'est exigée.

## F.10 — Les passages ordinaires

**Déclencheur.** Reconnaissance. Un épilogue bref précède le générique ; les visites correspondantes restent ensuite accessibles librement, sans tournée obligatoire supplémentaire.

- À Rosyères, le passage du pilote sert à une livraison ordinaire. Son annotation n'est pas remise de nouveau. La mère accueille le joueur sans nouvelle convocation urgente.
- À Clémenti, Léonie prépare sa relève. À Myokara, Maëlle utilise les alignements corrigés. Aucun succès de secondaire ignorée n'est affirmé.
- À Mérouville, Marin reste responsable du chantier. Les dossiers gardent leurs versions. Pierre accepte les contrôles extérieurs ; Devon ne disparaît pas derrière son nom.
- Au refuge, l'intendante transmet les fiches d'abri. À Lavandia, les services continuent pendant une maintenance annoncée. À Cimetronelle, l'Institut conserve les marges et erreurs avec les résultats.
- À Algatia, Iris signe un relevé avec ses limites. Le fragment reste étudié sans programme de commande régionale. À Atalanopolis, Juan confirme l'entretien de la réserve, sans résoudre magiquement tous les risques futurs.

**Timmy :** « Je pars par une autre étape. J'ai préparé mon trajet ; je vous raconterai ce que j'y trouverai. » Il ne demande pas au joueur l'autorisation de poursuivre.

**{RIVAL} :** « Le relevé porte les noms de ceux qui l'ont fait. Pour mon prochain parcours, je veux aussi être prêt quand on m'appelle sur le terrain de combat. » Aucun titre de Maître d'Acte III ne lui est attribué.

**Seko :** « Nous avons appris assez pour agir. Nous avons aussi laissé de quoi nous corriger. Merci d'avoir rapporté les deux. »

**État.** `a2.f.done.epilogue`, puis `a2.f.done.credits`. Les secondaires inachevées gardent leurs auteurs et rendez-vous. La Zone de Combat et les concours continuent selon leurs règles d'origine.

### Compétition récurrente après le générique

Le second circuit peut rouvrir dans un état calme distinct. Les équipes de revanche et leur économie restent à qualifier. Les victoires d'une nouvelle série sportive ne réactivent ni bypass, ni duel Aster/Marc, ni crise, ni récompense unique. Les états de campagne restent clos. Le parcours et les événements postgame vanilla gardent leur accès et leurs propres gardes.

## F.11 — Scène post-générique : deux traits sur une fiche

**Déclencheur.** Premier générique Acte II vu, scène pas encore montrée. Elle est brève et sans combat. Le laboratoire de Seko reçoit deux relevés ordinaires de stations désormais indépendantes.

**Assistante du laboratoire :** « Elles ne donnent pas la même valeur. Les deux notent pourtant un lent déplacement de leur repère côtier. »

**Seko :** « Gardons leurs méthodes séparées. Nous les comparerons à la prochaine tournée. »

Il classe les pages dans une chemise intitulée **« Suivi du littoral »**, puis reprend son travail. Aucun voyant d'alarme, voix cachée d'Aster, retour du couplage ou menace immédiate. Les mesures de la crise restent stables. C'est une piste d'Acte III, pas une preuve que l'Acte II a échoué.

**État.** `a2.f.done.postcredits`. La scène n'engage ni carte III, ni retrait d'équipe, ni perte de Pokémon, ni nouvelle génération. Le contrôle revient au joueur dans un lieu sûr du monde résolu.

## Carnet principal F-M — « Ce qu'un titre engage »

| Déclencheur | Objectif affiché | Indice acquis | État affiché |
| --- | --- | --- | --- |
| Inscription | « Rejoindre Timmy avant le Conseil 4. » | « Le premier titre reste reconnu. » | « En cours — participants » |
| Duel gagné | « Affronter le Conseil 4 du second circuit. » | « Chaque salle remportée est conservée pour cette campagne. » | « En cours — Ligue » |
| Conseil complet | « Rejoindre Marc pour le duel de Maître. » | « Le circuit sportif attend son dernier combat. » | « En cours — rendez-vous » |
| Rupture | « Sécuriser la voie de service, les soins et les accords des stations. » | « Aster a utilisé un accès de maintenance antérieur au gel. » | « En cours — secours » |
| Une ou deux branches | « Achever les protections restantes. » | « Les branches déjà confirmées restent en place. » | « En cours — coordination » |
| Trois branches | « Atteindre le relais par la voie sûre. » | « Les issues, la réserve et les postes sont prêts. » | « En cours — confrontation » |
| Aster vaincu | « Confirmer l'arrêt progressif au pupitre. » | « La commande est accessible ; l'amplification n'est pas encore déclarée arrêtée. » | « En cours — protocole » |
| Arrêt exécuté | « Lire les confirmations et consigner le retrait des accès. » | « Les mesures locales sont contrôlées indépendamment. » | « À conclure — vérification » |
| Crise résolue | « Après le repos, reprendre le duel de Maître avec Marc. » | « Les essais Horizon cessent ; le réseau n'amplifie plus les anomalies. » | « En cours — clôture sportive » |
| Marc vaincu | « Assister à la reconnaissance du second parcours. » | « Le Conseil 4 et le duel de Maître sont accomplis. » | « À conclure — cérémonie » |
| Reconnaissance et épilogue | « Le second parcours est achevé. » | « Les premières archives sont conservées et les lieux restent accessibles. » | « Terminé — Acte II » |

## Secondaires de la finale

### FQ1 — Les équipes au repos

**Déclenchement naturel.** Après F.5, au poste sûr ou après la crise, une agente cherche les responsables de deux équipes déjà mises à l'abri. **Agente :** « Tout le monde a rejoint les postes. J'ai deux noms de responsables à corriger sur la liste de relève. »

Parler aux responsables des groupes de préparation et de maintenance aux deux points sûrs. Chacun confirme où sa relève recevra les consignes. Revenir à l'agente. Aucun civil manquant, secours incomplet ou personne en danger ne dépend de cette quête.

**États.** `leaders={preparation,maintenance}`, `relief_confirmed`, puis rapport. **Récompense :** annotation « La relève retrouvée ». **Clôture :** « La prochaine équipe saura à qui s'adresser. »

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Confirmer les deux responsables aux postes sûrs. » | « Les équipes sont déjà prises en charge. » | « En cours » |
| « Rapporter les confirmations à l'agente. » | « Les points de relève sont connus. » | « À rendre » |
| « La liste de relève porte les bons responsables. » | « Aucun secours n'attendait cette correction. » | « Terminé » |

### FQ2 — Les pages du Panthéon

**Déclenchement naturel.** Après l'inscription, parler à l'archiviste de l'accueil public. **Archiviste :** « Les visiteurs demandent l'histoire des premiers parcours. Je prépare une notice, pas une nouvelle inscription. »

Consulter la notice publique existante, choisir avec l'archiviste les rubriques explicatives puis relire sa copie. Aucun nom réel, identifiant de sauvegarde, export ou donnée personnelle n'est produit dans ce dossier. Le contenu en jeu doit respecter l'historique effectivement présent, sans inventer un parcours absent.

**États.** `notice_read`, `headings_agreed`, `copy_reviewed`. **Récompense :** notice documentaire consultable. La quête n'écrit jamais dans les données du Panthéon et ne prétend pas les sauvegarder techniquement. **Clôture :** « Les pages restent à leur place. Nous avons seulement ajouté de quoi les comprendre. »

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Préparer la notice avec l'archiviste. » | « Elle décrit les archives sans les modifier. » | « En cours » |
| « Relire la copie explicative. » | « Les rubriques ont été choisies sur le contenu présent. » | « À conclure » |
| « La notice explique les premiers parcours. » | « Les inscriptions originales sont intactes. » | « Terminé » |

### FQ3 — Après la foule

**Déclenchement naturel.** Après `crisis_resolved`, une employée range l'accueil. **Employée :** « Nous avons parlé des équipes et des appareils. Je voudrais aussi savoir si les collègues ont de quoi reprendre leur poste. »

Parler au personnel des soins, de la sortie et du nettoyage. Recueillir une demande de travail pour chacun : panneau à corriger, matériel à vérifier, horaire de relève. Rapporter ces demandes ; le personnel organise lui-même les réparations. Le joueur n'achète rien et ne devient pas une liste de courses obligatoire.

**États.** `staff={care,exit,cleaning}`, `requests_recorded`, puis retour. **Récompense :** page « Après le dernier départ ». **Clôture :** « Ce sera sur la fiche de demain. Pas dans la mémoire de la dernière personne qui ferme. »

| Objectif affiché | Indice acquis | État |
| --- | --- | --- |
| « Recueillir les besoins des trois postes. » | « Les réparations suivent la crise résolue. » | « En cours » |
| « Rapporter les demandes à l'accueil. » | « Les responsables ont nommé leurs besoins. » | « À rendre » |
| « La reprise des postes possède une fiche commune. » | « Les équipes organisent les réparations. » | « Terminé » |

## Gardes de clôture et reprise sûre

`F_ENTRY = all(a2.m1..a2.m8) && a2.c8.done.report`. `F_RELAY = rupture && exit_safe && care_safe && stations_ready && shutdown_ready`. `F_RESOLVED = aster_defeated && shutdown_executed && resolution_checks_complete && bypass_disabled && horizon_access_removed`. `F_CLOSED = council_complete && marc_victory && crisis_resolved && accountability && recognition && epilogue`. Le générique exige `F_CLOSED`. Ces expressions abrègent les états décrits ; elles ne sont pas du code moteur.

| Reprise | Point proposé | Ce qui reste acquis |
| --- | --- | --- |
| Défaite avant rupture | Soins puis prochain duel non gagné | Inscription, duel de Timmy gagné, salles déjà gagnées |
| Sortie après Conseil 4 | Accueil puis rendez-vous de Marc | Quatre victoires, aucune rupture encore inventée |
| Défaite face à Aster | Poste sûr puis relais | Rupture jouée, Conseil 4, trois branches, protocole et réserve |
| Sortie après victoire contre Aster | Poste sûr puis pupitre | Victoire contre Aster, commande surveillée, confirmations conservées |
| Pause après résolution | Monde stabilisé puis duel de Marc | Arrêt, retrait des accès, archives et secours |
| Défaite face à Marc | Soins puis duel de Marc | Toute la crise résolue et Conseil 4 ; aucun retour d'Aster |
| Relecture après générique | Monde stabilisé et circuit récurrent distinct | Campagne close, Panthéon antérieur, événements uniques et secondaires |
| Import ou état Extended incohérent | Suspendre la transition et préserver les données | Ne pas inventer victoires ou état de crise ; suivre la migration qualifiée |

## Vérification d'auteur et limites

**FAIT documentaire.** Le texte conserve la séquence Conseil 4 → rupture et défaite de Marc → trois secours → Aster → arrêt vérifié → duel de Maître → reconnaissance → épilogue → scène discrète. La victoire sportive et l'arrêt du réseau sont deux acquisitions distinctes. Aucun secondaire, événement Nintendo ou légendaire ne résout la crise.

**HYPOTHÈSES.** Persistance du second circuit, représentation du duel entre PNJ, salles de service, cérémonie sans perte de Panthéon, rendu et rythme restent à qualifier. **RISKS.** Une implémentation qui réemploierait sans audit les flags vanilla pourrait perdre des données : porte d'intégration bloquante, pas défaut moteur démontré ici. **NEXT ACTION.** Après acceptation narrative, spécifier les transitions et tester sauvegarde/reprise, graphe d'accès, combats et conservation vanilla. Aucun de ces tests n'est déclaré exécuté dans ce lot auteur.
