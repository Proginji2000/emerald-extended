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
