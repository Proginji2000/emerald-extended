# Acte II — Chapitre 1 : La même eau — Dialogues FR

**STATUS : rédaction proposée, locale et non intégrée.** Catalogue original, sans reprise de texte du jeu. Noms et annexes proposés dans les sources conservés. Le JSON est la référence de ce document.

## Périmètre et prérequis

Le rapport du pilote est déjà clôturé (`P_REPORTED`). Ce catalogue ajoute la conversation suivante. Il couvre C1.1 à C1.6, les trois secondaires, cinq interlocuteurs de combat dont Norman, les panneaux, les indices, seize PNJ de couleur locale et le carnet par palier. Aucun texte du pilote, badge d’origine ou accès vanilla n’est remplacé.

FAIT de format : `ee_validate.py` attend `schema: 1` et une liste de dialogues. `passage/pack.json` est un pack `ee-pack/1` archivé dont les pages sont des listes de lignes. Ici, `boxes` conserve exactement ce découpage. Les champs `speaker`, `map` et `condition` l’enrichissent. Ce catalogue ne se passe pas à `ee apply`.

Chaque boîte contient une ou deux lignes. Les retours affichés ci-dessous sont de vraies lignes dans la liste JSON. Les seuls jetons utilisés sont `{PLAYER}` et `{RIVAL}`. Les menus sont des métadonnées ; leurs libellés sont fournis, mais leur mise en page moteur reste à qualifier.

## Contrat de progression et reprise

Les conditions sont symboliques. `flag` et `not_flag` lisent un booléen ; `all`, `any` et `not` composent des conditions ; `eq` lit un statut de quête. Un flag absent vaut faux. Les secondaires commencent à `absent`. `P_REPORTED` se lit dans le pilote, sans nouvelle allocation.

`effects_proposed` décrit un besoin d’intégration à la clôture de l’interaction. Rien n’est exécuté par ce fichier. Les remises de M1 et des trois secondaires doivent être idempotentes et atomiques. Une défaite conserve toutes les observations. Un dialogue de défaite de dresseur exige une victoire effective du joueur ; sa condition persistante seule ne suffit pas.

Les repères de livraison correspondent aux membres `start`, `shelter`, `return` de `route_checks`. Ceux de Timmy correspondent à `tree`, `stone`, `bridge` de `landmarks`. Les choix de trajet et la synthèse nomment leurs branches conditionnelles dans le JSON. Les choix de conseil à Timmy convergent après les trois inspections.

Le carnet choisit une entrée vraie par quête, de la priorité la plus élevée à la plus basse. Aucune quête inconnue ne possède d’entrée par défaut. L’historique ajoute seulement les observations acquises. La lettre d’Odile peut découvrir sa demande ; seule Odile reçoit sa réponse et clôt la quête.

Les dix lieux sont des ancrages éditoriaux virtuels. Le graphe du manifeste sert au contrôle statique et ne prouve aucune liaison cartographique. I et III ne contiennent qu’un point sûr témoin. Les PNJ mobiles n’ont qu’une présence à la fois. Si les rendez-vous par ellipse ne sont pas qualifiés, maintenir la variante locale jusqu’à remise.

**STOP avant intégration** si une allocation native, un accès cartographique ou un résultat de combat reste incertain. Le point de reprise est ce catalogue et les états logiques des sources.

## Inventaire

- 207 dialogues ; 527 boîtes ; 18 entrées courantes et 9 notes historiques du PokéNav.
- 16 PNJ de couleur locale distincts, sans compter les personnages clés et les quatre dresseurs facultatifs.
- C1-M et C1Q1 à C1Q3. M1 n’exige aucune secondaire.
- Aucun script, équipe, niveau ou identifiant natif ajouté. Les IDs de texte virtuels ne sont uniques que dans ce manifeste.

## Vérification et limites

La largeur en pixels, la charmap, les sauvegardes, les déplacements sans CS, les combats et le rendu sur Android/3DS restent NOT MEASURED sans les moyens correspondants. La relecture distincte relève de l’orchestrateur ; aucun second agent n’est lancé par ce worker.

Les contrôles suivants ont réellement été exécutés le 3 décembre 2026. Ils ne constituent pas une acceptation du contenu ni une qualification en jeu.

| Contrôle | Résultat et limite |
| --- | --- |
| `python3 -I tools/workshop/ee_validate.py --json docs/act2/story/dialogues/ch01_dialogues.json` | PASS, code 0, `errors: []`, `warnings: []`. Contrôles statiques implémentés seulement. |
| Suite `unittest` de `tools/workshop/tests` | 166 tests, `OK`. Exécution isolée avec bytecode désactivé et fichiers temporaires sous ce répertoire, puis nettoyés. Aucun test ajouté ou outil modifié. |
| Contrôles ciblés en lecture seule | 207 dialogues ; 92 références de choix/suites ; 22 états principaux examinés ; 8 combinaisons de repères du trajet ; 40 états de carnet secondaire ; 5 interlocuteurs de combat ; 16 PNJ de couleur locale ; empreintes des 5 sources inchangées. PASS. |
| `--engine-tree build/upstream` | NOT MEASURED : `build/upstream` absent ; aucun arbre synthétique substitué pour le catalogue. |
| Relecture distincte et rendu en jeu | NOT MEASURED dans ce lot. À effectuer par le coordinateur. |

Le validateur laisse les points suivants dans `not_measured` : borne des capacités et légalité par espèce ; correspondance Dex national vers identifiants internes ; poids vers créneaux Gen III ; évolutions, niveaux minimaux et objets ; hauteur de `FONT_NORMAL` ; largeur en pixels sans arbre. Les quatre premiers points sont génériques : ce catalogue ne contient ni équipe ni rencontre.

FAIT : `ee_validate` ignore les conditions, les transitions, le carnet et les effets supplémentaires. Les contrôles ciblés vérifient seulement leur cohérence éditoriale sur les états cités. Ils ne simulent ni scripts, ni géographie, ni sauvegarde, ni résultat de combat.

La suite a été lancée par un harnais Python en entrée standard : `python3 -I -B -`. Il fixe `tempfile.tempdir` au répertoire autorisé et ajoute `-B` aux sous-processus Python des tests. La découverte reste `unittest.defaultTestLoader.discover('tools/workshop/tests')`, puis `unittest.TextTestRunner(verbosity=1).run(suite)`. La dernière ligne réelle est `OK` après `Ran 166 tests`.

Les boîtes et les libellés utilisent des apostrophes, tirets et guillemets simples. Les lignes restent sous 32 caractères. Ce plafond est une précaution éditoriale, sans équivalence démontrée avec 208 pixels. Les `entry_modes` distinguent les interactions, les suites internes et les événements de combat. À un interlocuteur, donner priorité aux quêtes découvertes et aux étapes principales avant la phrase de foule.

## Lecture des dialogues

Les locuteurs, lieux, conditions et effets ci-dessous sont des indications de production. Seules les lignes entre clôtures de code constituent les boîtes destinées à l’affichage. Les libellés de choix sont indiqués séparément.


### C1.1 — Ce qu’un relevé ne dit pas

#### a2.c1.dlg.seko_ouverture

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"not_flag":"a2.c1.done.briefing"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
{PLAYER}, ton relevé est bien
ici. L'appareil du passage est
```

Boîte 2 :

```text
récent. Nous ignorons encore son
rôle.
```

Boîte 3 :

```text
Norman a reçu deux témoignages
près de Clémenti. L'eau aurait
```

Boîte 4 :

```text
bougé très vite, à deux
endroits.
```

Boîte 5 :

```text
Comparons ce que les habitants
ont vu avec les traces du
```

Boîte 6 :

```text
terrain.
```

Choix :

- Que sait Norman ? → `a2.c1.dlg.seko_savoir`.
- Où commencer ? → `a2.c1.dlg.seko_depart`.
- Plus tard. → `a2.c1.dlg.seko_refus`.

#### a2.c1.dlg.seko_savoir

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"not_flag":"a2.c1.done.briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Les deux variations seraient
proches dans le temps. Il nous
```

Boîte 2 :

```text
faut les heures et leur
contexte.
```

Boîte 3 :

```text
Le sigle du passage ne nous dit
pas qui a causé cette montée.
```

Suite : `a2.c1.dlg.seko_questions`.

#### a2.c1.dlg.seko_depart

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"not_flag":"a2.c1.done.briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Norman t'attend à Clémenti. Ton
premier titre reste le tien ;
```

Boîte 2 :

```text
cette enquête sert à autre
chose.
```

Suite : `a2.c1.dlg.seko_questions`.

#### a2.c1.dlg.seko_questions

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"not_flag":"a2.c1.done.briefing"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Veux-tu un autre détail, ou
aller voir Norman ?
```

Choix :

- Que sait Norman ? → `a2.c1.dlg.seko_savoir`.
- Où commencer ? → `a2.c1.dlg.seko_depart`.
- Je vais le voir. → `a2.c1.dlg.seko_accord`.
- Plus tard. → `a2.c1.dlg.seko_refus`.

#### a2.c1.dlg.seko_accord

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"not_flag":"a2.c1.done.briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Merci. Garde ce que tu
constates, même si cela
```

Boîte 2 :

```text
contredit notre première idée.
```

Effets proposés : `[{"set_flag":"a2.c1.done.briefing"}]`.

Note de production : Découvre C1-M seulement à la clôture de cet accord.

#### a2.c1.dlg.seko_refus

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"not_flag":"a2.c1.done.briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Je garde les feuilles ici.
Reviens quand tu voudras poser
```

Boîte 2 :

```text
la suite des questions.
```

#### a2.c1.dlg.seko_reprise

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.report"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Norman t'attend à Clémenti. Si
tu as déjà commencé, garde tes
```

Boîte 2 :

```text
notes et poursuis ce qui manque.
```

#### a2.c1.dlg.seko_fin

**Professeur Seko — Laboratoire de Seko, Bourg-en-Vol** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.report"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Deux lieux, deux témoins et des
traces à relire : notre question
```

Boîte 2 :

```text
est mieux posée.
```

Boîte 3 :

```text
Maëlle pourra poursuivre sur la
côte. Tu peux aussi prendre le
```

Boîte 4 :

```text
temps de revenir ici.
```

### C1.2 — Le détour et le titre

#### a2.c1.dlg.norman_avance

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"not_flag":"a2.c1.done.briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Seko a reçu ton relevé.
Parle-lui quand tu voudras en
```

Boîte 2 :

```text
examiner la suite.
```

Note de production : Ne remplace aucun dialogue de l’arène originale.

#### a2.c1.dlg.norman_accueil

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Ton titre te précède, {PLAYER}.
Ici, il ne choisira pas le
```

Boîte 2 :

```text
chemin à notre place.
```

Suite : `a2.c1.dlg.leonie_colis`.

#### a2.c1.dlg.leonie_colis

**Léonie — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
J'ai porté les mêmes colis deux
fois. Une trace était côté
```

Boîte 2 :

```text
intérieur, l'autre vers la côte.
```

Boîte 3 :

```text
Le chemin haut me convient. Mais
je veux savoir par où je
```

Boîte 4 :

```text
reviens.
```

Suite : `a2.c1.dlg.norman_consigne`.

#### a2.c1.dlg.norman_consigne

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Va voir les deux repères.
Demande quand ils ont changé,
```

Boîte 2 :

```text
puis regarde les traces.
```

Boîte 3 :

```text
Nous choisirons ensuite avec
Léonie.
```

Suite : `a2.c1.dlg.rival_averse`.

#### a2.c1.dlg.rival_averse

**{RIVAL} — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
J'ai noté les averses. Elles ne
tombent pas partout au même
```

Boîte 2 :

```text
moment.
```

Boîte 3 :

```text
Écrire seulement "il a plu"
ferait disparaître ce qui nous
```

Boîte 4 :

```text
gêne.
```

Suite : `a2.c1.dlg.timmy_depart`.

#### a2.c1.dlg.timmy_depart

**Timmy — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Je vais comparer les repères du
chemin haut. Nous pourrons
```

Boîte 2 :

```text
mettre nos dessins côte à côte.
```

Suite : `a2.c1.dlg.norman_choix`.

Note de production : Scène principale ; n’accepte pas C1Q3 à la place du joueur.

#### a2.c1.dlg.norman_choix

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Quel secteur veux-tu situer en
premier ?
```

Choix :

- Le repère intérieur. → `a2.c1.dlg.norman_interieur`.
- Le repère côtier. → `a2.c1.dlg.norman_cote`.
- Je décide sur place. → `a2.c1.dlg.norman_libre`.

#### a2.c1.dlg.norman_interieur

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
La riveraine te montrera le
trait près de son linge.
```

Boîte 2 :

```text
Parle-lui et regarde la marque.
```

Effets proposés : `[{"set_flag":"a2.c1.done.norman_briefing"}]`.

#### a2.c1.dlg.norman_cote

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Léonie te montrera la corde au
point de retour côtier. Regarde
```

Boîte 2 :

```text
aussi la trace.
```

Effets proposés : `[{"set_flag":"a2.c1.done.norman_briefing"}]`.

#### a2.c1.dlg.norman_libre

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Les deux secteurs restent à
comparer. Tu peux commencer par
```

Boîte 2 :

```text
celui qui te convient.
```

Effets proposés : `[{"set_flag":"a2.c1.done.norman_briefing"}]`.

#### a2.c1.dlg.norman_reprise_enquete

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not":{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Associe une parole à une trace
sur chaque site. Une promenade
```

Boîte 2 :

```text
seule ne remplit pas le carnet.
```

#### a2.c1.dlg.norman_reprise_trajet

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Tu as les deux observations.
Rejoins Léonie au panneau de
```

Boîte 2 :

```text
livraison pour préparer le
retour.
```

#### a2.c1.dlg.norman_reprise_synthese

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Tes feuilles sont prêtes.
Comparons-les ensemble.
```

Suite : `a2.c1.dlg.synthese_ouverture`.

### C1.3A — Le linge et la marque

#### a2.c1.dlg.riveraine_temoignage

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.known.inland_witness"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'étendais le linge. L'eau a
touché le trait du milieu, puis
```

Boîte 2 :

```text
elle est redescendue.
```

Boîte 3 :

```text
Le soleil éclairait encore le
mur. La terre au-dessus du trait
```

Boîte 4 :

```text
était sèche.
```

Suite : `a2.c1.dlg.riveraine_questions`.

Effets proposés : `[{"set_flag":"a2.c1.known.inland_witness"}]`.

#### a2.c1.dlg.riveraine_questions

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Qu'est-ce que tu veux noter ?
```

Choix :

- Cela arrive souvent ? → `a2.c1.dlg.riveraine_frequence`.
- Quel trait ? → `a2.c1.dlg.riveraine_trait`.
- Merci. → `a2.c1.dlg.riveraine_salut`.

#### a2.c1.dlg.riveraine_frequence

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Après les grosses pluies, oui.
Mais cette fois, la terre autour
```

Boîte 2 :

```text
n'avait pas eu le temps de
boire.
```

Suite : `a2.c1.dlg.riveraine_questions`.

#### a2.c1.dlg.riveraine_trait

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Le trait du milieu, gravé après
une crue. Il reste sur le mur
```

Boîte 2 :

```text
quand ma mémoire hésite.
```

Suite : `a2.c1.dlg.riveraine_questions`.

#### a2.c1.dlg.riveraine_salut

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Le mur est juste là. Tu peux le
regarder sans passer dans l'eau.
```

#### a2.c1.dlg.marque_interieure

**Notes de terrain — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Un ancien trait de crue est
gravé dans le mur. Une trace
```

Boîte 2 :

```text
fraîche le rejoint et
s'interrompt.
```

Boîte 3 :

```text
La terre plus haut est sèche.
```

Effets proposés : `[{"set_flag":"a2.c1.known.inland_mark"}]`.

#### a2.c1.dlg.indice_parole_interieure

**Notes de terrain — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"flag":"a2.c1.known.inland_mark"},{"not_flag":"a2.c1.known.inland_witness"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La trace est notée. La riveraine
peut dire quand l'eau l'a
```

Boîte 2 :

```text
touchée.
```

#### a2.c1.dlg.indice_marque_interieure

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"flag":"a2.c1.known.inland_witness"},{"not_flag":"a2.c1.known.inland_mark"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Tu as noté mes paroles.
Compare-les au trait du milieu,
```

Boîte 2 :

```text
sur ce mur.
```

#### a2.c1.dlg.riveraine_relecture

**La riveraine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je garde ce trait. Si l'eau
revient, nous aurons autre chose
```

Boîte 2 :

```text
qu'un souvenir à comparer.
```

### C1.3B — Le quai sans vent

#### a2.c1.dlg.leonie_corde

**Léonie — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La corde s'est tendue d'un coup.
J'ai cherché le bateau qui
```

Boîte 2 :

```text
tirait dessus. Il n'y en avait
pas.
```

Boîte 3 :

```text
C'était au moment où la
riveraine étendait encore son
```

Boîte 4 :

```text
linge.
```

Effets proposés : `[{"set_flag":"a2.c1.known.coast_witness"}]`.

Note de production : Le témoignage conserve son repère horaire ; aucune heure chiffrée inventée.

#### a2.c1.dlg.marque_cotiere

**Notes de terrain — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La marque fraîche est courte.
Elle s'arrête sans les lignes
```

Boîte 2 :

```text
laissées par une montée lente.
```

Effets proposés : `[{"set_flag":"a2.c1.known.coast_mark"}]`.

#### a2.c1.dlg.rival_coincidence

**{RIVAL} — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Les moments concordent avec le
premier témoignage. Les averses,
```

Boîte 2 :

```text
elles, diffèrent.
```

Boîte 3 :

```text
Je garde les deux feuilles. Nous
avons encore à expliquer ce
```

Boîte 4 :

```text
rapprochement.
```

#### a2.c1.dlg.rival_pas_encore

**{RIVAL} — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]},{"not":{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je note le moment. Il nous faut
aussi le témoignage et la marque
```

Boîte 2 :

```text
du secteur intérieur.
```

#### a2.c1.dlg.indice_parole_cotiere

**Notes de terrain — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"flag":"a2.c1.known.coast_mark"},{"not_flag":"a2.c1.known.coast_witness"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La trace est relevée. Demande à
Léonie ce qu'elle a vu au point
```

Boîte 2 :

```text
de retour.
```

#### a2.c1.dlg.indice_marque_cotiere

**Léonie — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"flag":"a2.c1.known.coast_witness"},{"not_flag":"a2.c1.known.coast_mark"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La corde était ici. Regarde
aussi la marque récente, au bord
```

Boîte 2 :

```text
du quai.
```

#### a2.c1.dlg.iris_presentation

**Iris — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.known.horizon_name"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je m'appelle Iris. Je relève les
variations pour Horizon depuis
```

Boîte 2 :

```text
la crise.
```

Boîte 3 :

```text
Je suis observatrice. Les
décisions d'essai ne passent pas
```

Boîte 4 :

```text
par moi.
```

Boîte 5 :

```text
Mon instrument a enregistré une
impulsion. Voici une copie ;
```

Boîte 6 :

```text
garde aussi la parole des
habitants.
```

Suite : `a2.c1.dlg.iris_questions`.

Effets proposés : `[{"set_flag":"a2.c1.known.horizon_name"},{"set_flag":"a2.c1.known.iris_reading"}]`.

#### a2.c1.dlg.iris_questions

**Iris — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"flag":"a2.c1.known.horizon_name"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Que veux-tu comparer ?
```

Choix :

- Le sigle du passage. → `a2.c1.dlg.iris_sigle`.
- Vous avez vu la montée ? → `a2.c1.dlg.iris_montee`.
- Rien pour le moment. → fermer sans effet.

#### a2.c1.dlg.iris_sigle

**Iris — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.horizon_name"}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Ce logo peut être le nôtre. Le
numéro de montage nous apprendra
```

Boîte 2 :

```text
plus que sa seule forme.
```

Boîte 3 :

```text
Je ne peux pas attribuer une
montée d'eau à partir d'un
```

Boîte 4 :

```text
sigle.
```

Suite : `a2.c1.dlg.iris_questions`.

#### a2.c1.dlg.iris_montee

**Iris — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.horizon_name"}]}`.

Entrée : `choix`.

Boîte 1 :

```text
J'ai vu la traction et gardé la
mesure brute. Si l'instrument se
```

Boîte 2 :

```text
trompe, le témoignage doit
rester.
```

Suite : `a2.c1.dlg.iris_questions`.

#### a2.c1.dlg.iris_relecture

**Iris — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.known.horizon_name"},{"flag":"a2.c1.known.iris_reading"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La copie reste dans ton carnet.
Je conserve l'original avec le
```

Boîte 2 :

```text
lieu de mesure.
```

### C1.4 — Une route qui ramène

#### a2.c1.dlg.leonie_trop_tot

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not":{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Il manque une parole ou une
trace dans tes notes. Terminons
```

Boîte 2 :

```text
les deux observations avant de
choisir.
```

#### a2.c1.dlg.leonie_plan

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Je veux un trajet que ma relève
puisse suivre. Le départ seul ne
```

Boîte 2 :

```text
suffit pas : il faut un abri et
un retour.
```

Choix :

- Le trajet bas. → `a2.c1.dlg.trajet_bas`.
- Le trajet haut. → `a2.c1.dlg.trajet_haut`.
- Je vérifie encore. → `a2.c1.dlg.trajet_attendre`.

#### a2.c1.dlg.trajet_bas

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Le bas traverse la trace
récente. Où pourrait-on attendre
```

Boîte 2 :

```text
si l'eau revenait ?
```

Boîte 3 :

```text
Je garde les colis ici pendant
que tu vérifies.
```

Suite : `a2.c1.dlg.leonie_plan`.

#### a2.c1.dlg.trajet_attendre

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Lis les trois repères : départ,
abri et retour. Ceux déjà notés
```

Boîte 2 :

```text
restent dans ton carnet.
```

#### a2.c1.dlg.repere_depart

**Notes de terrain — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
DÉPART - Triangle gravé.
```

Boîte 2 :

```text
La flèche du chemin haut part du
panneau. Elle rejoint l'abri
```

Boîte 3 :

```text
sans traverser la trace.
```

Effets proposés : `[{"set_flag":"a2.c1.done.route_checks.start"}]`.

#### a2.c1.dlg.repere_abri

**Notes de terrain — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
ABRI - Carré gravé.
```

Boîte 2 :

```text
Une terrasse sèche accueille les
colis. Une flèche portant le mot
```

Boîte 3 :

```text
RETOUR poursuit le chemin.
```

Effets proposés : `[{"set_flag":"a2.c1.done.route_checks.shelter"}]`.

#### a2.c1.dlg.repere_retour

**Notes de terrain — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
RETOUR - Cercle gravé.
```

Boîte 2 :

```text
Le chemin retrouve le panneau de
départ par le haut. Il ne
```

Boîte 3 :

```text
repasse pas dans la trace
récente.
```

Effets proposés : `[{"set_flag":"a2.c1.done.route_checks.return"}]`.

#### a2.c1.dlg.trajet_haut

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Voyons ta fiche du chemin haut.
```

Suites conditionnelles :

- `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"not_flag":"a2.c1.done.route_checks.start"}]}]}` → `a2.c1.dlg.trajet_manque_depart`.
- `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"not_flag":"a2.c1.done.route_checks.shelter"}]}]}]}` → `a2.c1.dlg.trajet_manque_abri`.
- `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"not_flag":"a2.c1.done.route_checks.return"}]}]}]}` → `a2.c1.dlg.trajet_manque_retour`.
- `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"flag":"a2.c1.done.route_checks.return"}]}]}]}` → `a2.c1.dlg.trajet_valide`.

Note de production : Poursuivre vers une seule des variantes suivantes selon les trois inspections ; aucune validation à ce texte seul.

#### a2.c1.dlg.trajet_manque_depart

**Léonie — Panneau de livraison et départ proposés** · phase : `suite_conditionnelle`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"not_flag":"a2.c1.done.route_checks.start"}]}]}`.

Entrée : `suite_conditionnelle`.

Boîte 1 :

```text
L'abri est utile. Il manque
encore le départ sur ta fiche :
```

Boîte 2 :

```text
le triangle au panneau.
```

#### a2.c1.dlg.trajet_manque_abri

**Léonie — Panneau de livraison et départ proposés** · phase : `suite_conditionnelle`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"not_flag":"a2.c1.done.route_checks.shelter"}]}]}]}`.

Entrée : `suite_conditionnelle`.

Boîte 1 :

```text
Le départ est clair. Regarde où
poser les colis à l'abri : le
```

Boîte 2 :

```text
carré gravé.
```

#### a2.c1.dlg.trajet_manque_retour

**Léonie — Panneau de livraison et départ proposés** · phase : `suite_conditionnelle`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"not_flag":"a2.c1.done.route_checks.return"}]}]}]}`.

Entrée : `suite_conditionnelle`.

Boîte 1 :

```text
L'abri me va. Il manque le
retour : suis la flèche jusqu'au
```

Boîte 2 :

```text
cercle gravé.
```

#### a2.c1.dlg.trajet_valide

**Léonie — Panneau de livraison et départ proposés** · phase : `suite_conditionnelle`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"flag":"a2.c1.done.route_checks.return"}]}]}]}`.

Entrée : `suite_conditionnelle`.

Boîte 1 :

```text
Départ, abri, retour : tout
figure sur la fiche. D'accord,
```

Boîte 2 :

```text
je prends le chemin haut.
```

Suite : `a2.c1.dlg.livraison_ellipse`.

#### a2.c1.dlg.livraison_ellipse

**Notes de terrain — Abri et retour du chemin haut proposés** · phase : `ellipse`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"flag":"a2.c1.done.route_checks.return"}]}]}]}`.

Entrée : `ellipse_confirmee`, `suite`.

Boîte 1 :

```text
Un peu plus tard, Léonie rejoint
le point d'arrivée avec les
```

Boîte 2 :

```text
colis. Elle vérifie aussi le
retour.
```

Suite : `a2.c1.dlg.livraison_confirmee`.

#### a2.c1.dlg.livraison_confirmee

**Léonie — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"all":[{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"flag":"a2.c1.done.route_checks.return"}]}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Les colis sont arrivés au sec.
Le retour est lisible aussi. Je
```

Boîte 2 :

```text
garde une copie pour ma relève.
```

Effets proposés : `[{"set_flag":"a2.c1.done.delivery_safe"}]`.

Note de production : Confirmer le service principal ici ; aucune quête de courrier requise.

#### a2.c1.dlg.leonie_apres_livraison

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.delivery_safe"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La fiche du chemin haut est
prête. Tu peux présenter les
```

Boîte 2 :

```text
relevés à Norman sans refaire la
tournée.
```

### C1.5 — Une concordance, pas un coupable

#### a2.c1.dlg.synthese_ouverture

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `interaction_reprise`, `suite`.

Boîte 1 :

```text
Qu'as-tu pu comparer ? Et que
nous apprend le relevé de
```

Boîte 2 :

```text
Rosyères ?
```

Choix :

- Les moments des variations. → `a2.c1.dlg.synthese_heures`.
- Le sigle. → `a2.c1.dlg.synthese_sigle`.
- Le lien reste incertain. → `a2.c1.dlg.synthese_doute`.

#### a2.c1.dlg.synthese_sigle

**Iris — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Je suis Iris, observatrice
pour Horizon. Ce sigle peut
```

Boîte 2 :

```text
rattacher les appareils à notre
organisation. Il ne démontre
```

Boîte 3 :

```text
pas la cause de la montée.
Comparons aussi les moments.
```

Suite : `a2.c1.dlg.synthese_heures`.

Effets proposés : `[{"set_flag":"a2.c1.known.horizon_name"}]`.

Note de production : Iris est présente même si le joueur ne lui a pas parlé sur la côte.

#### a2.c1.dlg.synthese_doute

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Alors gardons ce qui est certain
et nommons ce qui manque.
```

Boîte 2 :

```text
Commençons par les deux
témoignages.
```

Suite : `a2.c1.dlg.synthese_heures`.

#### a2.c1.dlg.synthese_heures

**{RIVAL} — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `choix`, `suite`.

Boîte 1 :

```text
Les deux témoignages concordent
dans le temps, malgré des pluies
```

Boîte 2 :

```text
différentes.
```

Boîte 3 :

```text
Le relevé de Rosyères n'a pas
d'heure comparable. Il nous
```

Boîte 4 :

```text
apporte un sigle et un montage.
```

Suite : `a2.c1.dlg.synthese_iris_route`.

#### a2.c1.dlg.synthese_iris_route

**Iris — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Voici aussi la copie de ma
mesure. Comparons-la sans
```

Boîte 2 :

```text
écarter les témoignages.
```

Suites conditionnelles :

- `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.c1.known.horizon_name"}]}]}` → `a2.c1.dlg.synthese_iris_rattrapage`.
- `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]},{"flag":"a2.c1.known.horizon_name"}]}]}` → `a2.c1.dlg.synthese_iris_deja_connue`.

Note de production : Poursuite conditionnelle : rattrapage si Iris n’est pas encore connue, sinon rappel. Ne révèle pas l’organisation avant sa présentation nommée.

#### a2.c1.dlg.synthese_iris_rattrapage

**Iris — Clémenti-Ville, rendez-vous local** · phase : `suite_conditionnelle`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.c1.known.horizon_name"}]}]}`.

Entrée : `suite_conditionnelle`.

Boîte 1 :

```text
Nous n'avons pas encore parlé.
Je suis Iris, observatrice pour
```

Boîte 2 :

```text
Horizon.
```

Boîte 3 :

```text
Nous avons posé des instruments
sur la côte aussi. Je relève les
```

Boîte 4 :

```text
mesures ; je ne décide pas des
essais.
```

Suite : `a2.c1.dlg.synthese_iris_contact`.

Effets proposés : `[{"set_flag":"a2.c1.known.horizon_name"},{"set_flag":"a2.c1.known.iris_reading"}]`.

#### a2.c1.dlg.synthese_iris_deja_connue

**Iris — Clémenti-Ville, rendez-vous local** · phase : `suite_conditionnelle`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]},{"flag":"a2.c1.known.horizon_name"}]}]}`.

Entrée : `suite_conditionnelle`.

Boîte 1 :

```text
Horizon utilise aussi des
instruments sur la côte. Mon
```

Boîte 2 :

```text
relevé reste une pièce du
dossier.
```

Suite : `a2.c1.dlg.synthese_iris_contact`.

Effets proposés : `[{"set_flag":"a2.c1.known.iris_reading"}]`.

#### a2.c1.dlg.synthese_iris_contact

**Iris — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
À Myokara, une navigatrice m'a
signalé une balise déplacée. Je
```

Boîte 2 :

```text
n'en ai pas encore vérifié la
cause.
```

Suite : `a2.c1.dlg.synthese_norman`.

#### a2.c1.dlg.synthese_norman

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Nous avons assez pour poursuivre
l'enquête. Nous devons encore
```

Boîte 2 :

```text
chercher la cause.
```

Boîte 3 :

```text
Seko prépare avec les champions
un circuit de maîtrise. Tes huit
```

Boîte 4 :

```text
badges d'origine restent les
tiens.
```

Boîte 5 :

```text
La première épreuve est ici. Tu
as préparé un retour pour les
```

Boîte 6 :

```text
autres ; viens défendre tes
choix en arène.
```

Effets proposés : `[{"set_flag":"a2.c1.done.synthesis"}]`.

#### a2.c1.dlg.norman_reprise_maitrise

**Norman — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.synthesis"},{"not_flag":"a2.m1"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
L'épreuve de maîtrise t'attend à
l'arène. Tes observations sont
```

Boîte 2 :

```text
conservées ; tu peux te
préparer.
```

### C1.6 — Maîtrise : Discernement

#### a2.c1.dlg.norman_arene_avance

**Norman — Arène de Norman, variante Acte II proposée** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"not_flag":"a2.c1.done.synthesis"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Pour l'épreuve de maîtrise, nous
devons d'abord comparer les deux
```

Boîte 2 :

```text
sites et le trajet de Léonie.
```

Note de production : Ajout Acte II seulement ; ne ferme aucun accès vanilla.

#### a2.c1.dlg.norman_avant

**Norman — Arène de Norman, variante Acte II proposée** · phase : `avant_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `interaction_combat`.

Boîte 1 :

```text
Tu sais choisir une attaque.
Aujourd'hui, je regarderai aussi
```

Boîte 2 :

```text
ta réponse quand ta première
idée ne suffit plus.
```

Choix :

- Commençons. → `a2.c1.dlg.norman_engagement`.
- Je me prépare encore. → `a2.c1.dlg.norman_attendre`.

#### a2.c1.dlg.norman_engagement

**Norman — Arène de Norman, variante Acte II proposée** · phase : `depart_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `accord_combat`, `choix`.

Boîte 1 :

```text
Très bien. Fais tes choix
jusqu'au bout, {PLAYER}.
```

Note de production : Déclencher un combat externe qualifié. Ce catalogue ne définit ni équipe ni script de combat.

#### a2.c1.dlg.norman_attendre

**Norman — Arène de Norman, variante Acte II proposée** · phase : `combat_refuse`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `choix`, `refus_combat`.

Boîte 1 :

```text
Prends ce temps. Les soins
restent accessibles et ton
```

Boîte 2 :

```text
dossier t'attend.
```

#### a2.c1.dlg.norman_defaite_joueur

**Norman — Arène de Norman, variante Acte II proposée** · phase : `defaite_joueur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `defaite_effective_du_joueur`.

Boîte 1 :

```text
Reprenons quand ton équipe sera
prête. Le relevé n'a pas disparu
```

Boîte 2 :

```text
parce que ce combat t'a échappé.
```

Boîte 3 :

```text
Les soins sont à Clémenti. Tu
pourras revenir directement à
```

Boîte 4 :

```text
cette épreuve.
```

Note de production : Aucune preuve retirée ; ne pose ni M1 ni victoire. Déclenché seulement après défaite effective du joueur.

#### a2.c1.dlg.norman_reessai

**Norman — Arène de Norman, variante Acte II proposée** · phase : `reessai`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `interaction_apres_defaite`.

Boîte 1 :

```text
Le dossier est conservé. Si ton
équipe est prête, nous pouvons
```

Boîte 2 :

```text
reprendre.
```

Choix :

- Je suis prêt. → `a2.c1.dlg.norman_engagement`.
- Encore un moment. → `a2.c1.dlg.norman_attendre`.

#### a2.c1.dlg.norman_defaite_dresseur

**Norman — Arène de Norman, variante Acte II proposée** · phase : `defaite_dresseur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `victoire_effective_du_joueur`.

Boîte 1 :

```text
Tu as révisé ton idée sans
perdre ton objectif. C'est ce
```

Boîte 2 :

```text
que je voulais voir.
```

Suite : `a2.c1.dlg.norman_remise`.

Note de production : Seulement sur victoire effective du joueur contre Norman ; aucune simple interaction ne mène ici.

#### a2.c1.dlg.norman_remise

**Norman — Arène de Norman, variante Acte II proposée** · phase : `remise_apres_victoire`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.briefing"},{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"flag":"a2.c1.done.delivery_safe"},{"flag":"a2.c1.done.synthesis"}]},{"not_flag":"a2.m1"}]}]}`.

Entrée : `remise_apres_victoire_effective`, `suite`.

Boîte 1 :

```text
Voici le badge de maîtrise
Discernement, avec le dossier
```

Boîte 2 :

```text
comparé.
```

Boîte 3 :

```text
Maëlle, navigatrice à Myokara,
recevra notre résumé. Voici son
```

Boîte 4 :

```text
contact pour la suite.
```

Boîte 5 :

```text
Tu sais déjà gagner. Montre-nous
aussi ce que cette victoire
```

Boîte 6 :

```text
permet de protéger.
```

Effets proposés : `[{"atomic_group":"c1_m1_report","set_flags":["a2.m1","a2.c1.done.report"],"record_once":["Dossier de comparaison","M1 Discernement","Contact de Maëlle"],"close_quest":"C1-M"}]`.

Note de production : Remise atomique et reprise après interruption à implémenter ; ne pas relancer un combat si le résultat de victoire est déjà engagé.

#### a2.c1.dlg.norman_apres

**Norman — Arène de Norman, variante Acte II proposée** · phase : `apres_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.m1"},{"flag":"a2.c1.done.report"}]}]}`.

Entrée : `interaction_apres_victoire`.

Boîte 1 :

```text
Maëlle a reçu le résumé. Tu peux
te présenter quand tu le
```

Boîte 2 :

```text
souhaites.
```

Boîte 3 :

```text
Le dossier reste consultable. La
remise de Discernement y est
```

Boîte 4 :

```text
déjà notée.
```

#### a2.c1.dlg.soins_accueil

**Accueil des soins — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Nous pouvons soigner ton équipe
ici. Tu n'as rien à acheter pour
```

Boîte 2 :

```text
reprendre la route.
```

Note de production : Texte original ajouté à un accueil local proposé, sans remplacement du service vanilla.

#### a2.c1.dlg.contact_maelle

**Notes de terrain — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.m1"},{"flag":"a2.c1.done.report"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Lettre de Norman à Maëlle :
```

Boîte 2 :

```text
"Le dossier de Clémenti est
prêt. {PLAYER} pourra te le
```

Boîte 3 :

```text
présenter à Myokara."
```

Boîte 4 :

```text
Le contact reste dans le carnet.
Le départ attend ton choix.
```

Note de production : Sortie de chapitre ; aucune acceptation automatique de C2-M.

### C1Q1 — Le détour d’Odile

#### a2.c1.dlg.odile_demande

**Odile — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
On sait de nouveau passer. Mon
amie, à Clémenti, ne le sait
```

Boîte 2 :

```text
peut-être pas.
```

Boîte 3 :

```text
Elle fait encore le grand tour
pour m'apporter ses nouvelles.
```

Boîte 4 :

```text
Tu pourrais la prévenir ?
```

Choix :

- Je la préviendrai. → `a2.c1.dlg.odile_accepter`.
- Une autre fois. → `a2.c1.dlg.odile_refuser`.

#### a2.c1.dlg.odile_accepter

**Odile — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Elle habite près du repère
intérieur. Dis-lui de vérifier
```

Boîte 2 :

```text
le passage auprès du technicien.
```

Effets proposés : `[{"set_state":"a2.s.C1Q1.status","value":"active"}]`.

#### a2.c1.dlg.odile_refuser

**Odile — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Je garde mon mot ici. Il pourra
attendre ton prochain passage.
```

#### a2.c1.dlg.assistante_lettre

**Assistante de Seko — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Odile a laissé une lettre
signée. Tu peux lire sa demande
```

Boîte 2 :

```text
ici et lui répondre plus tard.
```

Suite : `a2.c1.dlg.odile_lettre`.

Note de production : Variante uniquement si Odile est indisponible sur place ; la demande reste attribuée à Odile.

#### a2.c1.dlg.odile_lettre

**Notes de terrain — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `suite`.

Boîte 1 :

```text
"Mon amie de Clémenti ignore
que le passage est rétabli.
```

Boîte 2 :

```text
Pourrais-tu la prévenir ? -
Odile"
```

Choix :

- Je transmettrai. → `a2.c1.dlg.odile_lettre_accepter`.
- Reposer la lettre. → fermer sans effet.

#### a2.c1.dlg.odile_lettre_accepter

**Notes de terrain — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
La demande d'Odile est
consignée. Son amie vit près du
```

Boîte 2 :

```text
repère intérieur.
```

Effets proposés : `[{"set_state":"a2.s.C1Q1.status","value":"active"}]`.

Note de production : La lettre découvre la quête ; elle ne la termine jamais.

#### a2.c1.dlg.odile_reprise

**Odile — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Mon amie vit près du repère
intérieur, à Clémenti. Je serai
```

Boîte 2 :

```text
contente de connaître sa
réponse.
```

#### a2.c1.dlg.amie_avant

**L’amie d’Odile — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"absent"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'aime apporter mes nouvelles en
personne. Les petits mots se
```

Boîte 2 :

```text
froissent moins dans une
conversation.
```

#### a2.c1.dlg.amie_prevenue

**L’amie d’Odile — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Le passage est rétabli ? Bonne
nouvelle. Je demanderai au
```

Boîte 2 :

```text
technicien avant de partir.
```

Boîte 3 :

```text
Dis à Odile que j'ai bien reçu
son mot. Je passerai par le
```

Boîte 4 :

```text
trajet confirmé.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q1.notified"},{"set_state":"a2.s.C1Q1.status","value":"ready"}]`.

#### a2.c1.dlg.amie_reponse

**L’amie d’Odile — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"ready"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Tu peux dire à Odile que sa
nouvelle est arrivée. Merci
```

Boîte 2 :

```text
d'avoir pris le temps de
l'apporter.
```

#### a2.c1.dlg.odile_remise

**Odile — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"ready"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Tu as pensé à revenir. Un
passage sert aussi à recevoir
```

Boîte 2 :

```text
une réponse.
```

Boîte 3 :

```text
J'ajoute "Deux rives, deux
nouvelles" à notre
```

Boîte 4 :

```text
correspondance.
```

Effets proposés : `[{"atomic_group":"C1Q1_close","set_state":"a2.s.C1Q1.status","value":"done","set_flag":"a2.s.C1Q1.rewarded","record_once":["Deux rives, deux nouvelles"]}]`.

#### a2.c1.dlg.odile_termine

**Odile — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"done"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Sa réponse est ici, à côté de
mon premier mot. Cette page-là
```

Boîte 2 :

```text
est complète.
```

#### a2.c1.dlg.amie_termine

**L’amie d’Odile — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"done"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Odile a donc ma réponse. La
prochaine nouvelle, je la lui
```

Boîte 2 :

```text
raconterai moi-même.
```

### C1Q2 — Une adresse au sec

#### a2.c1.dlg.caisse_courrier

**Notes de terrain — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"absent"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Sur une caisse de courrier, une
étiquette porte le nom d'Éloi.
```

Boîte 2 :

```text
L'eau a effacé une partie du
numéro.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q2.label_seen"}]`.

Note de production : Ne découvre pas à elle seule une quête ; parler ensuite à Léonie.

#### a2.c1.dlg.courrier_proposition

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"eq":{"state":"a2.s.C1Q2.status","value":"absent"}},{"flag":"a2.s.C1Q2.label_seen"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Le nom se lit. Le numéro,
beaucoup moins. Je préfère
```

Boîte 2 :

```text
rendre ce courrier plutôt que
deviner.
```

Boîte 3 :

```text
Veux-tu demander aux voisins, ou
lire le panneau des adresses ?
```

Choix :

- Je chercherai. → `a2.c1.dlg.courrier_accepter`.
- Une autre fois. → `a2.c1.dlg.courrier_refuser`.

#### a2.c1.dlg.courrier_accepter

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"eq":{"state":"a2.s.C1Q2.status","value":"absent"}},{"flag":"a2.s.C1Q2.label_seen"}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Cherche Éloi, près de la route
104. Demande-lui son nom complet
```

Boîte 2 :

```text
avant de confirmer.
```

Effets proposés : `[{"set_state":"a2.s.C1Q2.status","value":"active"}]`.

#### a2.c1.dlg.courrier_refuser

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"absent"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
La caisse reste à l'abri.
Reviens si tu veux vérifier
```

Boîte 2 :

```text
cette adresse.
```

#### a2.c1.dlg.courrier_reprise

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Le panneau ou les voisins
peuvent t'indiquer l'atelier. Le
```

Boîte 2 :

```text
destinataire doit confirmer
lui-même.
```

#### a2.c1.dlg.courrier_voisine

**Maud, voisine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Éloi répare les petits
mécanismes près de la route 104.
```

Boîte 2 :

```text
L'entrée haute porte son nom
complet.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q2.address_hint"}]`.

#### a2.c1.dlg.courrier_panneau

**Panneau des adresses — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
ADRESSES LOCALES
```

Boîte 2 :

```text
Éloi, atelier de réparation.
Près de la route 104. Utiliser
```

Boîte 3 :

```text
l'entrée haute.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q2.address_hint"}]`.

#### a2.c1.dlg.eloi_hors_quete

**Éloi, réparateur — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"absent"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'ai changé de porte, puis
oublié de changer mes adresses.
```

Boîte 2 :

```text
Même une bonne réparation laisse
une liste à finir.
```

#### a2.c1.dlg.eloi_identite

**Éloi, réparateur — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Je m'appelle Éloi, le
réparateur. Tu vérifies un
```

Boîte 2 :

```text
courrier ?
```

Choix :

- Le nom est Éloi. → `a2.c1.dlg.eloi_confirmation`.
- C'est peut-être pour un voisin. → `a2.c1.dlg.eloi_erreur`.
- Je vérifie encore. → `a2.c1.dlg.eloi_attendre`.

#### a2.c1.dlg.eloi_erreur

**Éloi, réparateur — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Vérifions le nom complet sur
l'étiquette. Le courrier peut
```

Boîte 2 :

```text
attendre au sec.
```

Suite : `a2.c1.dlg.eloi_identite`.

#### a2.c1.dlg.eloi_attendre

**Éloi, réparateur — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Mon nom reste affiché à l'entrée
haute. Tu peux le comparer sans
```

Boîte 2 :

```text
déplacer la lettre.
```

#### a2.c1.dlg.eloi_confirmation

**Éloi, réparateur — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Éloi : c'est bien moi. J'ai
oublié d'ajouter l'entrée haute
```

Boîte 2 :

```text
sur mon ancien envoi.
```

Boîte 3 :

```text
La prochaine adresse sera
complète. Dis à Léonie que j'ai
```

Boîte 4 :

```text
confirmé celle-ci.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q2.identity_confirmed"},{"set_state":"a2.s.C1Q2.status","value":"ready"}]`.

Note de production : Pas de simple validation au panneau ; seule la confirmation du destinataire compte.

#### a2.c1.dlg.eloi_relecture

**Éloi, réparateur — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"any":[{"eq":{"state":"a2.s.C1Q2.status","value":"ready"}},{"eq":{"state":"a2.s.C1Q2.status","value":"done"}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
L'entrée haute et mon nom
complet : cette fois, ils
```

Boîte 2 :

```text
figurent ensemble.
```

#### a2.c1.dlg.courrier_remise

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"ready"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Éloi a confirmé ? Je peux lui
remettre le courrier sans
```

Boîte 2 :

```text
deviner.
```

Boîte 3 :

```text
Je te laisse consulter mon
carnet des adresses locales. Les
```

Boîte 4 :

```text
corrections servent à tout le
monde.
```

Effets proposés : `[{"atomic_group":"C1Q2_close","set_state":"a2.s.C1Q2.status","value":"done","set_flag":"a2.s.C1Q2.rewarded","record_once":["Carnet des adresses locales"]}]`.

#### a2.c1.dlg.courrier_termine

**Léonie — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"done"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
L'adresse d'Éloi est corrigée.
Le carnet des adresses reste à
```

Boîte 2 :

```text
ta disposition.
```

#### a2.c1.dlg.adresses_consultables

**Panneau des adresses — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"done"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
CARNET DES ADRESSES LOCALES
```

Boîte 2 :

```text
Éloi - Atelier de réparation.
Près de la route 104, entrée
```

Boîte 3 :

```text
haute.
```

Boîte 4 :

```text
Léonie conserve une copie
corrigée à l'abri.
```

### C1Q3 — Le repère de Timmy

#### a2.c1.dlg.timmy_demande

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"eq":{"state":"a2.s.C1Q3.status","value":"absent"}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je veux choisir mes étapes
moi-même. Mais cet arbre
```

Boîte 2 :

```text
ressemble à trois autres sur mon
croquis.
```

Boîte 3 :

```text
Tu veux comparer les détails
avec moi ?
```

Choix :

- Avec plaisir. → `a2.c1.dlg.timmy_accepter`.
- Plus tard. → `a2.c1.dlg.timmy_refuser`.

#### a2.c1.dlg.timmy_accepter

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"eq":{"state":"a2.s.C1Q3.status","value":"absent"}}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Regardons l'arbre, la borne et
la vue du pont. Chacun se voit
```

Boîte 2 :

```text
depuis ce chemin.
```

Effets proposés : `[{"set_state":"a2.s.C1Q3.status","value":"active"}]`.

#### a2.c1.dlg.timmy_refuser

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"absent"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Je poursuis mon croquis. Tu
pourras me retrouver ici pour
```

Boîte 2 :

```text
comparer.
```

#### a2.c1.dlg.timmy_reprise

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"eq":{"state":"a2.s.C1Q3.status","value":"active"}},{"not":{"all":[{"flag":"a2.s.C1Q3.landmarks.tree"},{"flag":"a2.s.C1Q3.landmarks.stone"},{"flag":"a2.s.C1Q3.landmarks.bridge"}]}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Nous gardons ce qui est déjà
noté. Il reste à comparer les
```

Boîte 2 :

```text
détails absents du croquis.
```

#### a2.c1.dlg.timmy_repere_arbre

**Notes de terrain — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
L'arbre a une branche fourchue.
Les feuilles cachent une partie
```

Boîte 2 :

```text
de sa forme depuis le chemin.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q3.landmarks.tree"}]`.

Note de production : Inspection persistante ; ne marque la quête prête qu’après les trois détails.

#### a2.c1.dlg.timmy_repere_borne

**Notes de terrain — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
La borne porte une entaille
large. Sa silhouette reste
```

Boîte 2 :

```text
visible même sans les feuilles.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q3.landmarks.stone"}]`.

Note de production : Inspection persistante ; ne marque la quête prête qu’après les trois détails.

#### a2.c1.dlg.timmy_repere_pont

**Notes de terrain — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"active"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Depuis ce point, le bord du pont
et le toit de l'abri se voient
```

Boîte 2 :

```text
ensemble.
```

Effets proposés : `[{"set_flag":"a2.s.C1Q3.landmarks.bridge"}]`.

Note de production : Inspection persistante ; ne marque la quête prête qu’après les trois détails.

#### a2.c1.dlg.timmy_pret

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"eq":{"state":"a2.s.C1Q3.status","value":"active"}},{"all":[{"flag":"a2.s.C1Q3.landmarks.tree"},{"flag":"a2.s.C1Q3.landmarks.stone"},{"flag":"a2.s.C1Q3.landmarks.bridge"}]}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Nous avons les trois vues.
Lequel me conseillerais-tu ?
```

Suite : `a2.c1.dlg.timmy_choix`.

Effets proposés : `[{"set_state":"a2.s.C1Q3.status","value":"ready"}]`.

#### a2.c1.dlg.timmy_choix

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}`.

Entrée : `interaction_reprise`, `suite`.

Boîte 1 :

```text
Je vais ajouter ton avis à mon
dessin.
```

Choix :

- L'arbre. → `a2.c1.dlg.timmy_avis_arbre`.
- La borne. → `a2.c1.dlg.timmy_avis_borne`.
- La vue du pont. → `a2.c1.dlg.timmy_avis_pont`.

#### a2.c1.dlg.timmy_avis_arbre

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Sa fourche est utile. Les
feuilles peuvent la cacher ; je
```

Boîte 2 :

```text
garderai aussi un détail de
pierre.
```

Suite : `a2.c1.dlg.timmy_remise`.

#### a2.c1.dlg.timmy_avis_borne

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Oui, son entaille restera
visible si les feuilles
```

Boîte 2 :

```text
changent. La vue du pont
m'aidera à confirmer.
```

Suite : `a2.c1.dlg.timmy_remise`.

#### a2.c1.dlg.timmy_avis_pont

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Cette vue m'aide à situer
l'ensemble. La borne me donnera
```

Boîte 2 :

```text
un détail précis au même
endroit.
```

Suite : `a2.c1.dlg.timmy_remise`.

#### a2.c1.dlg.timmy_remise

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}`.

Entrée : `suite`.

Boîte 1 :

```text
Je garde la borne et la vue du
pont. Un seul signe peut
```

Boîte 2 :

```text
m'échapper.
```

Boîte 3 :

```text
Merci de m'avoir laissé choisir
la suite. Voilà notre croquis :
```

Boîte 4 :

```text
"Un trajet choisi".
```

Effets proposés : `[{"atomic_group":"C1Q3_close","set_state":"a2.s.C1Q3.status","value":"done","set_flag":"a2.s.C1Q3.rewarded","record_once":["Un trajet choisi"]}]`.

#### a2.c1.dlg.timmy_termine

**Timmy — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"done"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Mon prochain trajet est tracé.
Je garde deux repères, puis je
```

Boîte 2 :

```text
vérifierai le terrain en
avançant.
```

#### a2.c1.dlg.rendezvous_odile

**Carnet PokéNav — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"any":[{"eq":{"state":"a2.s.C1Q1.status","value":"active"}},{"eq":{"state":"a2.s.C1Q1.status","value":"ready"}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Odile peut te retrouver au point
de correspondance de Rosyères.
```

Choix :

- Confirmer le rendez-vous. → `a2.c1.dlg.rendezvous_odile_accord`.
- Plus tard. → fermer sans effet.

Note de production : Variante si le personnage est parti ; pas de délai réel. Solution de repli : garder son rendez-vous local actif.

#### a2.c1.dlg.rendezvous_odile_accord

**Carnet PokéNav — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"any":[{"eq":{"state":"a2.s.C1Q1.status","value":"active"}},{"eq":{"state":"a2.s.C1Q1.status","value":"ready"}}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Le rendez-vous est confirmé. Un
peu plus tard, la conversation
```

Boîte 2 :

```text
peut reprendre sur place.
```

Note de production : Ellipse proposée ; pas de seconde présence et pas de remise automatique.

#### a2.c1.dlg.rendezvous_timmy

**Carnet PokéNav — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"any":[{"eq":{"state":"a2.s.C1Q3.status","value":"active"}},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Timmy peut te retrouver au
belvédère pour reprendre votre
```

Boîte 2 :

```text
croquis.
```

Choix :

- Confirmer le rendez-vous. → `a2.c1.dlg.rendezvous_timmy_accord`.
- Plus tard. → fermer sans effet.

Note de production : Variante si le personnage est parti ; pas de délai réel. Solution de repli : garder son rendez-vous local actif.

#### a2.c1.dlg.rendezvous_timmy_accord

**Carnet PokéNav — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"any":[{"eq":{"state":"a2.s.C1Q3.status","value":"active"}},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}]}`.

Entrée : `choix`.

Boîte 1 :

```text
Le rendez-vous est confirmé. Un
peu plus tard, la conversation
```

Boîte 2 :

```text
peut reprendre sur place.
```

Note de production : Ellipse proposée ; pas de seconde présence et pas de remise automatique.

### Dresseurs facultatifs — propositions originales

#### a2.c1.dlg.promeneur_avant

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `avant_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.promeneur.won"}]}]}`.

Entrée : `interaction_combat`.

Boîte 1 :

```text
Je marche pour voir ce qui
change. Un combat amical avant
```

Boîte 2 :

```text
ma prochaine boucle ?
```

Choix :

- Un combat amical. → `a2.c1.dlg.promeneur_engagement`.
- Je poursuis ma route. → `a2.c1.dlg.promeneur_refus`.

#### a2.c1.dlg.promeneur_engagement

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `depart_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.promeneur.won"}]}]}`.

Entrée : `accord_combat`, `choix`.

Boîte 1 :

```text
D'accord. Mon équipe est prête ;
à toi de choisir la tienne.
```

Note de production : Combat à qualifier ailleurs ; aucun verrou sur le chemin, aucune équipe allouée ici.

#### a2.c1.dlg.promeneur_defaite_dresseur

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `defaite_dresseur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.promeneur.won"}]}]}`.

Entrée : `victoire_effective_du_joueur`.

Boîte 1 :

```text
Ton équipe a trouvé le bon
détour !
```

Effets proposés : `[{"set_flag":"a2.c1.optional_battles.promeneur.won"}]`.

Note de production : Seulement après victoire effective du joueur ; aucun bonus de progression principale.

#### a2.c1.dlg.promeneur_apres

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `apres_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.optional_battles.promeneur.won"}]}`.

Entrée : `interaction_apres_victoire`.

Boîte 1 :

```text
Le sentier reste libre. Je vais
refaire ma boucle en regardant
```

Boîte 2 :

```text
un peu mieux.
```

#### a2.c1.dlg.promeneur_defaite_joueur

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `defaite_joueur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.promeneur.won"}]}]}`.

Entrée : `defaite_effective_du_joueur`.

Boîte 1 :

```text
Reprends ton souffle et passe
aux soins. Le mur et tes notes
```

Boîte 2 :

```text
seront encore là.
```

Note de production : Aucune victoire accordée au joueur et aucune preuve retirée.

#### a2.c1.dlg.promeneur_refus

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `combat_refuse`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.promeneur.won"}]}]}`.

Entrée : `choix`, `refus_combat`.

Boîte 1 :

```text
La boucle attendra. Bonne
promenade !
```

#### a2.c1.dlg.promeneur_reessai

**Nadir, promeneur — Secteur intérieur, repère proposé** · phase : `reessai`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.promeneur.won"}]}]}`.

Entrée : `interaction_apres_defaite`.

Boîte 1 :

```text
Si ton équipe est prête, nous
pouvons réessayer.
```

Choix :

- Allons-y. → `a2.c1.dlg.promeneur_engagement`.
- Plus tard. → `a2.c1.dlg.promeneur_refus`.

#### a2.c1.dlg.ornithologue_avant

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `avant_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.ornithologue.won"}]}]}`.

Entrée : `interaction_combat`.

Boîte 1 :

```text
Mon Hélédelle change de hauteur
quand le vent tourne. On compare
```

Boîte 2 :

```text
nos décisions en combat ?
```

Choix :

- Un combat amical. → `a2.c1.dlg.ornithologue_engagement`.
- Je poursuis ma route. → `a2.c1.dlg.ornithologue_refus`.

#### a2.c1.dlg.ornithologue_engagement

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `depart_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.ornithologue.won"}]}]}`.

Entrée : `accord_combat`, `choix`.

Boîte 1 :

```text
D'accord. Mon équipe est prête ;
à toi de choisir la tienne.
```

Note de production : Combat à qualifier ailleurs ; aucun verrou sur le chemin, aucune équipe allouée ici.

#### a2.c1.dlg.ornithologue_defaite_dresseur

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `defaite_dresseur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.ornithologue.won"}]}]}`.

Entrée : `victoire_effective_du_joueur`.

Boîte 1 :

```text
Tu as mieux lu mes changements !
```

Effets proposés : `[{"set_flag":"a2.c1.optional_battles.ornithologue.won"}]`.

Note de production : Seulement après victoire effective du joueur ; aucun bonus de progression principale.

#### a2.c1.dlg.ornithologue_apres

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `apres_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.optional_battles.ornithologue.won"}]}`.

Entrée : `interaction_apres_victoire`.

Boîte 1 :

```text
Une aile bouge vite. Pour le
croquis, je choisirais plutôt
```

Boîte 2 :

```text
une pierre.
```

#### a2.c1.dlg.ornithologue_defaite_joueur

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `defaite_joueur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.ornithologue.won"}]}]}`.

Entrée : `defaite_effective_du_joueur`.

Boîte 1 :

```text
Prends le temps de soigner ton
équipe. Aucun repère ne va
```

Boîte 2 :

```text
s'envoler.
```

Note de production : Aucune victoire accordée au joueur et aucune preuve retirée.

#### a2.c1.dlg.ornithologue_refus

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `combat_refuse`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.ornithologue.won"}]}]}`.

Entrée : `choix`, `refus_combat`.

Boîte 1 :

```text
Je vais écouter les oiseaux. Tu
peux continuer le chemin.
```

#### a2.c1.dlg.ornithologue_reessai

**Célia, observatrice d’oiseaux — Embranchement et belvédère proposés** · phase : `reessai`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.ornithologue.won"}]}]}`.

Entrée : `interaction_apres_defaite`.

Boîte 1 :

```text
Si ton équipe est prête, nous
pouvons réessayer.
```

Choix :

- Allons-y. → `a2.c1.dlg.ornithologue_engagement`.
- Plus tard. → `a2.c1.dlg.ornithologue_refus`.

#### a2.c1.dlg.pecheur_avant

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `avant_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.pecheur.won"}]}]}`.

Entrée : `interaction_combat`.

Boîte 1 :

```text
J'ai rangé ma ligne pour laisser
le quai libre. Un combat, sur la
```

Boîte 2 :

```text
terre ferme ?
```

Choix :

- Un combat amical. → `a2.c1.dlg.pecheur_engagement`.
- Je poursuis ma route. → `a2.c1.dlg.pecheur_refus`.

#### a2.c1.dlg.pecheur_engagement

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `depart_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.pecheur.won"}]}]}`.

Entrée : `accord_combat`, `choix`.

Boîte 1 :

```text
D'accord. Mon équipe est prête ;
à toi de choisir la tienne.
```

Note de production : Combat à qualifier ailleurs ; aucun verrou sur le chemin, aucune équipe allouée ici.

#### a2.c1.dlg.pecheur_defaite_dresseur

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `defaite_dresseur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.pecheur.won"}]}]}`.

Entrée : `victoire_effective_du_joueur`.

Boîte 1 :

```text
Voilà une réponse qui ne mord
pas à l'hameçon !
```

Effets proposés : `[{"set_flag":"a2.c1.optional_battles.pecheur.won"}]`.

Note de production : Seulement après victoire effective du joueur ; aucun bonus de progression principale.

#### a2.c1.dlg.pecheur_apres

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `apres_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.optional_battles.pecheur.won"}]}`.

Entrée : `interaction_apres_victoire`.

Boîte 1 :

```text
Le quai reste libre. Les
poissons auront ma patience
```

Boîte 2 :

```text
demain.
```

#### a2.c1.dlg.pecheur_defaite_joueur

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `defaite_joueur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.pecheur.won"}]}]}`.

Entrée : `defaite_effective_du_joueur`.

Boîte 1 :

```text
Les soins sont à Clémenti. Tes
observations restent acquises.
```

Note de production : Aucune victoire accordée au joueur et aucune preuve retirée.

#### a2.c1.dlg.pecheur_refus

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `combat_refuse`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.pecheur.won"}]}]}`.

Entrée : `choix`, `refus_combat`.

Boîte 1 :

```text
Alors je garde ma place au sec.
Bonne route !
```

#### a2.c1.dlg.pecheur_reessai

**Joan, pêcheur — Secteur côtier, point de retour proposé** · phase : `reessai`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.pecheur.won"}]}]}`.

Entrée : `interaction_apres_defaite`.

Boîte 1 :

```text
Si ton équipe est prête, nous
pouvons réessayer.
```

Choix :

- Allons-y. → `a2.c1.dlg.pecheur_engagement`.
- Plus tard. → `a2.c1.dlg.pecheur_refus`.

#### a2.c1.dlg.dresseuse_avant

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `avant_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.dresseuse.won"}]}]}`.

Entrée : `interaction_combat`.

Boîte 1 :

```text
Je révise mes décisions avant
Norman. Tu veux faire un essai
```

Boîte 2 :

```text
amical ?
```

Choix :

- Un combat amical. → `a2.c1.dlg.dresseuse_engagement`.
- Je poursuis ma route. → `a2.c1.dlg.dresseuse_refus`.

#### a2.c1.dlg.dresseuse_engagement

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `depart_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.dresseuse.won"}]}]}`.

Entrée : `accord_combat`, `choix`.

Boîte 1 :

```text
D'accord. Mon équipe est prête ;
à toi de choisir la tienne.
```

Note de production : Combat à qualifier ailleurs ; aucun verrou sur le chemin, aucune équipe allouée ici.

#### a2.c1.dlg.dresseuse_defaite_dresseur

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `defaite_dresseur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.dresseuse.won"}]}]}`.

Entrée : `victoire_effective_du_joueur`.

Boîte 1 :

```text
J'ai insisté trop longtemps sur
la même idée.
```

Effets proposés : `[{"set_flag":"a2.c1.optional_battles.dresseuse.won"}]`.

Note de production : Seulement après victoire effective du joueur ; aucun bonus de progression principale.

#### a2.c1.dlg.dresseuse_apres

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `apres_combat`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.optional_battles.dresseuse.won"}]}`.

Entrée : `interaction_apres_victoire`.

Boîte 1 :

```text
Norman reçoit ton dossier
lui-même. Mon combat ne décide
```

Boîte 2 :

```text
d'aucun accès.
```

#### a2.c1.dlg.dresseuse_defaite_joueur

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `defaite_joueur`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.dresseuse.won"}]}]}`.

Entrée : `defaite_effective_du_joueur`.

Boîte 1 :

```text
Tu peux revenir après les soins.
Ce match ne touche pas à ton
```

Boîte 2 :

```text
enquête.
```

Note de production : Aucune victoire accordée au joueur et aucune preuve retirée.

#### a2.c1.dlg.dresseuse_refus

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `combat_refuse`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.dresseuse.won"}]}]}`.

Entrée : `choix`, `refus_combat`.

Boîte 1 :

```text
Je garde ma place. Tu peux
rejoindre Norman librement.
```

#### a2.c1.dlg.dresseuse_reessai

**Mina, dresseuse d’arène — Arène de Norman, variante Acte II proposée** · phase : `reessai`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not_flag":"a2.c1.optional_battles.dresseuse.won"}]}]}`.

Entrée : `interaction_apres_defaite`.

Boîte 1 :

```text
Si ton équipe est prête, nous
pouvons réessayer.
```

Choix :

- Allons-y. → `a2.c1.dlg.dresseuse_engagement`.
- Plus tard. → `a2.c1.dlg.dresseuse_refus`.

### Panneaux et indices de reprise

#### a2.c1.dlg.panneau_rendezvous

**Panneau de rendez-vous — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
RENDEZ-VOUS DES RELEVÉS
```

Boîte 2 :

```text
Norman reçoit les observations
près de ce panneau. L'épreuve de
```

Boîte 3 :

```text
maîtrise se tient ensuite à
l'arène.
```

#### a2.c1.dlg.panneau_trajets

**Panneau des deux trajets — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
CHEMIN HAUT - Départ, abri,
retour. Triangle, carré, cercle.
```

Boîte 2 :

```text
CHEMIN BAS - Traverse la berge
marquée. Faire vérifier le
```

Boîte 3 :

```text
trajet avant une livraison.
```

#### a2.c1.dlg.panneau_cote_retour

**Indication du retour côtier — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.norman_briefing"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
RETOUR VERS CLÉMENTI
```

Boîte 2 :

```text
Reprendre le chemin d'arrivée.
La visite du repère ne demande
```

Boîte 3 :

```text
pas de traverser l'eau.
```

#### a2.c1.dlg.panneau_soins

**Indication des soins — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
SOINS À CLÉMENTI
```

Boîte 2 :

```text
Accueil accessible depuis le
rendez-vous. Aucun achat requis
```

Boîte 3 :

```text
pour soigner l'équipe.
```

#### a2.c1.dlg.panneau_maitrise

**Affiche de maîtrise — Arène de Norman, variante Acte II proposée** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.synthesis"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
CIRCUIT DE MAÎTRISE
```

Boîte 2 :

```text
Épreuve 1 : Discernement. Norman
reçoit le dossier comparé. Les
```

Boîte 3 :

```text
badges d'origine sont conservés.
```

#### a2.c1.dlg.adresses_hors_quete

**Panneau des adresses — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"absent"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
ADRESSES LOCALES
```

Boîte 2 :

```text
Éloi - Atelier de réparation.
Près de la route 104, entrée
```

Boîte 3 :

```text
haute.
```

Note de production : Lire avant découverte ne crée pas C1Q2 et ne confirme pas l’identité.

#### a2.c1.dlg.indice_trajet_depart

**Notes de terrain — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"not_flag":"a2.c1.done.route_checks.start"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Au panneau de livraison, lis le
triangle marqué DÉPART.
```

#### a2.c1.dlg.indice_trajet_abri

**Notes de terrain — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"flag":"a2.c1.done.route_checks.start"},{"not_flag":"a2.c1.done.route_checks.shelter"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Le carré gravé désigne l'abri.
Examine sa terrasse et la flèche
```

Boîte 2 :

```text
de retour.
```

#### a2.c1.dlg.indice_trajet_retour

**Notes de terrain — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]},{"flag":"a2.c1.done.route_checks.start"},{"flag":"a2.c1.done.route_checks.shelter"},{"not_flag":"a2.c1.done.route_checks.return"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Suis la flèche RETOUR jusqu'au
cercle. Note où le chemin
```

Boîte 2 :

```text
rejoint le départ.
```

#### a2.c1.dlg.indice_apres_defaite

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.synthesis"},{"not_flag":"a2.m1"}]}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Ton dossier est conservé. Après
les soins, retourne à l'arène
```

Boîte 2 :

```text
pour reprendre l'épreuve de
Norman.
```

### Foule — seize voix locales de Hoenn

#### a2.c1.dlg.local_muguet

**Muguet, jardinière — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je tourne mes pots vers le
soleil. Mon Zigzaton les tourne
```

Boîte 2 :

```text
vers les miettes du goûter.
```

Boîte 3 :

```text
Au moins, il ne me demande
jamais quelle rangée a gagné.
```

#### a2.c1.dlg.local_theo

**Théo, écolier — Rosyères, rendez-vous après le pilote** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
À l'école, j'ai dessiné la route
jusqu'au bois. J'ai oublié de
```

Boîte 2 :

```text
garder de la place pour revenir.
```

Boîte 3 :

```text
La maîtresse m'a donné une
seconde feuille. Ça fait un très
```

Boîte 4 :

```text
long chemin.
```

#### a2.c1.dlg.local_louise

**Louise, cuisinière — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'étiquette mes bocaux avec des
noms de Baies. Mon fils les
```

Boîte 2 :

```text
classe par odeur.
```

Boîte 3 :

```text
Nous retrouvons chacun ce que
nous cherchons. Rarement dans le
```

Boîte 4 :

```text
même ordre.
```

#### a2.c1.dlg.local_abel

**Abel, raccommodeur — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Les semelles de Clémenti
arrivent ici avec de l'herbe, du
```

Boîte 2 :

```text
sable et des histoires.
```

Boîte 3 :

```text
Je rends les chaussures. Les
histoires restent souvent un peu
```

Boîte 4 :

```text
plus longtemps.
```

#### a2.c1.dlg.local_suzon

**Suzon, voyageuse de concours — Clémenti-Ville, rendez-vous local** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je prépare un numéro de concours
avec mon Rosélia. Le salut est
```

Boîte 2 :

```text
parfait.
```

Boîte 3 :

```text
Nous cherchons encore comment
empêcher le ruban de s'accrocher
```

Boîte 4 :

```text
aux épines.
```

#### a2.c1.dlg.local_noe

**Noé, apprenti charpentier — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je m'exerce sur les petites
planches. Mon maître garde
```

Boîte 2 :

```text
celles qui grincent.
```

Boîte 3 :

```text
Il dit qu'elles font un bon
exercice : on entend tout de
```

Boîte 4 :

```text
suite ce qui manque.
```

#### a2.c1.dlg.local_maud

**Maud, voisine — Secteur intérieur, repère proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Les jours humides, je rentre le
linge de ma voisine avant le
```

Boîte 2 :

```text
mien.
```

Boîte 3 :

```text
Elle fait pareil pour moi. À
force, nous ne savons plus à qui
```

Boîte 4 :

```text
sont les pinces.
```

#### a2.c1.dlg.local_renaud

**Renaud, garde du bois — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Au bord du bois, les Balignon
trouvent les coins frais avant
```

Boîte 2 :

```text
moi.
```

Boîte 3 :

```text
Je leur laisse les feuilles. Je
garde mon carnet bien fermé.
```

#### a2.c1.dlg.local_nine

**Nine, dessinatrice — Embranchement et belvédère proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'ai dessiné le même arbre en
trois jours. La pluie lui a
```

Boîte 2 :

```text
donné trois manteaux.
```

Boîte 3 :

```text
La borne, à côté, n'a pas
beaucoup changé de tenue.
```

#### a2.c1.dlg.local_paule

**Paule, ancienne matelote — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
À Poivressel, je reconnaissais
les bateaux au bruit de leur
```

Boîte 2 :

```text
amarre.
```

Boîte 3 :

```text
Ici, je m'assieds pour écouter.
C'est moins fatigant que de
```

Boîte 4 :

```text
vouloir deviner.
```

#### a2.c1.dlg.local_remi

**Rémi, ramasseur de coquilles — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je ramasse les coquilles vides.
Si quelque chose habite dedans,
```

Boîte 2 :

```text
je passe mon tour.
```

Boîte 3 :

```text
Mon seau paraît presque vide. Ma
petite sœur trouve que c'est une
```

Boîte 4 :

```text
belle collection.
```

#### a2.c1.dlg.local_lila

**Lila, gardienne de Goélise — Secteur côtier, point de retour proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Mon Goélise revient toujours
avec un bout d'algue. Je crois
```

Boîte 2 :

```text
qu'il décore son perchoir.
```

Boîte 3 :

```text
Je lui ai proposé un ruban. Il
l'a rangé sous les algues.
```

#### a2.c1.dlg.local_gaspard

**Gaspard, marchand de paniers — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"not_flag":"a2.c1.done.delivery_safe"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Je vends des paniers tressés
pour porter les Baies. Aucun ne
```

Boîte 2 :

```text
résiste à mon Zigzaton.
```

Boîte 3 :

```text
Il ne mange pas les paniers. Il
les remplit de choses qui
```

Boîte 4 :

```text
dépassent.
```

#### a2.c1.dlg.local_yuna

**Yuna, voyageuse à vélo — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'ai traversé un peu de sable
avec mon vélo. Les roues
```

Boîte 2 :

```text
racontent encore toute la plage.
```

Boîte 3 :

```text
Je profite de l'abri pour
nettoyer la chaîne avant de
```

Boîte 4 :

```text
repartir.
```

#### a2.c1.dlg.local_aude

**Aude, couturière — Atelier près de la route 104 proposé** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"P_REPORTED"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Les jours de pluie, tout le
monde veut une capuche. Les
```

Boîte 2 :

```text
jours de soleil, on la trouve
trop grande.
```

Boîte 3 :

```text
J'ajoute des boutons. Ils
discutent moins que la météo.
```

#### a2.c1.dlg.local_simon

**Simon, facteur à la retraite — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"not":{"eq":{"state":"a2.s.C1Q2.status","value":"done"}}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
J'ai porté du courrier sur bien
des routes de Hoenn. Les lettres
```

Boîte 2 :

```text
lourdes étaient souvent les plus
courtes.
```

Boîte 3 :

```text
Les gens y glissaient des
graines pour leurs amis
```

Boîte 4 :

```text
jardiniers.
```

#### a2.c1.dlg.local_gaspard_apres

**Gaspard, marchand de paniers — Panneau de livraison et départ proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.delivery_safe"}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Léonie m'a montré sa fiche. J'y
ai ajouté une place pour noter
```

Boîte 2 :

```text
le poids des paniers.
```

Note de production : Variante prioritaire sur local_gaspard après la livraison.

#### a2.c1.dlg.local_simon_apres

**Simon, facteur à la retraite — Abri et retour du chemin haut proposés** · phase : `interaction`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"done"}}]}`.

Entrée : `interaction`.

Boîte 1 :

```text
Une porte corrigée, c'est un
trajet de moins à refaire.
```

Boîte 2 :

```text
Léonie pense déjà à la prochaine
tournée.
```

Note de production : Variante prioritaire sur local_simon après C1Q2.

### Carnet PokéNav — entrées par palier

#### a2.c1.dlg.journal_m_7

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.m1"},{"flag":"a2.c1.done.report"}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
Terminé - dossier comparé.
```

Boîte 3 :

```text
Poursuivre l'enquête côtière à
ton rythme.
```

Boîte 4 :

```text
Maëlle, à Myokara, a signalé un
autre incident.
```

#### a2.c1.dlg.journal_m_6

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.synthesis"},{"not_flag":"a2.m1"}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
En cours - maîtrise.
```

Boîte 3 :

```text
Relever l'épreuve de Norman.
```

Boîte 4 :

```text
Horizon utilise des instruments
sur plusieurs sites. Leur rôle
```

Boîte 5 :

```text
reste à établir.
```

#### a2.c1.dlg.journal_m_5

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.delivery_safe"},{"not_flag":"a2.c1.done.synthesis"}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
À rendre - synthèse.
```

Boîte 3 :

```text
Présenter les relevés à Norman.
```

Boîte 4 :

```text
Le trajet haut dispose d'un abri
et d'un retour.
```

#### a2.c1.dlg.journal_m_4

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}]},{"not_flag":"a2.c1.done.delivery_safe"}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
En cours - trajet.
```

Boîte 3 :

```text
Préparer la livraison avec
Léonie.
```

Boîte 4 :

```text
Les variations semblent proches
dans le temps, malgré des pluies
```

Boîte 5 :

```text
différentes.
```

#### a2.c1.dlg.journal_m_3_interieur

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]},{"not":{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
En cours - comparaison.
```

Boîte 3 :

```text
Compléter le secteur côtier.
```

Boîte 4 :

```text
Le témoignage intérieur est
associé à une marque récente.
```

#### a2.c1.dlg.journal_m_3_cote

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]},{"not":{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]}}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
En cours - comparaison.
```

Boîte 3 :

```text
Compléter le secteur intérieur.
```

Boîte 4 :

```text
Le témoignage côtier est associé
à une marque récente.
```

#### a2.c1.dlg.journal_m_2

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.norman_briefing"},{"not":{"all":[{"flag":"a2.c1.known.inland_witness"},{"flag":"a2.c1.known.inland_mark"}]}},{"not":{"all":[{"flag":"a2.c1.known.coast_witness"},{"flag":"a2.c1.known.coast_mark"}]}}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
En cours - observations.
```

Boîte 3 :

```text
Comparer les deux repères.
```

Boîte 4 :

```text
Sur chaque site, recueillir le
témoignage et examiner la trace.
```

#### a2.c1.dlg.journal_m_1

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"flag":"a2.c1.done.briefing"},{"not_flag":"a2.c1.done.norman_briefing"}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
La même eau
```

Boîte 2 :

```text
En cours - rendez-vous.
```

Boîte 3 :

```text
Rejoindre Norman à Clémenti.
```

Boîte 4 :

```text
Seko a reçu le relevé du passage
de Rosyères.
```

#### a2.c1.dlg.journal_c1q1_active

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"active"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le détour d'Odile
```

Boîte 2 :

```text
En cours.
```

Boîte 3 :

```text
Prévenir son amie à Clémenti.
```

Boîte 4 :

```text
Elle habite près du repère
intérieur.
```

#### a2.c1.dlg.journal_c1q1_ready

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"ready"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le détour d'Odile
```

Boîte 2 :

```text
À rendre.
```

Boîte 3 :

```text
Rapporter sa réponse à Odile.
```

Boîte 4 :

```text
Elle vérifiera le trajet auprès
du technicien.
```

#### a2.c1.dlg.journal_c1q1_done

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q1.status","value":"done"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le détour d'Odile
```

Boîte 2 :

```text
Terminé.
```

Boîte 3 :

```text
Les deux amies ont repris
contact.
```

Boîte 4 :

```text
Odile a reçu la réponse.
```

#### a2.c1.dlg.journal_c1q2_active

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"active"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Une adresse au sec
```

Boîte 2 :

```text
En cours.
```

Boîte 3 :

```text
Identifier le destinataire du
courrier.
```

Boîte 4 :

```text
Le panneau des adresses ou les
voisins peuvent aider.
```

#### a2.c1.dlg.journal_c1q2_ready

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"ready"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Une adresse au sec
```

Boîte 2 :

```text
À rendre.
```

Boîte 3 :

```text
Confirmer la livraison auprès de
Léonie.
```

Boîte 4 :

```text
Éloi a confirmé son nom et
l'entrée haute de l'atelier.
```

#### a2.c1.dlg.journal_c1q2_done

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q2.status","value":"done"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Une adresse au sec
```

Boîte 2 :

```text
Terminé.
```

Boîte 3 :

```text
L'adresse est corrigée.
```

Boîte 4 :

```text
Les adresses locales restent
consultables.
```

#### a2.c1.dlg.journal_c1q3_active

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"eq":{"state":"a2.s.C1Q3.status","value":"active"}},{"not":{"all":[{"flag":"a2.s.C1Q3.landmarks.tree"},{"flag":"a2.s.C1Q3.landmarks.stone"},{"flag":"a2.s.C1Q3.landmarks.bridge"}]}}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le repère de Timmy
```

Boîte 2 :

```text
En cours.
```

Boîte 3 :

```text
Comparer trois repères avec
Timmy.
```

Boîte 4 :

```text
Examiner l'arbre, la borne et la
vue du pont.
```

#### a2.c1.dlg.journal_c1q3_ready

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"ready"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le repère de Timmy
```

Boîte 2 :

```text
À conclure.
```

Boîte 3 :

```text
Échanger les observations avec
Timmy.
```

Boîte 4 :

```text
Les trois détails sont relevés.
À Timmy de choisir son trajet.
```

#### a2.c1.dlg.journal_c1q3_done

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"eq":{"state":"a2.s.C1Q3.status","value":"done"}}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le repère de Timmy
```

Boîte 2 :

```text
Terminé.
```

Boîte 3 :

```text
Timmy a tracé son itinéraire.
```

Boîte 4 :

```text
Le croquis conserve deux repères
distincts.
```

#### a2.c1.dlg.journal_c1q3_observe

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"all":[{"eq":{"state":"a2.s.C1Q3.status","value":"active"}},{"all":[{"flag":"a2.s.C1Q3.landmarks.tree"},{"flag":"a2.s.C1Q3.landmarks.stone"},{"flag":"a2.s.C1Q3.landmarks.bridge"}]}]}]}`.

Entrée : `lecture_carnet`.

Boîte 1 :

```text
Le repère de Timmy
```

Boîte 2 :

```text
À conclure.
```

Boîte 3 :

```text
Retrouver Timmy pour comparer
les choix.
```

Boîte 4 :

```text
Les trois détails sont relevés.
Le choix reste à discuter.
```

#### a2.c1.dlg.historique_temoin_interieur

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.inland_witness"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
La riveraine décrit une montée
brève pendant qu'elle étendait
```

Boîte 3 :

```text
le linge.
```

#### a2.c1.dlg.historique_trace_interieure

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.inland_mark"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Une trace fraîche rejoint le
trait de crue. Le terrain plus
```

Boîte 3 :

```text
haut est sec.
```

#### a2.c1.dlg.historique_temoin_cote

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.coast_witness"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Léonie décrit une traction brève
sur la corde, sans bateau à cet
```

Boîte 3 :

```text
endroit.
```

#### a2.c1.dlg.historique_trace_cote

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.coast_mark"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
La marque récente est courte,
sans ligne de montée lente.
```

#### a2.c1.dlg.historique_iris

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.iris_reading"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Iris a fourni une copie de sa
mesure brute. Elle doit rester
```

Boîte 3 :

```text
confrontée aux témoignages.
```

#### a2.c1.dlg.historique_horizon

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.known.horizon_name"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Iris travaille pour Horizon.
Elle observe ; elle ne décide
```

Boîte 3 :

```text
pas des essais.
```

#### a2.c1.dlg.historique_depart

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.route_checks.start"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Le triangle DÉPART mène au
chemin haut.
```

#### a2.c1.dlg.historique_abri

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.route_checks.shelter"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Le carré ABRI marque une
terrasse sèche et la flèche de
```

Boîte 3 :

```text
retour.
```

#### a2.c1.dlg.historique_retour

**Carnet PokéNav — Clémenti-Ville, rendez-vous local** · phase : `historique_carnet`.

Condition : `{"all":[{"flag":"P_REPORTED"},{"flag":"a2.c1.done.route_checks.return"}]}`.

Entrée : `lecture_historique`.

Boîte 1 :

```text
Historique - La même eau
```

Boîte 2 :

```text
Le cercle RETOUR rejoint le
départ sans traverser la trace
```

Boîte 3 :

```text
récente.
```

## Sources et reprise

- `docs/act2/story/CHAPTERS_01_03.md` — SHA-256 `a8330ea1e8886ab5c61bc702cf76fb08ca82bafef4ff8a5fbb20de61acd41c1c`.
- `docs/act2/story/CAST.md` — SHA-256 `e33ef07a6355eb4e0128a564d7e47513451e6a1ae12ca41786e9f5830edee010`.
- `docs/workshop/WORKFLOW_CONTENT.md` — SHA-256 `8bb0f70e1f55ebaef9274acf4da4382434876bdff025f2c15625edb40e35309b`.
- `docs/workshop/DATA_CONTRACTS.md` — SHA-256 `28187c03aff9355d5dee90d29a137edfbbafb78c4013373365b07c36a3bf5713`.
- `tools/workshop/examples/passage/pack.json` — SHA-256 `720cb251bd2503df1ec9d5497e8a0f7d12b842deaa684c27ca6036701f3edeb7`.

NEXT ACTION : faire relire les voix et la jouabilité par un relecteur distinct, qualifier les lieux, puis confier l’adaptation des conditions et des textes au writer d’intégration. Aucun commit ni publication effectué par ce lot.
