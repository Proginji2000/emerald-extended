#!/usr/bin/env bash
set -euo pipefail

THOR_PACKAGE=${THOR_PACKAGE-com.cer0.emerald.dev}
THOR_DEV_PACKAGE=com.cer0.emerald.dev
THOR_SAVE_PATH=/sdcard/Android/data/com.cer0.emerald.dev/files/fr/sdmc/3ds/emerald3ds/emerald3ds.sav
THOR_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd -P)
THOR_HELPER="$THOR_ROOT/tools/thor/thor_parse.py"
THOR_COMMAND_TIMEOUT=${THOR_COMMAND_TIMEOUT:-20}
[[ $THOR_COMMAND_TIMEOUT =~ ^[0-9]{1,3}$ ]] && (( 10#$THOR_COMMAND_TIMEOUT >= 1 && 10#$THOR_COMMAND_TIMEOUT <= 300 )) || { echo "THOR_COMMAND_TIMEOUT doit être entre 1 et 300." >&2; return 2 2>/dev/null || exit 2; }

thor_require_dev() {
    if [[ $THOR_PACKAGE != "$THOR_DEV_PACKAGE" ]]; then
        printf 'Refus : seul le paquet %s est autorisé.\n' "$THOR_DEV_PACKAGE" >&2
        return 2
    fi
}
thor_require_dev

thor_adb() {
    if [[ -n ${THOR_ADB_CMD:-} ]]; then
        local -a command
        read -r -a command <<< "$THOR_ADB_CMD"
        timeout "$THOR_COMMAND_TIMEOUT" "${command[@]}" "$@" </dev/null
    else
        # All arguments supplied by the tools are fixed strings or validated numbers.
        timeout "$THOR_COMMAND_TIMEOUT" ssh pc-principal "C:\ProgramData\P21\platform-tools\adb.exe -P 5038 -s a83d49c2 $*" </dev/null
    fi
}

# Windows adb runs on the SSH host. Stage transfers in a random temporary file,
# delete it in finally, and stream bytes over SSH without a text conversion.
thor_transfer() {
    local operation=$1 remote=$2 local_file=$3 encoded
    if [[ -n ${THOR_ADB_CMD:-} ]]; then
        if [[ $operation == pull ]]; then thor_adb pull "$remote" "$local_file"; else thor_adb push "$local_file" "$remote"; fi
        return
    fi
    # The only permitted remote file names are fixed by the caller, never shell input.
    [[ $remote == "$THOR_SAVE_PATH" || $remote == /data/app/*/base.apk ]] || { echo 'Chemin de transfert refusé.' >&2; return 2; }
    [[ $remote =~ ^/[a-zA-Z0-9_./~+=-]+$ ]] || { echo 'Chemin de transfert invalide.' >&2; return 2; }
    encoded=$(python3 - "$operation" "$remote" <<'PY'
import base64, sys
op, remote = sys.argv[1:]
script = r'''$ErrorActionPreference = 'Stop'
$p = [System.IO.Path]::GetTempFileName()
try {
  $adb = 'C:\ProgramData\P21\platform-tools\adb.exe'
  if ('OP' -eq 'pull') {
    & $adb -P 5038 -s a83d49c2 pull 'REMOTE' $p 1>$null
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $s = [System.IO.File]::OpenRead($p)
    try { $s.CopyTo([Console]::OpenStandardOutput()) } finally { $s.Dispose() }
  } else {
    $s = [System.IO.File]::OpenWrite($p)
    try { [Console]::OpenStandardInput().CopyTo($s) } finally { $s.Dispose() }
    & $adb -P 5038 -s a83d49c2 push $p 'REMOTE' 1>$null
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
  }
} finally { Remove-Item -LiteralPath $p -Force -ErrorAction SilentlyContinue }
'''.replace('OP', op).replace('REMOTE', remote)
print(base64.b64encode(script.encode('utf-16le')).decode())
PY
)
    if [[ $operation == pull ]]; then
        timeout "$THOR_COMMAND_TIMEOUT" ssh pc-principal "powershell -NoProfile -NonInteractive -EncodedCommand $encoded" </dev/null > "$local_file"
    else
        timeout "$THOR_COMMAND_TIMEOUT" ssh pc-principal "powershell -NoProfile -NonInteractive -EncodedCommand $encoded" < "$local_file"
    fi
}
thor_evidence_dir() {
    [[ $# == 1 && -n $1 ]] || { echo 'Dossier de preuves requis.' >&2; return 2; }
    local resolved
    resolved=$(realpath -m -- "$1")
    case "$resolved/" in "$THOR_ROOT/"*) echo 'Refus : preuves dans le dépôt.' >&2; return 2;; esac
    mkdir -p -- "$resolved"
    THOR_EVIDENCE_DIR=$(cd "$resolved" && pwd -P)
    case "$THOR_EVIDENCE_DIR/" in "$THOR_ROOT/"*) echo 'Refus : preuves dans le dépôt.' >&2; return 2;; esac
}
thor_discover_screens() {
    local data parsed
    data=$(thor_adb shell dumpsys SurfaceFlinger --display-id)
    parsed=$(printf '%s\n' "$data" | python3 "$THOR_HELPER" surface)
    read -r THOR_TOP_ID THOR_BOTTOM_ID <<< "$parsed"
}
thor_discover_input() {
    local data
    data=$(thor_adb shell dumpsys display)
    THOR_INPUT_ID=$(printf '%s\n' "$data" | python3 "$THOR_HELPER" input)
}
thor_capture() { thor_adb exec-out screencap -p -d "$1" > "$2"; [[ -s $2 ]]; }
thor_sha() { sha256sum -- "$1" | awk '{print $1}'; }
thor_number() { [[ $1 =~ ^[0-9]+$ ]]; }
