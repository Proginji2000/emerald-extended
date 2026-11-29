# Allocation des identifiants Extended

Date : 29 novembre 2026. Base inspectée : commit `b8797fbf68d3e31d62f2f7abf6869a9774a309a6`, branche `work/ee-d-architecture-20261129`.

**STATUS : PARTIAL.** Audit réel des ports et patchs locaux effectué. Aucune plage native libre certifiée. Allocation logique sidecar proposée ci-dessous ; aucun identifiant du moteur modifié ou réservé par du code.

## Où sont les définitions ?

**FAIT — code.** Le jeu complet est construit à partir d'un arbre externe. `3ds_port/full.mk:29` inclut `$(ROOT)/include` et `include/constants` ; `3ds_port/full.mk:34` compile ses sources. Android fixe `ROOT := ..`, ajoute ces mêmes répertoires et inclut `full.mk` : `android_port/android.mk:70`, `android_port/android.mk:83`, `android_port/android.mk:105`. Il n'existe donc pas un second espace flags/vars Android indépendant du moteur commun.

**FAIT — code.** La référence moteur est épinglée à `76463dac15cad36aca5e2b3f6366abf9e53f814f` (`upstream.lock:1`). Le bootstrap place cet arbre dans `build/upstream`, applique les patchs dans l'ordre et copie les ports (`tools/bootstrap.py:14`, `tools/bootstrap.py:122`, `tools/bootstrap.py:168`, `tools/bootstrap.py:174`). Il n'a pas été lancé : il peut récupérer des sources et réinitialiser son arbre, hors besoin de cette passe documentaire.

**FAIT — observation locale.** `build/upstream` est absent. `rg --files -g 'flags.h' -g 'vars.h' -g 'global.h' -g 'event_data.c'` ne trouve aucun fichier dans ce worktree. Une vérification ciblée du `build/upstream` du checkout principal ne trouve pas non plus les trois fichiers moteur attendus. Les fichiers natifs attendus sont `include/constants/flags.h`, `include/constants/vars.h`, les structures de sauvegarde et `src/event_data.c` dans cet arbre, pas dans les deux répertoires de port seuls. Les patchs en contiennent seulement des fragments. Cette observation ne démontre pas que les plages non visibles sont libres.

## Occupations et limites vérifiées

| FAIT local | Preuve fichier:ligne | Conséquence |
| --- | --- | --- |
| `VAR_LAST_REPEL` est un alias de `VAR_UNUSED_0x404E`, soit `0x404E` | `patches/pokeemerald/0016-repel-prompt.patch:50`, `patches/pokeemerald/0016-repel-prompt.patch:51`, écriture `patches/pokeemerald/0016-repel-prompt.patch:71` | Exclure `0x404E`, malgré son nom `UNUSED` |
| `VAR_QUICK_BALL_LAST` utilise `VAR_UNUSED_0x40F7` | `patches/pokeemerald/0006-quick-ball.patch:44`, écritures `patches/pokeemerald/0006-quick-ball.patch:186`, `patches/pokeemerald/0006-quick-ball.patch:220` | Exclure `0x40F7` ; valeur numérique indiquée par le nom, définition finale à confirmer dans le moteur |
| Les vars persistantes sont adressées via `gSaveBlock1Ptr->vars[id - VARS_START]` ; les spéciales via une autre table | `patches/pokeemerald/0090-android-clang.patch:688`, `patches/pokeemerald/0090-android-clang.patch:692` | Ne pas supposer qu'une valeur hors plage étend le tableau ; ne pas stocker une progression dans une spéciale temporaire |
| Un flag de contact existant est réassigné à une expression de base + rematch | `patches/pokeemerald/0005-port-hooks.patch:179`, `patches/pokeemerald/0005-port-hooks.patch:183` | Les flags incluent des plages dérivées ; contrôler les expressions, pas seulement les constantes hexadécimales |
| Le port lit les flags de badges et de visite d'origine | `3ds_port/src/3ds_bottom_ui.c:3112`, `3ds_port/src/3ds_bottom_ui.c:3642` | Les badges de maîtrise et découvertes Extended doivent rester distincts |
| Le masque des villes visitées du snapshot est `u16` | `3ds_port/src/3ds_bottom_ui.c:2301` | Une allocation de nouvelle ville ne suffit pas à étendre le rendu |
| Les clés de carte utilisées par les rencontres sont copiées dans deux `u8` | `3ds_port/src/3ds_bottom_ui.c:3444` | Vérifier groupe/numéro dans tous les consommateurs avant allocation native |
| La section régionale du snapshot est `u8` | `3ds_port/src/3ds_bottom_ui.c:2297` | Auditer bornes et sentinelles, sans repousser arbitrairement `MAPSEC_NONE` |
| Le cache natif 64 bits a `NATIVE_SLOTS=2048` et des tableaux de moitié pour chaque type | `3ds_port/src/3ds_map_loader.c:150`, `3ds_port/src/3ds_map_loader.c:160` | Capacité de cache, pas plage de map IDs libre ; compter les variantes et structures partagées |
| Le lookup de carte indexe les groupes ; le layout utilise un index moins un | `3ds_port/src/3ds_map_loader.c:296`, `3ds_port/src/3ds_map_loader.c:301` | Une clé logique Extended ne peut pas être passée directement à ces accesseurs |
| La sauvegarde a un contrôle de tailles et de membres entre ABI | `android_port/tools/check_save_layout.py:26`, `android_port/tools/check_save_layout.py:128` | Étendre les tableaux sauvegardés contredirait le contrat sans preuve ; ne pas le faire |

**RECOMMANDATION.** Traiter toutes les plages de flags/vars natives comme indisponibles à une nouvelle allocation jusqu'à audit complet. Cela signifie « non certifiées », pas « entièrement occupées ». Les deux alias ci-dessus sont des exclusions prouvées ; ils ne constituent pas une liste exhaustive d'occupations. Les bornes numériques `NUM_FLAGS`, `VARS_START/END`, spéciales et trainers ne sont pas confirmées dans les sources complètes de cette passe. Aucune plage libre ne doit être inventée à partir d'une connaissance d'une autre révision de pokeemerald.

## Registre proposé : domaines distincts

**RECOMMANDATION — révisable.** Une clé est `(namespace, type, valeur)`, sérialisée explicitement dans le sidecar. Namespace proposé `emerald_extended`, registre version 1. Valeur non signée sur 32 bits, zéro réservé à « absent », sauf l'enum d'état de monde. Le type fait partie de l'identité ; `flag:1` et `quest:1` ne sont pas le même ID.

Ces plages sont libres **dans ce nouveau registre proposé**. Elles ne prétendent pas être libres dans la save native. Aucun préfixe numérique ne transforme `FlagGet` ou `VarGet` en accesseur sidecar : une API distincte sera nécessaire, avec validation de type et de borne. Les variables structurées ne sont pas limitées artificiellement à un `u16` natif.

| Type | Plage logique proposée | Usage et statut |
| --- | --- | --- |
| `flag` | `0x0001–0x00FF` | Événements globaux II ; petits booléens |
| `flag` | `0x0100–0x01FF` | Pilote EE-015 ; aucun flag vanilla |
| `flag` | `0x0200–0x07FF` | Chapitres II ultérieurs ; non distribués individuellement |
| `flag` | `0x0800–0x0FFF` | Réservé pour III ; pas de contenu engagé |
| `var` | `0x0001–0x00FF` | État de monde, progression et références globales |
| `var` | `0x0100–0x01FF` | Automate du pilote |
| `var` | `0x0800–0x0FFF` | Extension III réservée |
| `quest` | `0x0001–0x00FF` | Carnet ; seule `0x0001` proposée pour le pilote |
| `location` | `0x0100–0x01FF` | Lieux du pilote ; variantes séparées par état |
| `location` | `0x0200–0x07FF` | Lieux II ; IDs natifs non alloués |
| `location` | `0x0800–0x0FFF` | Lieux III réservés, non produits |
| `source`, `reward`, `trainer`, `edge`, `anchor` | Chacun `0x0100–0x01FF` | Identités du pilote, domaines indépendants |
| `source`, `reward`, `trainer`, `edge`, `anchor` | Chacun `0x0200–0x07FF`, puis `0x0800–0x0FFF` | Réservation II, puis III ; usages précis à enregistrer |

### Sous-ensemble concret pour les six spécifications

| Clé typée proposée | Symbole / donnée | Contrat |
| --- | --- | --- |
| `flag:0x0001` | `mission_accepted` | Consentement engagé une fois |
| `flag:0x0002` | `act2_resolved` | Résolution II, pas simple victoire d'arène |
| `var:0x0001` | `world_state` | I=0 ; II=1 ; III_P=2 ; III_C=3 |
| `var:0x0002` | `story_phase` | 0–10 pour II ; objectifs parallèles séparés |
| `var:0x0003` | `mastery_badges` | Masque de huit bits distinct du natif |
| `var:0x0004` | `difficulty_ref` | Structure versionnée ; figée à l'acceptation |
| `var:0x0005` | `safe_anchor` | Référence typée vers une ancre ; pas un numéro de warp natif |
| `var:0x0006` | `reserve_phase` | Enum none/prepared/active/released |
| `flag:0x0100` | `pilot_discovered` | Entrée du carnet après découverte |
| `flag:0x0101` | `pilot_surveyed` | Trois observations et énigme résolue |
| `flag:0x0102` | `pilot_reported` | Rapport et prix engagés ensemble |
| `var:0x0100` | `pilot_step` | Étape de l'automate du chapitre |
| `var:0x0101` | `pilot_observations` | Masque des trois repères observés |
| `var:0x0102` | `pilot_puzzle` | État valide des trois vannes et cycle de drainage |
| `quest:0x0001` | `pilot_releve` | Titre FR provisoire « Un passage à rétablir » |
| `location:0x0100`, `:0x0101` | R, D | Route et petit donjon, clés stables ; aucun mapGroup/mapNum choisi |
| `reward:0x0100` | `pilot_annotation` | Annotation unique du carnet, sans item natif |
| `source:0x0100` | Rapport chez Seko | Source du prix ; une relocalisation ne change pas cet ID |
| `trainer:0x0100–0x0102` | T1, T2, T3 | Combats du pilote ; mapping natif à qualifier |
| `edge:0x0100–0x0106` | C→R, R→C, R→D, D→R, raccourci R→C, annexe aller, annexe retour | Un ID par sens, dans cet ordre ; gardes décrites dans le graphe |
| `anchor:0x0100–0x0103` | Entrée R, entrée D, base laboratoire, annexe D | Chaque ancre doit être résolue et testée dans le manifeste ; les ancres vanilla restent référencées par l'adaptateur |

`discovered_locations`, `objective_done`, historique, journal de gains, `entry_anchor`, `return_anchor` et versions de manifeste sont des champs structurés du schéma. Ils référencent le registre ; ils n'empruntent pas des vars natives supplémentaires. Les variantes d'un lieu partagent sa clé ; les ancres portent l'état où elles sont valides.

## Procédure d'allocation native ultérieure

1. Obtenez un arbre local déjà préparé du moteur exact, avec patchs et profil FR connus. Relevez commit, empreinte de la série de patchs et configuration. Ne lancez pas un bootstrap destructif sur des travaux existants.
2. Relevez `flags.h`, `vars.h`, `event_data.c`, structures sauvegardées, macros de scripts et tables générées. Évaluez les aliases et bornes réelles après préprocesseur. Inventoriez C, assembleur, scripts, JSON et patchs, y compris usages numériques directs.
3. Calculez l'union des usages persistants, temporaires, trainers, systèmes et générés. Ajoutez explicitement `0x404E` et le candidat `0x40F7` occupés par les patchs. Un commentaire `UNUSED` ne prouve pas l'absence d'usage.
4. Pour les cartes, auditez groupes, numéros, layouts, sections PokéNav, destinations Vol et soins, sentinelles et compteurs. Pour les combats, auditez trainer IDs, flags de victoire et rematches sans réutiliser un dresseur vanilla.
5. Publiez la table des plages libres avec preuves fichier:ligne de la révision finale, puis liez chaque clé logique à un ID natif compatible. Conservez les IDs vanilla ; ne renumérotez pas pour gagner de la place.
6. Vérifiez collisions et bornes à la génération, puis scripts, sauvegarde/reprise, export vanilla et les deux ABI. Bloquez l'intégration si une clé manque ou si un ID natif inconnu peut être exporté.

**STOP.** Aucun `setflag`/`setvar` Extended natif, ni nouvelle carte numérotée, avant cet inventaire. Le sidecar évite la pression sur les flags, mais ne résout pas à lui seul l'adressage des scripts, objets d'événement, dresseurs ou cartes.

## Vérifications et point de reprise

**VERIFICATION.** `git status --short --branch` a confirmé la branche demandée et un arbre initial propre. Recherche avec `rg` dans `3ds_port/`, `android_port/` et `patches/pokeemerald/`, puis lecture numérotée des sources citées. Absence de `build/upstream` contrôlée par `test -d`. Aucun accès GitHub, téléchargement, bootstrap, compilation ou test de sauvegarde.

**RISKS.** P1 pour une allocation native sans preuves complètes ; P0 si une collision écrase des données. Le nombre de flags libres est **NOT MEASURED**. Les tableaux du cache ne prouvent aucune capacité de nouvelles cartes utilisable.

**NEXT ACTION.** Reprendre à l'étape 1 de l'audit natif. Ce fichier conserve l'épingle, les collisions connues et le registre proposé pour éviter de refaire les hypothèses. La certification native reste **BLOCKED** par l'absence du moteur ; les six documents restent une conception révisable.
