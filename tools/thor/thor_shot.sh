#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/thor_lib.sh"
[[ $# == 1 ]] || { echo "Usage : $0 DOSSIER_PREUVES" >&2; exit 2; }
thor_evidence_dir "$1"
thor_discover_screens
out=$(mktemp -d "$THOR_EVIDENCE_DIR/shot-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")
thor_capture "$THOR_TOP_ID" "$out/haut.png"
thor_capture "$THOR_BOTTOM_ID" "$out/bas.png"
(cd "$out" && sha256sum haut.png bas.png > SHA256SUMS)
python3 - "$out" "$THOR_TOP_ID" "$THOR_BOTTOM_ID" <<'PY'
import datetime, hashlib, json, pathlib, sys
out = pathlib.Path(sys.argv[1])
files = {name: hashlib.sha256((out / name).read_bytes()).hexdigest() for name in ('haut.png', 'bas.png')}
manifest = {'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'display_capture_ids': {'haut': sys.argv[2], 'bas': sys.argv[3]}, 'sha256': files}
(out / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
PY
printf 'Captures : %s\n' "$out"
