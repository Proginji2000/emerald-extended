# Contrats d'atelier Extended — proposition v1

**Statut : prototype hors moteur.** Ce contrat sépare les identifiants virtuels de leur éventuelle allocation native. Aucun numéro ci-dessous n'est autorisé dans une sauvegarde, une table du jeu ou un paquet. La disponibilité d'une plage native sans collision n'est pas démontrée : l'arbre upstream construit, les constantes exactes, les extensions et toutes les sauvegardes compatibles n'ont pas été inventoriés. STOP avant toute allocation native ou migration.

## Identifiants et réservation

| Domaine | Espace virtuel du prototype | Règle pour une allocation native future |
|---|---|---|
| Flag | 1000000–1099999 | Inventorier constantes, usages et bits sérialisés, y compris flags temporaires et extensions ; préférer état Extended séparé si qualifié. |
| Var | 1100000–1199999 | Inventorier valeurs, plages spéciales et sérialisation ; ne pas confondre index et valeur. |
| Trainer | 1200000–1299999 | Inventorier table, limites de champs et références de scripts ; nouvelle entrée liée au build. |
| Text | 1300000–1399999 | Registre logique stable ; les symboles/adresses et l'encodage compilés ne sont pas ces nombres. |
| Map | `(group 1000–1999, num 0–999)` | Couple virtuel hors représentation native supposée ; inventorier `gMapGroups`, tailles exactes, sentinelles, warps, sauvegardes et limites de chaque cible. |
| Événement, script, quête, rencontre | Noms stables à espace de noms, par exemple `ee.route.panneau` | Vérifier unicité par domaine et toutes références ; les objets d'événement peuvent avoir des identifiants locaux à leur carte. |

Chaque registre de production doit conserver propriétaire, état, historique, source, première version, identifiant virtuel, allocation cible et tombstone ; ne jamais réutiliser silencieusement un ID publié. Allocation transactionnelle, comparaison exhaustive avec toutes les constantes et plages vanilla et avec les branches Extended intégrées. À défaut de preuve, refuser la génération native. Le prototype ne compare pas plusieurs manifestes ni l'upstream.

## Objets sources proposés

Ces contrats décrivent la future chaîne, et ne sont **pas** des schémas tous implémentés dans le prototype.

| Objet | Champs minimaux et invariants de production proposés |
|---|---|
| Map | `id`, `group`, `num`, nom FR, dimensions, layout, tilesets, couches/collisions, altitude, connexions dirigées, warps, événements, rendu voxel, actes d'accès. Dimensions et coordonnées bornées ; destinations et retours cohérents ; palettes et metatiles compatibles. |
| Event | `id`, carte, type (objet, coordonnée, décor, warp), position, conditions, référence script, visibilité, priorité, déclenchement et effet. Identifiant local unique ; chaque condition et destination existe ; pas de déclenchement multiple involontaire. |
| Script | `id`, entrées, commandes, préconditions, effets sur flags/vars, sorties, dialogue, résultat d'échec et reprise. Vérifier symboles, types, cycle, attente, fermeture dialogue et retour de défaite. |
| Trainer | ID virtuel, classe, nom FR, équipe ordonnée (espèce, niveau, capacités, objets et attaques), script avant/après, récompense, flag de victoire. Vérifier espèces et règles de combat Gen III, bornes, références et non-duplication de récompense. |
| Encounter | `id`, carte, méthode, conditions, taux, liste pondérée espèces et plages de niveaux, provenance et méthode officielle. Vérifier somme des poids, plages, cohérence temporelle et légalité Gen III ; une table valide ne prouve pas la provenance. |
| Quest | `id`, étapes, préconditions, transitions, effets idempotents, récompenses, objectifs, fin/échec, accès et version de migration. Vérifier absence de cycles bloquants, reprise et retour après défaite, absence de récompense dupliquée. |
| Dialogue FR | ID virtuel, locuteur, texte original FR, contexte, variantes, variables, contrôle de flux et contraintes d'affichage. Vérifier unicité, références, encodage/charmap réellement utilisé, longueurs, retours à la ligne, substitution et rendu ; revue humaine FR. |

Un PNJ est un objet de carte et un ensemble de scripts/dialogues ; une ville, route ou donjon est une ou plusieurs cartes avec leurs connexions et objectifs. Les sprites, tilesets et sons sont référencés par chemins de sources originales, licences, empreintes et paramètres de conversion ; contrôler transparence, palettes, dimensions et animation, ainsi que formats et boucles audio. Ne pas publier de contenu issu d'une ROM ou d'une sauvegarde.

## Prototype exécutable

```sh
python3 tools/workshop/ee_validate.py tools/workshop/examples/pilot_route.json
python3 -m unittest discover -s tools/workshop/tests -v
```

La racine JSON comporte `schema: 1`, `registry` avec les quatre listes d'entiers virtuels, `maps` avec `id`, `group`, `num`, et exactement les actes `I`, `II`, `III`. Pour chaque acte : `start`, listes non vides `safe` et `goals`, puis `connections` avec objets orientés `{ "from": "…", "to": "…" }`. Une connexion bidirectionnelle exige deux arcs. Le fichier pilote est fictif et sans asset. Les cartes non accessibles dans un acte peuvent exister, mais chaque objectif déclaré doit être accessible depuis `start`. Tout nœud atteint doit avoir un chemin orienté vers au moins une carte `safe`. `safe` doit représenter une sortie ou un lieu réellement sûr, justifié lors de la revue.

Le programme refuse JSON à clés dupliquées, types incorrects pour les champs vérifiés, IDs et couples dupliqués, valeurs hors plages, références inconnues, arcs dupliqués, acte manquant, objectif inaccessible et piège orienté. Sortie 0 = ces contrôles statiques ont réussi ; sortie 1 = erreur de lecture ou de validation. Les champs additionnels ne sont pas validés. L'unicité est locale au manifeste et par domaine ; les noms de scripts, événements, quêtes et rencontres ne sont pas analysés par ce prototype.

**Limites :** chaque acte représente un seul instant figé choisi par l'auteur ; aucune transition de flags, capacité de déplacement, collision, déplacement orienté intra-carte, warp, sauvegarde/reprise, retour après défaite, temps, récompense, équipe, script ou légalité n'est simulée. Une carte non atteinte n'est pas testée comme point de chargement. Le contrôle ne prouve pas l'absence générale de softlock ; il faut modéliser et tester les états accessibles et les points de reprise réels.

## Contrôles futurs et critères d'acceptation

- Inventorier automatiquement l'amont épinglé et les patches ; échouer sur collision ou allocation non démontrée ; produire une table de correspondance reproductible par build et locale.
- Valider tous les schémas, références, bornes, art original et licences ; compiler les scripts et mesurer le rendu FR sur les deux cibles.
- Explorer les états de progression et les transitions, y compris consommables, capacités, événements, défaite et reprise ; vérifier l'accessibilité et l'échappement depuis chaque état atteignable et chaque sauvegarde autorisée.
- Comparer les builds et ABI, reconstruire recette/CRC, vérifier 2D, voxel, audio, tests de non-régression et captures ; audit humain puis qualification sur Thor et 3DS.
- Appliquer la matrice sauvegarde/export/légalité de `docs/EMERALD_EXTENDED_COMPATIBILITY.md` ; la solution sidecar reste une hypothèse à qualifier. Ces contrôles futurs sont **NOT MEASURED** ici.
