#!/usr/bin/env bash
# Pilotage ADB de la Thor via pc-principal (canal P21, serveur ADB dédié 5038, série fixée). Dev uniquement.
# Usage: source tools/thor_qa/thor.sh ; adbx shell ... ; wake ; cap NOM [DOSSIER]
ADB='C:\ProgramData\P21\platform-tools\adb.exe -P 5038 -s a83d49c2'
PKG=com.cer0.emerald.dev
FILES=/sdcard/Android/data/$PKG/files
adbx() { ssh pc-principal "$ADB $*" </dev/null 2>&1 | grep -v -E "daemon (not running|started)" | tr -d '\0\r'; }
wake() { adbx shell input keyevent KEYCODE_WAKEUP; adbx shell wm dismiss-keyguard; }
key() { adbx shell input keyevent "$@"; }
# Demande à l'app deux captures (haut RGBA, bas RGB565) et les convertit en PNG.
cap() {
  local name=${1:-shot} out=${2:-/tmp/thor_shots}; mkdir -p "$out"
  local lang; lang=$(adbx exec-out cat $FILES/language.txt | tr -d '[:space:]')
  adbx shell am start -n $PKG/com.cer0.emerald.MainActivity --ez capture true >/dev/null; sleep 1
  ssh pc-principal "$ADB exec-out cat $FILES/$lang/capture_top.rgba" </dev/null > "$out/$name.top.rgba" 2>/dev/null
  ssh pc-principal "$ADB exec-out cat $FILES/$lang/capture_bottom.rgb565cm" </dev/null > "$out/$name.bottom.raw" 2>/dev/null
  python3 -I "$(dirname "${BASH_SOURCE[0]}")/png_from_capture.py" "$out" "$name"
}
