# Broker GitHub et fork public `emerald-android` (analyse du 29/11/2026)

## Faits (lecture de `/usr/local/libexec/aw-gh`, lisible)
- `repo-view` et `push` n'agissent que sur les slugs du registre protégé `/var/lib/gh-broker/registry`.
- `push` relit la visibilité distante avec `gh repo view` et **refuse tout dépôt non `PRIVATE`** (« dépôt distant absent ou non privé : push refusé », code 3).
- `aw-gh-admin allow` a refusé le slug : « introuvable ou non privé (ou broker non authentifié : utilisez --offline) ». Le message indique que l'inscription exige elle aussi un dépôt privé vérifié.
- Un fork d'un dépôt public reste public sur GitHub ; il ne peut pas être rendu privé. La visibilité ne doit pas être modifiée.
- NON MESURÉ : le code exact de `aw-gh-admin` (root-only, illisible par `codex-qualif`) et l'effet précis de `--offline` (probablement : inscription sans contrôle GitHub). Même inscrit via `--offline`, `push` resterait refusé par la règle ci-dessus.

## Options
- **A — aucune modification du broker (recommandée pour avancer)** : créer un dépôt **privé** de travail (`aw-gh repo-create-private emerald-extended`, procédure standard, déjà autorisée pour les nouveaux dépôts de développement) et y publier les branches par bundle. Le fork public reste la référence upstream/PR ; l'intégration se fait ensuite par PR manuelle ou par vous. Je n'ai pas créé ce dépôt : il s'ajoute à votre compte, dites-moi si vous le voulez.
- **B — adaptation ciblée du broker** : `aw-gh-public-fork.patch` n'autorise un push vers un dépôt PUBLIC que si l'entrée du registre porte `"source": "public-fork"` (écrite uniquement par l'administrateur). Tous les autres dépôts publics restent refusés. Le patch s'applique proprement à la copie actuelle (vérifié, `py_compile` OK). Le script `broker-public-fork-apply.sh` l'applique, sauvegarde `aw-gh` et inscrit le slug. Effets : toute branche poussée devient publique immédiatement ; les branches de design Extended seraient visibles. Aucun secret ne doit être dans les bundles (ROM, saves, clés exclus).

## Commande opérateur unique (option B uniquement, `codex-admin`)
    sudo bash /home/codex-qualif/projects/emerald-android/docs/operator/broker-public-fork-apply.sh
(Le dépôt doit être lu depuis une branche du checkout ; le script n'utilise que le patch voisin.) Retour arrière : restaurer `/usr/local/libexec/aw-gh.bak-*` et supprimer `/var/lib/gh-broker/registry/emerald-android`.
