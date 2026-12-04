#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/thor_lib.sh"
[[ $# == 1 ]] || { echo "Usage : $0 DOSSIER_PREUVES" >&2; exit 2; }
thor_evidence_dir "$1"
out=$(mktemp -d "$THOR_EVIDENCE_DIR/collect-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")
status=0
if thor_adb shell dumpsys package "$THOR_DEV_PACKAGE" > "$out/package.txt"; then
    parse_status=0
    python3 - "$out/package.txt" "$out/version.json" <<'PY' || parse_status=$?
import json, pathlib, re, sys
text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
result = {}
for key in ('versionName', 'firstInstallTime', 'lastUpdateTime', 'codePath'):
    match = re.search(r'^\s*' + key + r'\s*=\s*(.*?)\s*$', text, re.M)
    result[key] = match.group(1).strip() if match else None
pathlib.Path(sys.argv[2]).write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
if not all(result.values()):
    print('Métadonnées de paquet incomplètes.', file=sys.stderr)
    sys.exit(1)
PY
    (( parse_status == 0 )) || status=1
    code_path=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["codePath"] or "")' "$out/version.json")
    if [[ $code_path =~ ^/data/app/[a-zA-Z0-9_./~+=-]+$ && $code_path != *..* ]]; then
        apk="$code_path/base.apk"
        if thor_adb shell sha256sum "$apk" > "$out/apk-sha256.txt" && [[ $(awk '{print $1}' "$out/apk-sha256.txt") =~ ^[a-fA-F0-9]{64}$ ]]; then
            :
        elif thor_transfer pull "$apk" "$out/base.apk"; then
            (cd "$out" && sha256sum base.apk > apk-sha256.txt)
            rm -- "$out/base.apk"
        else
            echo 'Empreinte de base.apk indisponible.' >&2; status=1
        fi
    else
        echo 'Chemin codePath absent ou invalide.' >&2; status=1
    fi
else
    echo 'dumpsys package a échoué.' >&2; status=1
fi
if ! thor_adb shell ls -l /data/tombstones > "$out/tombstones.txt" 2> "$out/tombstones.err"; then
    echo 'Liste des tombstones inaccessible.' >&2; status=1
fi
if ! thor_adb shell dumpsys dropbox --print data_app_native_crash > "$out/dropbox.txt" 2> "$out/dropbox.err"; then
    echo 'Collecte dropbox impossible.' >&2; status=1
fi
# Bound logcat on the device; filter locally without an Android or Windows pipe.
if thor_adb logcat -d -t 2000 > "$out/logcat.tmp" 2> "$out/logcat.err"; then
    grep -iE 'com[.]cer0[.]emerald[.]dev|fatal exception|fatal signal|tombstone|crash_dump' "$out/logcat.tmp" > "$out/logcat.txt" || true
    rm -- "$out/logcat.tmp"
else
    rm -f -- "$out/logcat.tmp"
    echo 'Collecte logcat impossible.' >&2; status=1
fi
(cd "$out" && find . -maxdepth 1 -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
printf 'Collecte : %s\n' "$out"
exit "$status"
