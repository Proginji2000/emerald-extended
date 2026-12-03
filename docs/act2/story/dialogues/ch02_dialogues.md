# Acte II — Chapitre 2 : Ce que garde la côte — Dialogues FR

**STATUS : proposition locale, non intégrée.** Le JSON est la référence. Les identifiants, conditions et effets sont symboliques.

Les boîtes contiennent au plus deux lignes. Les scènes de combat exigent le résultat effectif. Les acquis persistent après une défaite. Les secondaires ne conditionnent pas la maîtrise.

Le graphe est éditorial ; les accès, la largeur en pixels, les sauvegardes et les scripts restent à qualifier. Les effets sont idempotents ; la maîtrise et le rapport sont remis ensemble après victoire.

## Catalogue

### C2.1 — Départ

#### a2.c2.dlg.accueil

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
{PLAYER}, Norman m'a envoyé
ton résumé. Deux balises se
```

```text
contredisent. Un bateau
pourrait passer trop près des
```

```text
rochers. Nous observerons
depuis la terre.
```

Choix :
- Le cap → `a2.c2.dlg.depart_cap`.
- La halte → `a2.c2.dlg.depart_halte`.
- Plus tard → `a2.c2.dlg.depart_tard`.

#### a2.c2.dlg.depart_cap

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Commençons par le cap. La
halte restera accessible.
```

Effets proposés : `[{"set_flag": "a2.c2.done.briefing"}]`.

#### a2.c2.dlg.depart_halte

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Commençons par la halte. Le
cap restera accessible.
```

Effets proposés : `[{"set_flag": "a2.c2.done.briefing"}]`.

#### a2.c2.dlg.depart_tard

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Bien sûr. Je garderai le
dossier ici.
```

#### a2.c2.dlg.traversee

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
La traversée locale est
gratuite et accompagnée. Le
```

```text
retour est proposé avant le
départ. Prêt à embarquer ?
```

#### a2.c2.dlg.retour

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
La navette peut te ramener au
quai dès maintenant. Il ne
```

```text
faut rien payer.
```

### C2.2A — Cap

#### a2.c2.dlg.cap_align

**Maëlle — Cap fixe** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
Depuis ce rocher, la pointe
fendue, le sommet bas et la
```

```text
balise formaient une ligne.
Les deux roches sont toujours
```

```text
alignées.
```

Effets proposés : `[{"set_flag": "a2.c2.known.cap_alignment"}]`.

#### a2.c2.dlg.cap_base

**Notes de terrain — Cap fixe** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
La balise est décalée vers
l'intérieur. Sa base porte une
```

```text
trace fraîche. Vague ou
réglage ? La trace ne tranche
```

```text
pas.
```

Effets proposés : `[{"set_flag": "a2.c2.known.cap_base"}]`.

#### a2.c2.dlg.registre_essai

**Iris — Cap fixe** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
Un essai a eu lieu le même
jour. Le registre ne note pas
```

```text
de déplacement de balise.
Cette absence est une
```

```text
question, pas une réponse.
```

Effets proposés : `[{"set_flag": "a2.c2.known.test_date"}]`.

### C2.2B — Halte

#### a2.c2.dlg.gardien_accueil

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
Les visiteurs hésitaient. Le
feu et la balise ne leur
```

```text
indiquaient plus la même côte.
J'ai retenu un bateau au quai.
```

#### a2.c2.dlg.halte_registre

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
Le registre mentionne une
traction brève, puis le calme.
```

```text
Son heure rejoint le dossier
de Clémenti. Copie la ligne ;
```

```text
le registre reste ici.
```

Effets proposés : `[{"set_flag": "a2.c2.known.halt_log"}]`.

#### a2.c2.dlg.halte_align

**{RIVAL} — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}]}`.

```text
Voici le second alignement.
Même si les heures concordent,
```

```text
gardons les feuilles séparées.
Nous pourrons retrouver une
```

```text
erreur.
```

Effets proposés : `[{"set_flag": "a2.c2.known.halt_alignment"}]`.

### C2.3 — Balisage

#### a2.c2.dlg.balise_choix

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}, {"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}]}`.

```text
Comparons les deux vues.
Quelle position garde le
```

```text
chenal dégagé ? Et quel point
vérifier au retour ?
```

Choix :
- Alignement des deux vues → `a2.c2.dlg.balise_plan`.
- Position côté cap seulement → `a2.c2.dlg.balise_erreur`.
- Vérifier encore → `a2.c2.dlg.balise_revoir`.

#### a2.c2.dlg.balise_erreur

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}, {"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}]}`.

```text
Depuis le cap, cela paraît
juste. Depuis la halte, la
```

```text
balise masque encore le
passage. Comparons les deux
```

```text
vues.
```

#### a2.c2.dlg.balise_plan

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}, {"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}]}`.

```text
Les deux alignements fixes
concordent et le chenal reste
```

```text
libre. Mon équipe va déplacer
la balise. Vérifie ensuite
```

```text
depuis le quai.
```

Effets proposés : `[{"set_flag": "a2.c2.done.buoy_plan"}]`.

#### a2.c2.dlg.balise_verifie

**Notes de terrain — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_plan"}]}`.

```text
La balise suit les deux vues.
Un bateau effectue le trajet
```

```text
de contrôle et revient. La
route est lisible ; la cause
```

```text
reste inconnue.
```

Effets proposés : `[{"set_flag": "a2.c2.done.buoy_verified"}]`.

### C2.4 — Grotte

#### a2.c2.dlg.grotte_depart

**Bastien — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}]}`.

```text
Un artisan m'a montré une
pierre près d'un appareil
```

```text
neuf. Allons la lire avant de
déplacer quoi que ce soit.
```

#### a2.c2.dlg.outlet_pattern

**Artisan — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}]}`.

```text
Les signes se répètent autour
des ouvertures. Ce dessin
```

```text
indique une issue à conserver.
Je ne sais pas traduire tout
```

```text
le texte.
```

Effets proposés : `[{"set_flag": "a2.c2.known.outlet_pattern"}]`.

#### a2.c2.dlg.mount_model

**Iris — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}]}`.

```text
Cette bride récente porte une
référence. Elle correspond au
```

```text
modèle noté au passage. Pour
les signes anciens, gardons
```

```text
nos doutes.
```

Effets proposés : `[{"set_flag": "a2.c2.known.mount_model"}]`.

#### a2.c2.dlg.outlet_trace

**Notes de terrain — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}]}`.

```text
La bride réduit l'ouverture.
Une trace fraîche suit son
```

```text
bord, puis rejoint une autre
rigole.
```

Effets proposés : `[{"set_flag": "a2.c2.known.outlet_trace"}]`.

#### a2.c2.dlg.calque

**Artisan — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.known.outlet_pattern"}, {"flag": "a2.c2.known.mount_model"}, {"flag": "a2.c2.known.outlet_trace"}]}`.

```text
Copions les signes lisibles
sans toucher la pierre. Je
```

```text
laisserai les parties
incertaines à leur place dans
```

```text
le dessin.
```

Effets proposés : `[{"set_flag": "a2.c2.done.rubbing"}]`.

#### a2.c2.dlg.depose

**Bastien — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}]}`.

```text
Je demanderai une dépose
contrôlée à l'équipe
```

```text
habilitée. Ne retirons rien
nous-mêmes. Tu peux revenir au
```

```text
quai.
```

### C2.5 — Dossier

#### a2.c2.dlg.synthese

**Bastien — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}, {"flag": "a2.c2.known.outlet_pattern"}, {"flag": "a2.c2.known.mount_model"}, {"flag": "a2.c2.known.outlet_trace"}, {"flag": "a2.c2.done.rubbing"}]}`.

```text
Résumons la route corrigée, la
fixation et les signes.
```

```text
Présente-les dans l'ordre que
tu veux ; nous garderons les
```

```text
trois pièces.
```

#### a2.c2.dlg.synthese_rival

**{RIVAL} — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.rubbing"}]}`.

```text
Les heures rapprochent les
incidents. Les pièces
```

```text
rapprochent les installations.
Il manque encore leur
```

```text
fonction.
```

#### a2.c2.dlg.synthese_iris

**Iris — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.rubbing"}]}`.

```text
Horizon parle de suivi. Ici la
pose a changé le passage de
```

```text
l'eau. J'envoie une demande de
vérification.
```

#### a2.c2.dlg.synthese_fin

**Bastien — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}, {"flag": "a2.c2.known.outlet_pattern"}, {"flag": "a2.c2.known.mount_model"}, {"flag": "a2.c2.known.outlet_trace"}, {"flag": "a2.c2.done.rubbing"}]}`.

```text
Envoyons les mêmes relevés à
Devon. Pierre pourra nous
```

```text
aider à lire les pièces. Viens
ensuite montrer ton appui au
```

```text
combat.
```

Effets proposés : `[{"set_flag": "a2.c2.done.synthesis"}]`.

### Combats

#### a2.c2.dlg.bastien_before

**Bastien — Myokara, arène** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.synthesis"}]}`.

```text
Cherche ton appui. Puis garde
la liberté de le changer.
```

#### a2.c2.dlg.bastien_declined

**Bastien — Myokara, arène** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.synthesis"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c2.dlg.bastien_retry

**Bastien — Myokara, arène** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.synthesis"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c2.dlg.bastien_player_defeated

**Bastien — Myokara, arène** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.synthesis"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c2.dlg.bastien_trainer_defeated

**Bastien — Myokara, arène** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.synthesis"}]}`.

```text
Tu as tenu sans t'enfermer.
Le dossier est prêt.
```

Effets proposés : `[{"set_flag": "a2.c2.battle.bastien.won"}]`.

#### a2.c2.dlg.bastien_after

**Bastien — Myokara, arène** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c2.battle.bastien.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

### C2.6 — Appui

#### a2.c2.dlg.remise

**Bastien — Myokara, arène** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.briefing"}, {"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}, {"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}, {"flag": "a2.c2.done.buoy_plan"}, {"flag": "a2.c2.done.buoy_verified"}, {"flag": "a2.c2.known.outlet_pattern"}, {"flag": "a2.c2.known.mount_model"}, {"flag": "a2.c2.known.outlet_trace"}, {"flag": "a2.c2.done.rubbing"}, {"flag": "a2.c2.done.synthesis"}, {"flag": "a2.c2.battle.bastien.won"}]}`.

```text
Tu as tenu sans t'enfermer.
Voici la maîtrise Appui. Le
```

```text
dossier est prêt pour
Mérouville. N'emporte pas la
```

```text
pierre : emporte nos notes.
```

Effets proposés : `[{"set_flag": "a2.c2.done.report"}, {"set_flag": "a2.m2"}]`.

### Combats

#### a2.c2.dlg.emile_before

**Nageur Émile — Chenaux 105 à 109** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Nageur Émile : Prêt pour un
combat ? Prends le temps de
```

```text
choisir.
```

#### a2.c2.dlg.emile_declined

**Nageur Émile — Chenaux 105 à 109** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c2.dlg.emile_retry

**Nageur Émile — Chenaux 105 à 109** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c2.dlg.emile_player_defeated

**Nageur Émile — Chenaux 105 à 109** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c2.dlg.emile_trainer_defeated

**Nageur Émile — Chenaux 105 à 109** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c2.battle.emile.won"}]`.

#### a2.c2.dlg.emile_after

**Nageur Émile — Chenaux 105 à 109** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c2.battle.emile.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

#### a2.c2.dlg.elise_nageuse_before

**Nageuse Élise — Chenaux 105 à 109** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Nageuse Élise : Prêt pour un
combat ? Prends le temps de
```

```text
choisir.
```

#### a2.c2.dlg.elise_nageuse_declined

**Nageuse Élise — Chenaux 105 à 109** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c2.dlg.elise_nageuse_retry

**Nageuse Élise — Chenaux 105 à 109** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c2.dlg.elise_nageuse_player_defeated

**Nageuse Élise — Chenaux 105 à 109** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c2.dlg.elise_nageuse_trainer_defeated

**Nageuse Élise — Chenaux 105 à 109** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c2.battle.elise_nageuse.won"}]`.

#### a2.c2.dlg.elise_nageuse_after

**Nageuse Élise — Chenaux 105 à 109** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c2.battle.elise_nageuse.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

#### a2.c2.dlg.yann_before

**Marin Yann — Chenaux 105 à 109** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Marin Yann : Prêt pour un
combat ? Prends le temps de
```

```text
choisir.
```

#### a2.c2.dlg.yann_declined

**Marin Yann — Chenaux 105 à 109** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c2.dlg.yann_retry

**Marin Yann — Chenaux 105 à 109** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c2.dlg.yann_player_defeated

**Marin Yann — Chenaux 105 à 109** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c2.dlg.yann_trainer_defeated

**Marin Yann — Chenaux 105 à 109** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c2.battle.yann.won"}]`.

#### a2.c2.dlg.yann_after

**Marin Yann — Chenaux 105 à 109** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c2.battle.yann.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

#### a2.c2.dlg.noe_before

**Marin Noé — Anse des Balises proposée** · phase : `before`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Marin Noé : Prêt pour un
combat ? Prends le temps de
```

```text
choisir.
```

#### a2.c2.dlg.noe_declined

**Marin Noé — Anse des Balises proposée** · phase : `declined`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Entendu. Reviens quand tu
seras prêt.
```

#### a2.c2.dlg.noe_retry

**Marin Noé — Anse des Balises proposée** · phase : `retry`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Une nouvelle tentative ? Tes
observations sont toujours là.
```

#### a2.c2.dlg.noe_player_defeated

**Marin Noé — Anse des Balises proposée** · phase : `player_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Repose ton équipe. Tu peux
revenir sans perdre tes notes.
```

#### a2.c2.dlg.noe_trainer_defeated

**Marin Noé — Anse des Balises proposée** · phase : `trainer_defeated`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Tu as bien lu le terrain.
Merci pour ce combat.
```

Effets proposés : `[{"set_flag": "a2.c2.battle.noe.won"}]`.

#### a2.c2.dlg.noe_after

**Marin Noé — Anse des Balises proposée** · phase : `after`.

Condition : `{"all": [{"flag": "a2.c2.battle.noe.won"}]}`.

```text
Je garde ce combat en mémoire.
Bonne route !
```

### C2Q1 — Deux sacs, deux quais

#### a2.c2.dlg.C2Q1_active

**Manutentionnaire — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}]}`.

```text
Deux sacs identiques, deux
propriétaires. Demande à
```

```text
chacun ce qu'il attend avant
de replacer les étiquettes.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q1.active"}]`.

### Carnet C2Q1

#### a2.c2.dlg.journal_C2Q1_0

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q1.active"}]}`.

```text
En cours : Le mien contient
des outils de couture.
```

### C2Q1 — Deux sacs, deux quais

#### a2.c2.dlg.C2Q1_repairer

**Reparatrice — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q1.active"}]}`.

```text
Le mien contient des outils de
couture. Je travaille ici, à
```

```text
Myokara.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q1.repairer"}]`.

### Carnet C2Q1

#### a2.c2.dlg.journal_C2Q1_1

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q1.repairer"}]}`.

```text
En cours : J'attends du petit
matériel d'amarrage pour la
```

```text
halte.
```

### C2Q1 — Deux sacs, deux quais

#### a2.c2.dlg.C2Q1_keeper

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q1.repairer"}]}`.

```text
J'attends du petit matériel
d'amarrage pour la halte.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q1.keeper"}]`.

### Carnet C2Q1

#### a2.c2.dlg.journal_C2Q1_2

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q1.keeper"}]}`.

```text
À rendre : Couture pour la
réparatrice, amarrage pour la
```

```text
halte.
```

### C2Q1 — Deux sacs, deux quais

#### a2.c2.dlg.C2Q1_done

**Manutentionnaire — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q1.keeper"}]}`.

```text
Couture pour la réparatrice,
amarrage pour la halte. Voilà
```

```text
deux envois identifiés. Merci
!
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q1.done"}]`.

### Carnet C2Q1

#### a2.c2.dlg.journal_C2Q1_3

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q1.done"}]}`.

```text
Terminé : La demande est
close.
```

### C2Q2 — Le carnet de marée

#### a2.c2.dlg.C2Q2_active

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.known.halt_log"}]}`.

```text
Cette page ancienne est vide
après un changement de poste.
```

```text
Peux-tu comparer les deux
bornes ?
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q2.active"}]`.

### Carnet C2Q2

#### a2.c2.dlg.journal_C2Q2_0

**PokéNav — Halte des Amarres** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q2.active"}]}`.

```text
En cours : L'ancienne borne
porte une marque de hauteur.
```

### C2Q2 — Le carnet de marée

#### a2.c2.dlg.C2Q2_old

**Notes de terrain — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q2.active"}]}`.

```text
L'ancienne borne porte une
marque de hauteur.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q2.old"}]`.

### Carnet C2Q2

#### a2.c2.dlg.journal_C2Q2_1

**PokéNav — Halte des Amarres** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q2.old"}]}`.

```text
En cours : La nouvelle borne
est à une autre hauteur.
```

### C2Q2 — Le carnet de marée

#### a2.c2.dlg.C2Q2_new

**Notes de terrain — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q2.old"}]}`.

```text
La nouvelle borne est à une
autre hauteur. Les chiffres ne
```

```text
se comparent pas directement.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q2.new"}]`.

### Carnet C2Q2

#### a2.c2.dlg.journal_C2Q2_2

**PokéNav — Halte des Amarres** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q2.new"}]}`.

```text
En cours : Au dos, mon père
explique son changement de
```

```text
point.
```

### C2Q2 — Le carnet de marée

#### a2.c2.dlg.C2Q2_back_note

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q2.new"}]}`.

```text
Au dos, mon père explique son
changement de point. Il a
```

```text
laissé la page vide
volontairement.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q2.back_note"}]`.

### Carnet C2Q2

#### a2.c2.dlg.journal_C2Q2_3

**PokéNav — Halte des Amarres** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q2.back_note"}]}`.

```text
À rendre : Il a refusé de
faire semblant que deux
```

```text
mesures étaient la même.
```

### C2Q2 — Le carnet de marée

#### a2.c2.dlg.C2Q2_done

**Gardien — Halte des Amarres** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q2.back_note"}]}`.

```text
Il a refusé de faire semblant
que deux mesures étaient la
```

```text
même. Merci d'avoir vérifié.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q2.done"}]`.

### Carnet C2Q2

#### a2.c2.dlg.journal_C2Q2_4

**PokéNav — Halte des Amarres** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q2.done"}]}`.

```text
Terminé : La demande est
close.
```

### C2Q3 — La pierre qui chante

#### a2.c2.dlg.C2Q3_active

**Artisan — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.done.buoy_verified"}]}`.

```text
Cette cavité résonnait
autrement. Même sans le son,
```

```text
une vibration se voit sur ce
fil. Cherchons sans détacher
```

```text
la pierre.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q3.active"}]`.

### Carnet C2Q3

#### a2.c2.dlg.journal_C2Q3_0

**PokéNav — Grotte Granite, terrasse proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q3.active"}]}`.

```text
En cours : La première fissure
rejoint la cavité.
```

### C2Q3 — La pierre qui chante

#### a2.c2.dlg.C2Q3_crack1

**Notes de terrain — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q3.active"}]}`.

```text
La première fissure rejoint la
cavité.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q3.crack1"}]`.

### Carnet C2Q3

#### a2.c2.dlg.journal_C2Q3_1

**PokéNav — Grotte Granite, terrasse proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q3.crack1"}]}`.

```text
En cours : La seconde fissure
laisse passer un filet d'air.
```

### C2Q3 — La pierre qui chante

#### a2.c2.dlg.C2Q3_crack2

**Notes de terrain — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q3.crack1"}]}`.

```text
La seconde fissure laisse
passer un filet d'air.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q3.crack2"}]`.

### Carnet C2Q3

#### a2.c2.dlg.journal_C2Q3_2

**PokéNav — Grotte Granite, terrasse proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q3.crack2"}]}`.

```text
En cours : Une touffe encombre
un conduit moderne voisin.
```

### C2Q3 — La pierre qui chante

#### a2.c2.dlg.C2Q3_conduit

**Notes de terrain — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q3.crack2"}]}`.

```text
Une touffe encombre un conduit
moderne voisin.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q3.conduit"}]`.

### Carnet C2Q3

#### a2.c2.dlg.journal_C2Q3_3

**PokéNav — Grotte Granite, terrasse proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q3.conduit"}]}`.

```text
En cours : Je dégage le
conduit, puis j'actionne le
```

```text
soufflet.
```

### C2Q3 — La pierre qui chante

#### a2.c2.dlg.C2Q3_cleared

**Artisan — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q3.conduit"}]}`.

```text
Je dégage le conduit, puis
j'actionne le soufflet. Tu
```

```text
peux lire le résultat sur le
fil.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q3.cleared"}]`.

### Carnet C2Q3

#### a2.c2.dlg.journal_C2Q3_4

**PokéNav — Grotte Granite, terrasse proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q3.cleared"}]}`.

```text
À rendre : Le fil vibre à
nouveau.
```

### C2Q3 — La pierre qui chante

#### a2.c2.dlg.C2Q3_done

**Artisan — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.m1"}, {"flag": "a2.c2.quest.C2Q3.cleared"}]}`.

```text
Le fil vibre à nouveau. Nous
avons rendu de la place au
```

```text
chant. Voici un dessin pour
ton carnet.
```

Effets proposés : `[{"set_flag": "a2.c2.quest.C2Q3.done"}]`.

### Carnet C2Q3

#### a2.c2.dlg.journal_C2Q3_5

**PokéNav — Grotte Granite, terrasse proposée** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.quest.C2Q3.done"}]}`.

```text
Terminé : La demande est
close.
```

### Panneaux et vie locale

#### a2.c2.dlg.panneau_quai

**Panneau — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Navette locale : retour au
quai proposé avant chaque
```

```text
départ.
```

#### a2.c2.dlg.panneau_cap

**Panneau — Cap fixe** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Repères fixes : pointe fendue
et sommet bas. Observer depuis
```

```text
la terre.
```

#### a2.c2.dlg.panneau_grotte

**Panneau — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Galerie de visite : conserver
les pierres et laisser libre
```

```text
la sortie.
```

#### a2.c2.dlg.chenal_nord

**Notes de terrain — Chenaux 105 à 109** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Relevé 105 et 106 : flèche
nord.
```

#### a2.c2.dlg.chenal_est

**Notes de terrain — Chenaux 105 à 109** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Relevé 107 et 108 : flèche
est.
```

#### a2.c2.dlg.chenal_sud

**Notes de terrain — Chenaux 105 à 109** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Relevé 109 : flèche sud.
```

#### a2.c2.dlg.anse_pupitre

**Panneau — Anse des Balises proposée** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Ordre des chenaux : 105 et
106, puis 107 et 108, puis
```

```text
109. Les directions restent
modifiables.
```

#### a2.c2.dlg.couleur1

**Fileuse — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Le sel raidit les cordes. Je
les rince pendant que les
```

```text
bateaux dorment.
```

#### a2.c2.dlg.couleur2

**Enfant — Myokara, quai** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Je compte les voiles depuis le
banc. Une mouette ne compte
```

```text
pas comme un bateau !
```

#### a2.c2.dlg.couleur3

**Pecheuse — Halte des Amarres** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Mon repas refroidit, mais la
mer ne lit pas les horaires.
```

#### a2.c2.dlg.couleur4

**Visiteur — Grotte Granite, terrasse proposée** · phase : `interaction`.

Condition : `{"flag": "a2.m1"}`.

```text
Une pierre peut raconter sa
forme sans qu'on lui invente
```

```text
une voix.
```

### Carnet principal

#### a2.c2.dlg.journal_m_0

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.done.briefing"}]}`.

```text
Comparer les repères du cap et
de la halte.
```

#### a2.c2.dlg.journal_m_1

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.known.cap_alignment"}]}`.

```text
Compléter les deux relevés.
Une position seule ne suffit
```

```text
pas.
```

#### a2.c2.dlg.journal_m_2

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.done.buoy_plan"}]}`.

```text
Vérifier la balise depuis le
quai après la pose.
```

#### a2.c2.dlg.journal_m_3

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.done.buoy_verified"}]}`.

```text
Rejoindre Bastien pour
examiner la pierre et la
```

```text
fixation.
```

#### a2.c2.dlg.journal_m_4

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.done.rubbing"}]}`.

```text
Présenter le dossier côtier à
Bastien.
```

#### a2.c2.dlg.journal_m_5

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.done.synthesis"}]}`.

```text
Relever l'épreuve de maîtrise
de Bastien.
```

#### a2.c2.dlg.journal_m_6

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.done.report"}]}`.

```text
Dossier terminé. Le porter à
Mérouville.
```

### C2.3 — Balisage

#### a2.c2.dlg.balise_revoir

**Maëlle — Myokara, quai** · phase : `interaction`.

Condition : `{"all": [{"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}, {"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}]}`.

```text
Relis les deux vues. Le chenal
doit rester dégagé au retour.
```

### Carnet principal

#### a2.c2.dlg.journal_m_etat_cap

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}]}`.

```text
Le cap est relevé. Termine le
relevé de la halte.
```

#### a2.c2.dlg.journal_m_etat_halte

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}]}`.

```text
La halte est relevée. Termine
le relevé du cap.
```

#### a2.c2.dlg.journal_m_etat_deux

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.known.cap_alignment"}, {"flag": "a2.c2.known.cap_base"}, {"flag": "a2.c2.known.test_date"}, {"flag": "a2.c2.known.halt_log"}, {"flag": "a2.c2.known.halt_alignment"}]}`.

```text
Deux vues réunies. Propose un
balisage à Maëlle.
```

#### a2.c2.dlg.journal_m_etat_grotte

**PokéNav — Myokara, quai** · phase : `carnet`.

Condition : `{"all": [{"flag": "a2.c2.known.outlet_pattern"}, {"flag": "a2.c2.known.mount_model"}, {"flag": "a2.c2.known.outlet_trace"}]}`.

```text
Copie les signes, puis
présente le dossier.
```
