# Atelier Extended — produire, valider et soumettre un lot

**Statut : procédure du prototype.** Elle couvre un lot de contenu décrit en JSON (cartes virtuelles, PNJ, dresseurs, rencontres, dialogues FR, quêtes). Elle ne couvre ni la génération native, ni l'allocation d'IDs réels, ni la publication. Contrats : [DATA_CONTRACTS.md](DATA_CONTRACTS.md). Outils : [TOOLING_AUDIT.md](TOOLING_AUDIT.md).

## Rôles

| Rôle | Fait | Ne fait pas |
|---|---|---|
| Agent auteur | Écrit le manifeste et ses tests dans son worktree ; exécute le validateur et les tests ; rédige le rapport | Commit, fusion, push, GitHub, allocation native, modification hors de son périmètre |
| Coordinateur | Crée la branche, relit, rejoue les contrôles, commite, fusionne dans l'intégration, publie par le broker | Accepter un lot sur la seule foi d'un code 0 ou d'un rapport d'agent |
| Relecteur distinct | Relit le texte FR, la cohérence Hoenn et la jouabilité | Remplacer les tests moteur ou Thor |

## Prérequis

- Un worktree dédié par lot et par agent écrivain. Un seul écrivain par périmètre.
- Python 3 de la bibliothèque standard ; aucun paquet à installer.
- Aucune ROM, sauvegarde, tuile, sprite, son ou texte du jeu dans le lot. Tout contenu est original et fictif.
- Pour mesurer les largeurs de texte : un arbre préparé `build/upstream` (voir `docs/DEVELOPMENT.md`). Sans lui, la largeur en pixels reste NOT MEASURED.

## Procédure de l'agent auteur

1. Partez de la branche fournie par le coordinateur, de la forme `work/ee-<lot>-<AAAAMMJJ>`, issue de `integration/ee-<AAAAMMJJ>`. Ne créez pas d'autre branche.
2. Réservez les IDs virtuels dans `registry`, dans les plages de DATA_CONTRACTS.md. Dérivez-les de `docs/architecture/ID_ALLOCATION.md` (base du domaine + valeur logique, par exemple `flag:0x0101` → 1000257). N'en réutilisez aucun déjà publié.
3. Écrivez le manifeste sous `tools/workshop/examples/` ou à l'emplacement indiqué par le coordinateur. Prenez `tools/workshop/examples/pilot_chapter.json` comme modèle.
4. Découpez chaque dialogue en boîtes de deux lignes au plus. N'écrivez ni `\n`, ni `\p`, ni `$` : la mise en forme moteur est générée plus tard. Utilisez seulement `{PLAYER}`, `{RIVAL}` et `{STR_VAR_1..3}`.
5. Déclarez chaque flag requis par une étape ou un dresseur, et posez-le une seule fois. Gardez chaque récompense par un flag posé dans la même étape.
6. Lancez le validateur :

   ```sh
   python3 -I tools/workshop/ee_validate.py --json <manifeste>
   ```

   Code 0 : continuez. Code 1 : corrigez chaque entrée de `errors` (champ `rule`) et relancez. Code 2 : l'entrée est inévaluable ; corrigez le fichier ou le chemin, ne contournez pas.
7. Si `build/upstream` existe, relancez avec `--engine-tree build/upstream`. Corrigez toute erreur `dialogue.width` ou `dialogue.charset`.
8. Ajoutez des tests unittest pour toute nouvelle règle ou tout cas limite du lot, positifs et négatifs, dans `tools/workshop/tests/`.
9. Lancez la suite :

   ```sh
   python3 -I -m unittest discover -s tools/workshop/tests -v
   ```

10. Rédigez le rapport (section suivante). Ne commitez pas.

**STOP** si une règle exige une donnée protégée, une allocation native, une modification hors du périmètre, ou si un autre écrivain modifie les mêmes fichiers.

## Rapport de soumission

Le rapport suit STATUS / RESULT / CHANGES / VERIFICATION / RISKS / NEXT ACTION. Il contient :

- la sortie JSON réelle du validateur (au minimum `status`, `exit_code`, `errors`, `warnings`, `not_measured`) ;
- la dernière ligne réelle de la suite unittest (`OK` ou `FAILED`, nombre de tests) ;
- la liste des fichiers modifiés ;
- les points NOT MEASURED, sans les présenter comme réussis ;
- les avertissements conservés et leur justification.

## Contrôles du coordinateur

1. Vérifiez que le diff reste dans le périmètre annoncé et ne contient aucun asset protégé.
2. Rejouez le validateur et la suite unittest ; comparez avec le rapport.
3. Rejouez les tests moteur concernés depuis l'arbre préparé : `make -C 3ds_port verify` et les tests dédiés de `docs/DEVELOPMENT.md` (par exemple `python3 3ds_port/tests/encounter_tables_test.py --tree build/upstream` si le lot touche aux rencontres). Un lot purement JSON ne change pas encore le moteur ; ces tests servent de non-régression quand une génération native existera.
4. Faites relire le texte FR et la jouabilité par un relecteur distinct.
5. Commitez sur la branche de travail, fusionnez dans `integration/ee-<AAAAMMJJ>`, puis publiez par le broker selon les règles du dépôt.

## Portes non couvertes par ce flux

Le code 0 du validateur n'est pas une acceptation. Restent hors de ce flux et NOT MEASURED : compilation des scripts, rendu FR réel sur Android et 3DS, légalité Gen III complète, sauvegarde/reprise/export, parcours humain sur Thor. Ils suivent `docs/architecture/PILOT_CHAPTER_SPEC.md` (P-01 à P-14) et `docs/workshop/TOOLING_AUDIT.md`.

## Écrire un chapitre de quête (`ee-pack/2`)

**Statut : outillé et compilé sur une copie d’arbre. Pour Passage, la recette console est incomplète : SIGSEGV dans `BeginAnim` au démarrage du combat HUGO, en cours d’analyse ; chapitre non qualifié jouable. Sauvegarde/reprise et Thor NOT MEASURED.** Exemple complet : `tools/workshop/examples/quest_demo/pack.json` (exerce toutes les primitives). Mécanismes moteur réutilisés : [QUEST_MECHANISMS.md](QUEST_MECHANISMS.md). IDs natifs : [NATIVE_ID_AUDIT.md](NATIVE_ID_AUDIT.md). Les packs `ee-pack/1` (Aube) restent acceptés et produisent exactement les mêmes sorties (test `test_quest.AubeNonRegression`, script `tools/workshop/regress_aube.sh`).

### Structure

| Section | Contenu | Règles vérifiées par `ee validate` |
|---|---|---|
| `state.flags` / `state.vars` | nom → clé logique (`flag:0x0150`, `var:0x010A`) | clé liée dans `tools/workshop/data/native_ids.json` ; deux noms sur une clé = collision ; à l'`apply`, une clé pilote (`≥ 0x0100`) n'appartient qu'à un pack |
| `masks` | nom → liste de flags (bit 0 = premier, écrit à droite : `"110"` = A=0, B=1, C=1) | 1 à 16 flags du pack |
| `maps[]` | cartes `ee-pack/1` + `npcs[].script`, `signs[].script`, `coord_events`, `tile_rules`, `access`, `warps[].to`, `visible_if`/`hide_flag` | accessibilité par scénario de `tile_rules`, softlock, warps réciproques (ou `one_way`), comportement de warp de la tuile lu dans l'arbre, porte (`legend.door`) entrée par le dessous |
| `access` | `open_if` (doit exiger `FLAG_SYS_GAME_CLEAR`) + `inside` (tuile de la zone) | Par connexion : `open_if` = condition d'une `tile_rule` ; zone inaccessible depuis les connexions publiques tant qu'elle est fausse, accessible quand tout est ouvert. Par warp : voir `access.via` |
| `scripts` | actions nommées appelées par `{"call": nom}` | graphe d'appel sans cycle |
| `adapters[]` | carte vanilla `MAP_*` + `npcs`, `signs`, `coord_events` | ajouts seulement ; déclencheur gardé par une var du pack ; tuile libre et non occupée (avec arbre) ; `setmetatile` interdit |
| `battle_trainers` | dresseurs combattus par script (`{"battle": …}`) | mêmes règles que `trainers` |
| `puzzle` | `mask`, `lock`, `requires`, `controls`, `solution` | exploration exhaustive des scripts réels des commandes : solution unique, retour à 000 depuis tout état déverrouillé, aucune impasse, verrou impossible sans `requires`, verrou jamais rouvert |
| `journal` | `step_var`, `max_step`, `entries` (`if` → dialogue, du plus avancé au moins avancé), `default` | chaque entrée affichée pour au moins une étape ; génère le script `journal` |
| `difficulty` | `var` liée à `var:0x0004` | niveaux `{"ref_offset": k}` ⇒ section présente ; patch 0091 posé par `ee apply --patches` |
| `access.via = "warp"` / `adapters[].object_hooks` | accès sans connexion, par warps scriptés d'adaptateurs ; redirection du script d'un objet vanilla avec repli `goto` | aucune `attach` dans le pack ; chaque warp d'entrée sous une condition exigeant chaque flag d'`open_if` (dont `FLAG_SYS_GAME_CLEAR`) ; condition du crochet exige `FLAG_SYS_GAME_CLEAR` ; atteignabilité avec élévations (escaliers 0, ponts 15). La conclusion initiale d’échec du verrou avant la Ligue était un **FAUX positif** issu d’une sauvegarde bricolée retirée ; comportement du chargeur 3DS face aux voisins **NOT MEASURED** |
| `dialogues` | pages, ou `{"variants": [{"if", "pages"}], "default"}` | largeur en pixels contre l'arbre ; `{STR_VAR_n}` seulement après un `buffer_*`/`difficulty_preview` du même script |

Actions : `msg`, `ask` (`yes`/`no`), `set`, `clear`, `toggle`, `setvar`, `addvar`, `step`, `if` (`cond`/`then`/`else`), `call`, `setmetatile`, `refresh_tiles`, `redraw`, `sound`, `reward` (`id`, `guard`, `item`/`count`, `money`, `then`, `already`), `battle` (`trainer`, `after`), `warp`, `buffer_number`, `buffer_text`, `difficulty_preview`, `difficulty_freeze` (`fail`), `hide`, `show`, `move_object`, `stop`. Conditions : `flag`, `not_flag`, `var` (`name`, `op`, `value`), `mask` (`name`, `value`), `all`, `any`, `not`. Seuls les flags/vars du pack sont modifiables ; quelques flags/vars vanilla sont lisibles (`FLAG_SYS_GAME_CLEAR`, `VAR_LITTLEROOT_HOUSES_STATE_MAY`…). Profondeur ≤ 6, ≤ 200 actions par script, pas de boucle : tout script termine.

### Procédure

1. Réservez les clés logiques auprès du coordinateur (une plage par chapitre dans `flag:0x0100..0x015C` et `var:0x0100..0x010D`).
2. Écrivez `pack.json` (modèle : `quest_demo`) ; testez hors arbre : `python3 -I tools/workshop/ee.py validate <pack>`.
3. Dans WSL, sur **votre** copie d'arbre : `ee validate <pack> --tree <copie> --strict`, puis `ee apply <pack> --tree <copie> --patches <dépôt>/patches/pokeemerald` (idempotent), puis `ee build --tree <copie> --repo <dépôt> --out <copie>/.ee/out`.
4. Ajoutez vos tests dans `tools/workshop/tests/` ; `python3 -I -m unittest discover -s tools/workshop/tests` doit rester vert.
5. Rapport : sorties réelles de `validate`, `apply`, `build` ; points NOT MEASURED (jeu, sauvegarde/reprise, Thor).

**STOP** : clé logique non liée, ID natif signalé occupé par `ee_ids.py verify`, besoin de modifier un dialogue ou un flag vanilla, écriture hors de votre copie.
