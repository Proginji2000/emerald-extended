#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/thor_lib.sh"
[[ $# -ge 1 ]] || { echo "Usage : $0 pull DOSSIER | push FICHIER DOSSIER" >&2; exit 2; }
mode=$1; shift
case "$mode" in
    pull) [[ $# == 1 ]] || exit 2; thor_evidence_dir "$1";;
    push) [[ $# == 2 && -f $1 && -r $1 ]] || { echo 'Fichier de sauvegarde lisible et dossier requis.' >&2; exit 2; }; source_file=$(realpath -- "$1"); thor_evidence_dir "$2";;
    *) echo 'Mode attendu : pull ou push.' >&2; exit 2;;
esac
out=$(mktemp -d "$THOR_EVIDENCE_DIR/save-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")
if [[ $mode == push ]]; then thor_adb shell am force-stop "$THOR_DEV_PACKAGE"; fi
thor_transfer pull "$THOR_SAVE_PATH" "$out/avant.sav"
[[ -s $out/avant.sav ]] || { echo 'Sauvegarde distante vide ou inaccessible.' >&2; exit 1; }
(cd "$out" && sha256sum avant.sav > SHA256SUMS)
if [[ $mode == push ]]; then
    # Freeze the supplied input before transfer so the compared hash matches the bytes sent.
    cp -- "$source_file" "$out/installee.sav"
    [[ -s $out/installee.sav ]] || { echo 'Sauvegarde fournie vide.' >&2; exit 1; }
    expected=$(thor_sha "$out/installee.sav")
    thor_transfer push "$THOR_SAVE_PATH" "$out/installee.sav"
    thor_transfer pull "$THOR_SAVE_PATH" "$out/apres.sav"
    actual=$(thor_sha "$out/apres.sav")
    (cd "$out" && sha256sum installee.sav apres.sav >> SHA256SUMS)
    [[ $expected == "$actual" ]] || { echo "Échec : empreinte après push différente. Sauvegarde initiale : $out/avant.sav" >&2; exit 1; }
fi
printf 'Sauvegarde et empreintes : %s\n' "$out"
