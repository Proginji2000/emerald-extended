#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/thor_lib.sh"
usage() { echo "Usage : $0 key {up|down|left|right|a|b|start} | tap X Y | move {up|down|left|right} N {up|down|left|right}" >&2; exit 2; }
keycode() { case "$1" in up) echo 19;; down) echo 20;; left) echo 21;; right) echo 22;; a) echo 96;; b) echo 97;; start) echo 108;; *) return 1;; esac; }
direction() { [[ $1 == up || $1 == down || $1 == left || $1 == right ]]; }
wait_seconds=${THOR_WAIT_SECONDS:-8}
interval=${THOR_POLL_SECONDS:-1}
thor_number "$wait_seconds" && [[ ${#wait_seconds} -le 2 ]] && (( 10#$wait_seconds >= 1 && 10#$wait_seconds <= 60 )) || { echo 'THOR_WAIT_SECONDS doit être entre 1 et 60.' >&2; exit 2; }
thor_number "$interval" && [[ ${#interval} -le 2 ]] && (( 10#$interval >= 1 && 10#$interval <= 10 )) || { echo 'THOR_POLL_SECONDS doit être entre 1 et 10.' >&2; exit 2; }
wait_seconds=$((10#$wait_seconds))
interval=$((10#$interval))
[[ $# -ge 1 ]] || usage
mode=$1; shift
case "$mode" in
    key) [[ $# == 1 ]] || usage; code=$(keycode "$1") || usage;;
    tap) [[ $# == 2 ]] || usage; thor_number "$1" && thor_number "$2" && [[ ${#1} -le 4 && ${#2} -le 4 ]] || usage; (( 10#$1 < 1240 && 10#$2 < 1080 )) || usage; x=$((10#$1)); y=$((10#$2));;
    move) [[ $# == 3 ]] || usage; direction "$1" && direction "$3" && thor_number "$2" && [[ ${#2} -le 3 ]] || usage; count=$((10#$2)); (( count >= 1 && count <= 100 )) || usage; code=$(keycode "$1"); facing=$3; target=$1;;
    *) usage;;
esac
thor_discover_screens
if [[ $mode == tap ]]; then thor_discover_input; display=$THOR_BOTTOM_ID; else display=$THOR_TOP_ID; fi
tmp=$(mktemp -d "/tmp/thor-input.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
thor_capture "$display" "$tmp/before.png"
case "$mode" in
    key) thor_adb shell input keyevent "$code";;
    tap) thor_adb shell input -d "$THOR_INPUT_ID" tap "$x" "$y";;
    move)
        presses=$count
        [[ $target == "$facing" ]] || presses=$((presses + 1))
        for ((i=0; i<presses; i++)); do
            thor_adb shell input keyevent "$code"
            if (( i + 1 < presses )); then sleep 1; fi
        done;;
esac
# The observation window is bounded; each ADB command has its own timeout.
deadline=$((SECONDS + wait_seconds))
while (( SECONDS < deadline )); do
    thor_capture "$display" "$tmp/after.png"
    if ! cmp -s "$tmp/before.png" "$tmp/after.png"; then
        echo 'Écran modifié ; le déplacement ou l’action reste à confirmer visuellement.'
        exit 0
    fi
    remaining=$((deadline - SECONDS))
    (( remaining > 0 )) || break
    if (( remaining < interval )); then sleep "$remaining"; else sleep "$interval"; fi
done
echo 'Délai expiré : aucune différence de capture.' >&2
exit 1
