#!/usr/bin/env bash
set -euo pipefail
base=$(cd "$(dirname "$0")/.." && pwd -P)
tmp=$(mktemp -d "/tmp/thor-test.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
export THOR_ADB_CMD="$tmp/adb"
cat > "$tmp/adb" <<'FAKE'
#!/usr/bin/env bash
set -euo pipefail
printf '%s\n' "$*" >> "$FAKE_CALLS"
case "$*" in
    'shell dumpsys SurfaceFlinger --display-id')
        printf '%s\n' 'Display 4630946441858561667 (HWC display 0): port=131 pnpId=AAA' 'Display 4630946482288158084 (HWC display 1): port=132 pnpId=BBB';;
    'shell dumpsys display')
        printf '%s\n' 'Logical Display 4:' '  mDisplayId=4' '  mPrimaryDisplayDevice=DisplayDeviceInfo{"Screen-2": uniqueId="local:123"}';;
    'exec-out screencap -p -d '*) printf 'unchanging image';;
    'shell input '*) if [[ ${FAKE_HANG:-0} == 1 ]]; then sleep 5; fi;;
    'shell am force-stop com.cer0.emerald.dev') :;;
    'shell dumpsys package com.cer0.emerald.dev') printf '%s\n' ' versionName=1.0' ' firstInstallTime=2026-01-01 10:00:00' ' lastUpdateTime=2026-01-02 10:00:00' ' codePath=/data/app/~~test/com.cer0.emerald.dev-test';;
    'shell sha256sum /data/app/'*) printf '%064d  /data/app/base.apk\n' 0;;
    'shell ls -l /data/tombstones') printf '%s\n' 'tombstone_00';;
    'shell dumpsys dropbox --print data_app_native_crash') printf '%s\n' 'native crash';;
    'logcat -d -t 2000') printf '%s\n' 'noise' 'com.cer0.emerald.dev crash';;
    'pull /sdcard/Android/data/com.cer0.emerald.dev/files/fr/sdmc/3ds/emerald3ds/emerald3ds.sav '*) cp -- "$FAKE_SAVE" "$3";;
    'push '*'/sdcard/Android/data/com.cer0.emerald.dev/files/fr/sdmc/3ds/emerald3ds/emerald3ds.sav') cp -- "$2" "$FAKE_SAVE"; if [[ ${FAKE_CORRUPT:-0} == 1 ]]; then printf corruption > "$FAKE_SAVE"; fi;;
    *) echo "Unexpected adb call: $*" >&2; exit 1;;
esac
FAKE
chmod +x "$tmp/adb"
export FAKE_CALLS="$tmp/calls"
: > "$FAKE_CALLS"
if THOR_PACKAGE=com.cer0.emerald "$base/thor_shot.sh" "$tmp/evidence" > "$tmp/out" 2>&1; then echo 'FAIL: paquet officiel accepté' >&2; exit 1; fi
[[ ! -s $FAKE_CALLS ]] || { echo 'FAIL: ADB appelé pour le paquet officiel' >&2; exit 1; }
echo 'PASS: refus du paquet officiel avant appel ADB'
# Check discovery, including the logical touchscreen ID.
source "$base/thor_lib.sh"
thor_discover_screens
thor_discover_input
[[ $THOR_TOP_ID == 4630946441858561667 && $THOR_BOTTOM_ID == 4630946482288158084 && $THOR_INPUT_ID == 4 ]]
echo 'PASS: découverte des deux écrans et de l’entrée tactile'
"$base/thor_shot.sh" "$tmp/evidence" > "$tmp/out"
shot=$(find "$tmp/evidence" -name manifest.json -print -quit)
python3 - "$shot" <<'PY'
import hashlib,json,pathlib,sys
p=pathlib.Path(sys.argv[1]); data=json.loads(p.read_text())
assert data['display_capture_ids']['bas'] == '4630946482288158084'
for name, digest in data['sha256'].items():
    assert hashlib.sha256((p.parent/name).read_bytes()).hexdigest() == digest
PY
echo 'PASS: manifeste et empreintes des captures'
if THOR_WAIT_SECONDS=1 THOR_POLL_SECONDS=1 "$base/thor_input.sh" key a > "$tmp/out" 2>&1; then echo 'FAIL: absence de changement acceptée' >&2; exit 1; fi
grep -q 'Délai expiré' "$tmp/out"
echo 'PASS: expiration si l’écran ne change pas'
: > "$FAKE_CALLS"
if THOR_WAIT_SECONDS=1 "$base/thor_input.sh" move up 2 right > "$tmp/out" 2>&1; then echo 'FAIL: déplacement inchangé accepté' >&2; exit 1; fi
[[ $(grep -c '^shell input keyevent 19$' "$FAKE_CALLS") == 3 ]]
echo 'PASS: trois pressions pour un tour et deux cases, puis expiration'
if THOR_WAIT_SECONDS=1 "$base/thor_input.sh" tap 393 1010 > "$tmp/out" 2>&1; then echo 'FAIL: tap inchangé accepté' >&2; exit 1; fi
grep -q '^shell input -d 4 tap 393 1010$' "$FAKE_CALLS"
echo 'PASS: tap sur l’identifiant logique découvert'

export FAKE_SAVE="$tmp/device.sav"
printf 'initial save' > "$FAKE_SAVE"
printf 'replacement save' > "$tmp/new.sav"
"$base/thor_save.sh" push "$tmp/new.sav" "$tmp/evidence" > "$tmp/out"
cmp -s "$tmp/new.sav" "$FAKE_SAVE"
save_dir=$(find "$tmp/evidence" -name avant.sav -printf '%h\n' | head -1)
[[ $(cat "$save_dir/avant.sav") == 'initial save' ]]
(cd "$save_dir" && sha256sum -c SHA256SUMS > /dev/null)
grep -q '^shell am force-stop com.cer0.emerald.dev$' "$FAKE_CALLS"
echo 'PASS: force-stop, sauvegarde préalable, push et vérification des empreintes'
if "$base/thor_shot.sh" "$base/evidence" > "$tmp/out" 2>&1; then echo 'FAIL: preuves dans le dépôt acceptées' >&2; exit 1; fi
echo 'PASS: refus des preuves dans le dépôt'
if printf '%s\n' 'Display 1: port=131' 'Display 2: port=131' 'Display 3: port=132' | python3 "$base/thor_parse.py" surface > /dev/null 2>&1; then echo 'FAIL: écran ambigu accepté' >&2; exit 1; fi
echo 'PASS: refus des identifiants ambigus'

"$base/thor_collect.sh" "$tmp/evidence" > "$tmp/out"
collect_dir=$(find "$tmp/evidence" -name version.json -printf '%h\n' | head -1)
python3 - "$collect_dir/version.json" <<'PYTEST'
import json, sys
data = json.load(open(sys.argv[1]))
assert data['versionName'] == '1.0' and data['lastUpdateTime'] == '2026-01-02 10:00:00'
PYTEST
grep -q 'com.cer0.emerald.dev crash' "$collect_dir/logcat.txt"
if grep -q noise "$collect_dir/logcat.txt"; then echo 'FAIL: logcat non filtré' >&2; exit 1; fi
(cd "$collect_dir" && sha256sum -c SHA256SUMS > /dev/null)
echo 'PASS: collecte et filtrage local des journaux'

if THOR_PACKAGE='' "$base/thor_shot.sh" "$tmp/evidence" > "$tmp/out" 2>&1; then echo 'FAIL: paquet vide accepté' >&2; exit 1; fi
echo 'PASS: refus du paquet vide explicite'
if THOR_COMMAND_TIMEOUT=1 FAKE_HANG=1 "$base/thor_input.sh" key a > "$tmp/out" 2>&1; then echo 'FAIL: appel ADB bloqué accepté' >&2; exit 1; fi
echo 'PASS: délai par commande ADB'
if FAKE_CORRUPT=1 "$base/thor_save.sh" push "$tmp/new.sav" "$tmp/evidence" > "$tmp/out" 2>&1; then echo 'FAIL: sauvegarde corrompue acceptée' >&2; exit 1; fi
grep -q 'empreinte après push différente' "$tmp/out"
echo 'PASS: refus si la sauvegarde relue diffère'
