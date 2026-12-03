# Acte II — Chapitre 3 : Les pièces manquantes — Dialogues FR

**STATUS : proposition locale, non intégrée.** Le JSON est la référence. Les identifiants, conditions et effets sont symboliques.

Les boîtes contiennent au plus deux lignes. Les scènes de combat exigent le résultat effectif. Les acquis persistent après une défaite. Les secondaires ne conditionnent pas la maîtrise.

Le graphe est éditorial ; les accès, la largeur en pixels, les sauvegardes et les scripts restent à qualifier. Les effets sont idempotents ; la maîtrise et le rapport sont remis ensemble après victoire.

## Catalogue

### C3.1 — Devon

#### a2.c3.dlg.accueil

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Bastien a envoyé une copie. La
fixation ressemble à une pièce
```

```text
de chez nous. Il faut savoir
ce qu'on lui a fait tenir.
```

Choix :
- Voir les archives → `a2.c3.dlg.depart_archives`.
- Voir l'installation → `a2.c3.dlg.depart_chantier`.
- Plus tard → `a2.c3.dlg.depart_tard`.

#### a2.c3.dlg.depart_archives

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Élise te montrera les
livraisons. Marin accompagnera
```

```text
ton inspection. Gardons aussi
ce qui n'est pas à nous.
```

Effets proposés : `[{"set_flag": "a2.c3.done.briefing"}]`.

#### a2.c3.dlg.depart_chantier

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Marin t'accompagnera au
chantier. Élise gardera les
```

```text
archives accessibles quand tu
voudras les lire.
```

Effets proposés : `[{"set_flag": "a2.c3.done.briefing"}]`.

#### a2.c3.dlg.depart_tard

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Le dossier restera disponible.
Reviens quand tu voudras.
```

#### a2.c3.dlg.roxanne_intro

**Roxanne — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Les documents ne défendent pas
un nom. Ils doivent permettre
```

```text
de retrouver une décision.
```

### C3.2A — Archives

#### a2.c3.dlg.elise_intro

**Élise — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Le bordereau dit ce qui est
parti ; le schéma, ce que la
```

```text
pièce devait faire ;
l'avenant, ce que le client
```

```text
voulait changer.
```

#### a2.c3.dlg.delivery

**Notes de terrain — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Supports, capteurs et
limiteurs locaux : programme
```

```text
de suivi côtier. Les
modifications de commande ne
```

```text
font pas partie de cette
livraison.
```

Effets proposés : `[{"set_flag": "a2.c3.known.delivery"}]`.

#### a2.c3.dlg.limiter_plan

**Notes de terrain — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Limiteur local : une marge de
décharge propre au site. Les
```

```text
relevés restent indépendants.
```

Effets proposés : `[{"set_flag": "a2.c3.known.limiter_plan"}]`.

#### a2.c3.dlg.amendment

**Notes de terrain — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Avenant Horizon : commande
distante et réglage commun.
```

```text
Validation du programme :
Aster.
```

Effets proposés : `[{"set_flag": "a2.c3.known.amendment"}]`.

#### a2.c3.dlg.roxanne_versions

**Roxanne — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}]}`.

```text
Deux versions ont existé. Dire
seulement matériel Devon
```

```text
serait exact et insuffisant.
Conservons les deux copies.
```

### C3.2B — Chantier

#### a2.c3.dlg.marin_intro

**Marin — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Tu as l'autorisation de
regarder. Pas de passage sous
```

```text
une charge tant que le retour
n'est pas prêt.
```

#### a2.c3.dlg.safety_entry

**Notes de terrain — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
L'accès reste libre. Une
plaque indique le sens de
```

```text
déplacement de la charge.
```

Effets proposés : `[{"set_flag": "a2.c3.done.safety_checks.entry"}]`.

#### a2.c3.dlg.safety_load

**Notes de terrain — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
Le point de délestage permet
d'arrêter la charge sans
```

```text
condamner le passage.
```

Effets proposés : `[{"set_flag": "a2.c3.done.safety_checks.load"}]`.

#### a2.c3.dlg.safety_exit

**Notes de terrain — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.briefing"}]}`.

```text
La sortie haute reste un
chemin de retour, avant comme
```

```text
après les travaux.
```

Effets proposés : `[{"set_flag": "a2.c3.done.safety_checks.exit"}]`.

#### a2.c3.dlg.timmy_retour

**Timmy — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.safety_checks.entry"}, {"flag": "a2.c3.done.safety_checks.load"}, {"flag": "a2.c3.done.safety_checks.exit"}]}`.

```text
J'ai demandé ma propre
autorisation. J'ai vérifié le
```

```text
retour extérieur : voici un
repère visible des deux
```

```text
entrées.
```

#### a2.c3.dlg.timmy_rappel

**Timmy — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"all": [{"flag": "a2.c3.done.safety_checks.entry"}, {"flag": "a2.c3.done.safety_checks.load"}, {"flag": "a2.c3.done.safety_checks.exit"}]}, {"eq": {"state": "a2.s.C1Q3.status", "value": "done"}}]}`.

```text
Cette fois, j'ai gardé deux
repères avant de partir.
```

#### a2.c3.dlg.timmy_sans_rappel

**Timmy — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"all": [{"flag": "a2.c3.done.safety_checks.entry"}, {"flag": "a2.c3.done.safety_checks.load"}, {"flag": "a2.c3.done.safety_checks.exit"}]}, {"not": {"eq": {"state": "a2.s.C1Q3.status", "value": "done"}}}]}`.

```text
Je préfère deux repères qui se
répondent. Je peux manquer le
```

```text
premier.
```

#### a2.c3.dlg.site_safe

**Marin — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.safety_checks.entry"}, {"flag": "a2.c3.done.safety_checks.load"}, {"flag": "a2.c3.done.safety_checks.exit"}]}`.

```text
Nous avons un aller, un arrêt
pour la charge et un retour.
```

```text
Mon équipe effectue la
manutention. Le passage est
```

```text
stable.
```

Effets proposés : `[{"set_flag": "a2.c3.done.site_safe"}]`.

### C3.3 — Montage

#### a2.c3.dlg.support_plate

**Notes de terrain — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.site_safe"}]}`.

```text
La référence correspond au
modèle côtier. Deux trous
```

```text
neufs entourent l'emplacement
d'une pièce déposée.
```

Effets proposés : `[{"set_flag": "a2.c3.known.support_plate"}]`.

#### a2.c3.dlg.command_cable

**Notes de terrain — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.site_safe"}]}`.

```text
Le câble rejoint un boîtier de
commande, pas seulement un
```

```text
appareil d'enregistrement.
```

Effets proposés : `[{"set_flag": "a2.c3.known.command_cable"}]`.

#### a2.c3.dlg.local_scale

**Notes de terrain — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.site_safe"}]}`.

```text
Après chaque impulsion, la
commande revient au même
```

```text
réglage. Le repère de décharge
locale n'est plus relié.
```

Effets proposés : `[{"set_flag": "a2.c3.known.local_scale"}]`.

#### a2.c3.dlg.iris_field_sheet

**Iris — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.site_safe"}]}`.

```text
Ce montage peut agir sur le
site. Ma fiche disait
```

```text
seulement suivi. Gardons-la :
elle montre ce que les équipes
```

```text
pouvaient croire.
```

Effets proposés : `[{"set_flag": "a2.c3.known.iris_field_sheet"}]`.

#### a2.c3.dlg.terrain_reprise

**Pierre — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
Le boîtier commande quelque
chose. Pour comprendre ce qui
```

```text
a été remplacé, retrouvons les
versions des plans. Ne le
```

```text
coupons pas au hasard.
```

### C3.4 — Mode local

#### a2.c3.dlg.local_procedure

**Marin — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
Les plans et la procédure sont
là. Je peux retirer la
```

```text
commande distante sans fermer
la décharge locale. Iris note
```

```text
l'heure ; tu surveilles le
repère.
```

Choix :
- Prêt → `a2.c3.dlg.local_mode`.
- Relire la procédure → `a2.c3.dlg.local_relire`.
- Plus tard → `a2.c3.dlg.local_tard`.

#### a2.c3.dlg.local_mode

**Marin — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
Quand tu seras prêt, mon
équipe applique la procédure
```

```text
du chantier. Le réglage local
est rétabli. Lis maintenant le
```

```text
résultat du test.
```

Effets proposés : `[{"set_flag": "a2.c3.done.local_mode"}]`.

#### a2.c3.dlg.test_resultat

**Iris — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.local_mode"}]}`.

```text
À conditions égales, la
réponse a changé. Cela établit
```

```text
ce que faisait ce montage ici,
pas dans tout Hoenn.
```

Effets proposés : `[{"set_flag": "a2.c3.known.controlled_result"}]`.

#### a2.c3.dlg.pierre_resultat

**Pierre — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.controlled_result"}]}`.

```text
Une preuve locale solide vaut
mieux qu'une explication
```

```text
générale trop tôt.
```

### C3.5 — Examen public

#### a2.c3.dlg.aster_entree

**Aster — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.controlled_result"}]}`.

```text
J'ai signé la modification.
Les anciens limiteurs ne
```

```text
prévoyaient pas ces
variations. Attendre comporte
```

```text
aussi un risque.
```

#### a2.c3.dlg.pierre_objection

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.controlled_result"}]}`.

```text
Vos équipes ont reçu une fiche
parlant seulement de suivi.
```

```text
Elles ne pouvaient pas évaluer
ce qu'on leur demandait.
```

#### a2.c3.dlg.aster_questions

**Aster — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c3.known.controlled_result"}]}`.

```text
J'ai fait simplifier les
fiches pour le déploiement. Je
```

```text
vois maintenant ce qu'elles
ont masqué. Que veux-tu
```

```text
demander ?
```

Choix :
- Le test → `a2.c3.dlg.aster_test`.
- Qui a choisi le risque ? → `a2.c3.dlg.aster_risque`.
- Pourquoi continuer ? → `a2.c3.dlg.aster_arret`.

#### a2.c3.dlg.aster_test

**Aster — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c3.known.controlled_result"}]}`.

```text
Je ne conteste pas le résultat
local. Un arrêt général peut
```

```text
avoir des effets ailleurs ; il
faut les calculer.
```

Suite : `a2.c3.dlg.examen_note`.

#### a2.c3.dlg.aster_risque

**Aster — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c3.known.controlled_result"}]}`.

```text
Moi. J'ai accepté une
redistribution transitoire des
```

```text
contraintes, pensant ce coût
inférieur à une nouvelle
```

```text
catastrophe.
```

Suite : `a2.c3.dlg.examen_note`.

#### a2.c3.dlg.aster_arret

**Aster — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c3.known.controlled_result"}]}`.

```text
Le danger ne disparaît pas
avec l'instrument. Cherchons
```

```text
un arrêt qui protège aussi les
autres sites.
```

Suite : `a2.c3.dlg.examen_note`.

#### a2.c3.dlg.examen_note

**Roxanne — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.controlled_result"}]}`.

```text
La note signée est publique :
maintien du programme malgré
```

```text
les écarts locaux, sous
responsabilité de la
```

```text
direction. Les personnes
exposées doivent pouvoir en
```

```text
discuter.
```

Effets proposés : `[{"set_flag": "a2.c3.known.risk_note"}]`.

#### a2.c3.dlg.examen_fin

**Aster — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.risk_note"}]}`.

```text
Joignez les relevés de
terrain. Ce module restera en
```

```text
mode local pendant l'examen.
Je ne renonce pas au
```

```text
programme.
```

Effets proposés : `[{"set_flag": "a2.c3.done.public_review"}, {"set_flag": "a2.c3.done.suspension_local"}]`.

#### a2.c3.dlg.examen_suite

**Iris — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}]}`.

```text
Que les relevés de terrain
soient joints à chaque
```

```text
décision, pas résumés à notre
place.
```

#### a2.c3.dlg.pierre_pistes

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}]}`.

```text
Nous avons une preuve et un
désaccord. Il faut examiner
```

```text
les alarmes de montagne et la
consommation du réseau
```

```text
électrique.
```

### Combats

#### a2.c3.dlg.roxanne_before

**Roxanne — Mérouville, arène** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}, {"flag": "a2.c3.done.suspension_local"}]}`.

```text
Une réponse doit pouvoir être
retrouvée. Appuie-toi sur ce
```

```text
que le combat t'apprend.
```

#### a2.c3.dlg.roxanne_declined

**Roxanne — Mérouville, arène** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}, {"flag": "a2.c3.done.suspension_local"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c3.dlg.roxanne_retry

**Roxanne — Mérouville, arène** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}, {"flag": "a2.c3.done.suspension_local"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c3.dlg.roxanne_player_defeated

**Roxanne — Mérouville, arène** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}, {"flag": "a2.c3.done.suspension_local"}]}`.

```text
Garde ce que tu as observé.
Le dossier reste ouvert.
```

#### a2.c3.dlg.roxanne_trainer_defeated

**Roxanne — Mérouville, arène** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.public_review"}, {"flag": "a2.c3.done.suspension_local"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c3.battle.roxanne.won"}]`.

#### a2.c3.dlg.roxanne_after

**Roxanne — Mérouville, arène** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c3.battle.roxanne.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

### C3.6 — Mémoire

#### a2.c3.dlg.remise

**Roxanne — Mérouville, arène** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}, {"flag": "a2.c3.done.safety_checks.entry"}, {"flag": "a2.c3.done.safety_checks.load"}, {"flag": "a2.c3.done.safety_checks.exit"}, {"flag": "a2.c3.done.site_safe"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}, {"flag": "a2.c3.done.local_mode"}, {"flag": "a2.c3.known.controlled_result"}, {"flag": "a2.c3.known.risk_note"}, {"flag": "a2.c3.done.public_review"}, {"flag": "a2.c3.done.suspension_local"}, {"flag": "a2.c3.battle.roxanne.won"}]}`.

```text
Tu as donné un sens aux
informations, puis tu as agi.
```

```text
Voici la maîtrise Mémoire. Les
plans et le test resteront
```

```text
consultables.
```

Effets proposés : `[{"set_flag": "a2.c3.done.report"}, {"set_flag": "a2.m3"}]`.

#### a2.c3.dlg.timmy_sortie

**Timmy — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.report"}]}`.

```text
Je pars vérifier le chemin des
refuges. Si tu prends l'autre
```

```text
piste, nous comparerons nos
relevés.
```

#### a2.c3.dlg.pierre_sortie

**Pierre — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.report"}]}`.

```text
Tu peux commencer par les
alarmes ou par l'énergie. Nous
```

```text
allons nous répartir les
recherches.
```

### Combats

#### a2.c3.dlg.ouvrier_before

**Ouvrier en pause — Mérouville, Devon** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Ouvrier en pause : Prêt pour
un combat ? Prends le temps de
```

```text
choisir.
```

#### a2.c3.dlg.ouvrier_declined

**Ouvrier en pause — Mérouville, Devon** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c3.dlg.ouvrier_retry

**Ouvrier en pause — Mérouville, Devon** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c3.dlg.ouvrier_player_defeated

**Ouvrier en pause — Mérouville, Devon** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c3.dlg.ouvrier_trainer_defeated

**Ouvrier en pause — Mérouville, Devon** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c3.battle.ouvrier.won"}]`.

#### a2.c3.dlg.ouvrier_after

**Ouvrier en pause — Mérouville, Devon** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c3.battle.ouvrier.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

#### a2.c3.dlg.randonneur_before

**Randonneur — Route 115, chemin côtier** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Randonneur : Prêt pour un
combat ? Prends le temps de
```

```text
choisir.
```

#### a2.c3.dlg.randonneur_declined

**Randonneur — Route 115, chemin côtier** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c3.dlg.randonneur_retry

**Randonneur — Route 115, chemin côtier** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c3.dlg.randonneur_player_defeated

**Randonneur — Route 115, chemin côtier** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c3.dlg.randonneur_trainer_defeated

**Randonneur — Route 115, chemin côtier** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c3.battle.randonneur.won"}]`.

#### a2.c3.dlg.randonneur_after

**Randonneur — Route 115, chemin côtier** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c3.battle.randonneur.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

#### a2.c3.dlg.technicien_before

**Technicien de chantier — Mine du Sillage, galerie proposée** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Technicien de chantier : Prêt
pour un combat ? Prends le
```

```text
temps de choisir.
```

#### a2.c3.dlg.technicien_declined

**Technicien de chantier — Mine du Sillage, galerie proposée** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c3.dlg.technicien_retry

**Technicien de chantier — Mine du Sillage, galerie proposée** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c3.dlg.technicien_player_defeated

**Technicien de chantier — Mine du Sillage, galerie proposée** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c3.dlg.technicien_trainer_defeated

**Technicien de chantier — Mine du Sillage, galerie proposée** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c3.battle.technicien.won"}]`.

#### a2.c3.dlg.technicien_after

**Technicien de chantier — Mine du Sillage, galerie proposée** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c3.battle.technicien.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

### C3Q1 — Les noms sur la plaque

#### a2.c3.dlg.C3Q1_active

**Marin — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Cette plaque a changé de
place. Élise conserve les noms
```

```text
complets de l'équipe de remise
en état.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q1.active"}]`.

### Carnet C3Q1

#### a2.c3.dlg.journal_C3Q1_0

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q1.active"}]}`.

```text
En cours : Voici une copie du
registre.
```

### C3Q1 — Les noms sur la plaque

#### a2.c3.dlg.C3Q1_register_read

**Élise — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q1.active"}]}`.

```text
Voici une copie du registre.
La date et les deux initiales
```

```text
sont encore lisibles sur la
plaque.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q1.register_read"}]`.

### Carnet C3Q1

#### a2.c3.dlg.journal_C3Q1_1

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q1.register_read"}]}`.

```text
En cours : Les deux initiales
et la date correspondent au
```

```text
registre.
```

### C3Q1 — Les noms sur la plaque

#### a2.c3.dlg.C3Q1_names_checked

**Notes de terrain — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q1.register_read"}]}`.

```text
Les deux initiales et la date
correspondent au registre. Les
```

```text
noms sont complets.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q1.names_checked"}]`.

### Carnet C3Q1

#### a2.c3.dlg.journal_C3Q1_2

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q1.names_checked"}]}`.

```text
À rendre : Mon équipe fixe la
plaque près du passage sûr.
```

### C3Q1 — Les noms sur la plaque

#### a2.c3.dlg.C3Q1_done

**Marin — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q1.names_checked"}]}`.

```text
Mon équipe fixe la plaque près
du passage sûr. Il faut
```

```text
parfois un nom pour se
souvenir du travail.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q1.done"}]`.

### Carnet C3Q1

#### a2.c3.dlg.journal_C3Q1_3

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q1.done"}]}`.

```text
Terminé : La demande est
close.
```

### C3Q2 — La caisse sans destination

#### a2.c3.dlg.C3Q2_active

**Employee — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}]}`.

```text
Le client a annulé
l'installation. La caisse est
```

```text
revenue fermée, sans consigne.
Il faut demander avant de la
```

```text
remettre en circuit.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q2.active"}]`.

### Carnet C3Q2

#### a2.c3.dlg.journal_C3Q2_0

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q2.active"}]}`.

```text
En cours : Le numéro de
transport correspond à ce
```

```text
dossier annulé.
```

### C3Q2 — La caisse sans destination

#### a2.c3.dlg.C3Q2_file_matched

**Élise — Devon, archives** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q2.active"}]}`.

```text
Le numéro de transport
correspond à ce dossier
```

```text
annulé.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q2.file_matched"}]`.

### Carnet C3Q2

#### a2.c3.dlg.journal_C3Q2_1

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q2.file_matched"}]}`.

```text
En cours : Cette caisse n'a
jamais été installée.
```

### C3Q2 — La caisse sans destination

#### a2.c3.dlg.C3Q2_unused_confirmed

**Marin — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q2.file_matched"}]}`.

```text
Cette caisse n'a jamais été
installée. Elle doit aller en
```

```text
réserve de contrôle.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q2.unused_confirmed"}]`.

### Carnet C3Q2

#### a2.c3.dlg.journal_C3Q2_2

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q2.unused_confirmed"}]}`.

```text
À rendre : Elle attendra en
réserve avec son historique.
```

### C3Q2 — La caisse sans destination

#### a2.c3.dlg.C3Q2_done

**Employee — Mérouville, Devon** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q2.unused_confirmed"}]}`.

```text
Elle attendra en réserve avec
son historique. Nous savons
```

```text
pourquoi elle n'est pas
repartie.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q2.done"}]`.

### Carnet C3Q2

#### a2.c3.dlg.journal_C3Q2_3

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q2.done"}]}`.

```text
Terminé : La demande est
close.
```

### C3Q3 — Une mesure pour demain

#### a2.c3.dlg.C3Q3_active

**Timmy — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.done.site_safe"}]}`.

```text
Comment saura-t-on que ce lieu
a changé ? Notons deux points
```

```text
stables et une légende pour
les retrouver.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q3.active"}]`.

### Carnet C3Q3

#### a2.c3.dlg.journal_C3Q3_0

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q3.active"}]}`.

```text
En cours : La distance entre
les deux repères stables est
```

```text
consignée.
```

### C3Q3 — Une mesure pour demain

#### a2.c3.dlg.C3Q3_stable_points_read

**Notes de terrain — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q3.active"}]}`.

```text
La distance entre les deux
repères stables est consignée.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q3.stable_points_read"}]`.

### Carnet C3Q3

#### a2.c3.dlg.journal_C3Q3_1

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q3.stable_points_read"}]}`.

```text
En cours : J'ajoute une
légende au croquis.
```

### C3Q3 — Une mesure pour demain

#### a2.c3.dlg.C3Q3_legend_written

**Timmy — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q3.stable_points_read"}]}`.

```text
J'ajoute une légende au
croquis. Demandons à Marin si
```

```text
cet emplacement restera
accessible.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q3.legend_written"}]`.

### Carnet C3Q3

#### a2.c3.dlg.journal_C3Q3_2

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q3.legend_written"}]}`.

```text
En cours : Le premier point
gêne le stockage quotidien.
```

### C3Q3 — Une mesure pour demain

#### a2.c3.dlg.C3Q3_worker_review

**Marin — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q3.legend_written"}]}`.

```text
Le premier point gêne le
stockage quotidien. Celui-ci
```

```text
conviendra mieux aux ouvriers.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q3.worker_review"}]`.

### Carnet C3Q3

#### a2.c3.dlg.journal_C3Q3_3

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q3.worker_review"}]}`.

```text
À rendre : Je pensais au
voyageur ; Marin a pensé à son
```

```text
équipe.
```

### C3Q3 — Une mesure pour demain

#### a2.c3.dlg.C3Q3_done

**Timmy — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m2"}, {"flag": "a2.c3.quest.C3Q3.worker_review"}]}`.

```text
Je pensais au voyageur ; Marin
a pensé à son équipe. Voici un
```

```text
double signé de notre relevé.
```

Effets proposés : `[{"set_flag": "a2.c3.quest.C3Q3.done"}]`.

### Carnet C3Q3

#### a2.c3.dlg.journal_C3Q3_4

**PokéNav — Chantier du Sillage, entrée proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.quest.C3Q3.done"}]}`.

```text
Terminé : La demande est
close.
```

### Panneaux et vie locale

#### a2.c3.dlg.panneau_devon

**Panneau — Mérouville, Devon** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Tableau public : livraisons et
horaires. Aucun colis privé
```

```text
n'est exposé.
```

#### a2.c3.dlg.panneau_entree

**Panneau — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Chantier : visite accompagnée
avec autorisation. Le retour
```

```text
reste libre.
```

#### a2.c3.dlg.repere_route

**Notes de terrain — Route 115, chemin côtier** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Une roche immobile sert de
référence aux deux visées. La
```

```text
balise est désalignée ; cela
ne prouve pas la cause.
```

#### a2.c3.dlg.plan_mine

**Panneau — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Plan local : conserver la
décharge et le chemin de
```

```text
sortie. L'équipe conduit les
opérations.
```

#### a2.c3.dlg.couleur1

**Eleve — Mérouville, Devon** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Je copie les titres des plans.
Mon écriture change plus vite
```

```text
que la pierre !
```

#### a2.c3.dlg.couleur2

**Passante — Route 115, chemin côtier** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Par temps clair, je reconnais
cette roche avant de voir la
```

```text
ville.
```

#### a2.c3.dlg.couleur3

**Ouvriere — Chantier du Sillage, entrée proposée** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Nous laissons toujours un
passage pour ceux qui rentrent
```

```text
après nous.
```

#### a2.c3.dlg.couleur4

**Archiviste — Devon, archives** · phase : `interaction`.

Condition : `{"flag": "a2.m2"}`.

```text
Une date au crayon peut être
utile. Je note aussi qui l'a
```

```text
ajoutée.
```

### Carnet principal

#### a2.c3.dlg.journal_m_0

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.done.briefing"}]}`.

```text
Comparer les archives Devon et
le montage du chantier.
```

#### a2.c3.dlg.journal_m_1

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.done.site_safe"}]}`.

```text
Inspecter le montage et
conserver chaque observation.
```

#### a2.c3.dlg.journal_m_2

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.done.local_mode"}]}`.

```text
Lire le résultat du test
contrôlé.
```

#### a2.c3.dlg.journal_m_3

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.known.controlled_result"}]}`.

```text
Présenter les preuves à
Roxanne et à Pierre.
```

#### a2.c3.dlg.journal_m_4

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.done.public_review"}]}`.

```text
Relever l'épreuve de maîtrise
de Roxanne.
```

#### a2.c3.dlg.journal_m_5

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.done.report"}]}`.

```text
Choisir entre les alarmes et
l'enquête sur l'énergie.
```

### C3.4 — Mode local

#### a2.c3.dlg.local_relire

**Marin — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
L'équipe retire la commande
distante et conserve la
```

```text
décharge locale. Le résultat
sera lu après l'essai.
```

#### a2.c3.dlg.local_tard

**Marin — Mine du Sillage, galerie proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
La procédure reste ici.
Reviens quand tu seras prêt.
```

### Carnet principal

#### a2.c3.dlg.journal_m_etat_archives

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}]}`.

```text
Archives complètes. Inspecte
le montage avec Marin.
```

#### a2.c3.dlg.journal_m_etat_terrain

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
Montage relevé. Retrouve les
versions des plans.
```

#### a2.c3.dlg.journal_m_etat_deux

**PokéNav — Mérouville, Devon** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c3.known.delivery"}, {"flag": "a2.c3.known.limiter_plan"}, {"flag": "a2.c3.known.amendment"}, {"flag": "a2.c3.known.support_plate"}, {"flag": "a2.c3.known.command_cable"}, {"flag": "a2.c3.known.local_scale"}, {"flag": "a2.c3.known.iris_field_sheet"}]}`.

```text
Compare les versions et
prépare le mode local avec
```

```text
l'équipe.
```
