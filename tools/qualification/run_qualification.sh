#!/usr/bin/env bash
# Lance toute la campagne synthétique PKHeX dans WSL p21-ubuntu via le contrat tools/p21/wsl_run.sh.
# Usage : tools/qualification/run_qualification.sh [fichier_journal]   (VERBOSE=1 pour le JSON complet)
# Aucune sauvegarde n'est écrite dans le dépôt : les fixtures vivent dans un dossier temporaire WSL supprimé en fin de run.
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)
log=${1:-}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
# archive minimale : sources et projets uniquement (sans bin/obj)
tar c -C "$root" -f "$tmp/src.tar" --exclude=bin --exclude=obj tools/qualification/fixture_gen tools/qualification/pkhex_check
printf 'VERBOSE=%s\n' "${VERBOSE:-0}" > "$tmp/run.sh"
cat "$root/tools/qualification/wsl_inner.sh" >> "$tmp/run.sh"
set +e
if [ -n "$log" ]; then "$root/tools/p21/wsl_run.sh" "$tmp/run.sh" "$tmp/src.tar" | tee "$log"; rc=${PIPESTATUS[0]}
else "$root/tools/p21/wsl_run.sh" "$tmp/run.sh" "$tmp/src.tar"; rc=$?; fi
exit $rc
