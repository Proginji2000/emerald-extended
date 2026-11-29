#!/usr/bin/env bash
# À exécuter UNE FOIS par codex-admin (root) sur VM9501 : sudo bash broker-public-fork-apply.sh
# Autorise le push par bundle vers Proginji2000/emerald-android (fork PUBLIC du propriétaire) et rien d'autre.
# Ne change pas la visibilité du dépôt, n'élargit aucun autre dépôt, garde une sauvegarde de aw-gh.
set -euo pipefail
SLUG=emerald-android; AW=/usr/local/libexec/aw-gh; REG=/var/lib/gh-broker/registry
HERE="$(cd "$(dirname "$0")" && pwd)"
[ "$(id -u)" = 0 ] || { echo "root requis"; exit 1; }
[ -d "$REG" ] || { echo "registre absent"; exit 1; }
[ -e "$REG/$SLUG" ] && { echo "déjà inscrit : $SLUG"; exit 1; }
grep -q 'def public_fork' "$AW" && { echo "patch déjà appliqué"; exit 1; }
cp -p "$AW" "$AW.bak-$(date +%Y%m%d%H%M%S)"
patch --dry-run -s "$AW" < "$HERE/aw-gh-public-fork.patch"
patch -s "$AW" < "$HERE/aw-gh-public-fork.patch"
python3 -m py_compile "$AW" && rm -rf /usr/local/libexec/__pycache__
tmp=$(mktemp -p "$REG" .new.XXXXXX)
printf '{"slug": "%s", "source": "public-fork", "by": "codex-admin", "at": %s}\n' "$SLUG" "$(date +%s)" > "$tmp"
chown --reference="$REG" "$tmp"; chmod 0644 "$tmp"; ln "$tmp" "$REG/$SLUG"; rm -f "$tmp"
sudo -n -u gh-broker "$AW" repo-view "$SLUG" && echo "OK : $SLUG inscrit (fork public, push par bundle uniquement)"
