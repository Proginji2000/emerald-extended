#!/usr/bin/env bash
# Campagne exclusivement synthétique, exécutée dans WSL par le contrat P21 existant.
# Usage : run_profiles.sh [journal] ; aucune sauvegarde n'est copiée depuis ou vers le dépôt.
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)
log=${1:-}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tar c -C "$root" -f "$tmp/src.tar" --exclude=bin --exclude=obj tools/qualification/fixture_gen tools/qualification/profile_gen tools/qualification/pkhex_check
cp "$root/tools/qualification/wsl_profiles_inner.sh" "$tmp/run.sh"
set +e
if [ -n "$log" ]; then
  "$root/tools/p21/wsl_run.sh" "$tmp/run.sh" "$tmp/src.tar" | tee "$log"; rc=${PIPESTATUS[0]}
else
  "$root/tools/p21/wsl_run.sh" "$tmp/run.sh" "$tmp/src.tar"; rc=$?
fi
exit "$rc"
