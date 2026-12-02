#!/usr/bin/env bash
# Non-régression ee-pack/1 sur l'arbre réel : applique le même pack avec l'ancien et le nouvel atelier
# sur deux sous-copies identiques de TREE (fichiers lus/écrits par `ee apply`) et compare tout.
# Usage : regress_aube.sh TREE OLD_EE_PY NEW_EE_PY PACK_DIR [PYTHON]   (n'écrit que sous TREE/.ee/regress)
set -euo pipefail
tree="$1"; old="$2"; new="$3"; pack="$4"; py="${5:-python3}"
r="$tree/.ee/regress"; rm -rf "$r"; mkdir -p "$r/base"
cd "$tree"
tar -c --exclude='data/maps/*/events.inc' charmap.txt src/fonts.c src/menu.c include data/maps data/layouts/layouts.json \
  data/layouts/layouts.inc data/layouts/layouts_table.inc data/layouts/Route101 data/event_scripts.s \
  src/data/trainer_parties.h src/data/trainers.h src/data/wild_encounters.json src/data/wild_encounters.json.txt \
  src/data/wild_encounters.h tools/mapjson/mapjson tools/jsonproc/jsonproc .ee-workcopy $(ls -d data/layouts/Ee* .ee/*.json 2>/dev/null) \
  | tar -x -C "$r/base"
tar -c data/maps/*/events.inc | tar -x -C "$r/base"
cp -a "$r/base" "$r/old"; cp -a "$r/base" "$r/new"
"$py" -I "$old" apply "$pack" --tree "$r/old" | tail -2
"$py" -I "$new" apply "$pack" --tree "$r/new" | tail -2
if diff -r "$r/old" "$r/new"; then echo "PASS : sorties identiques (ancien / nouvel atelier)"; rc=0; else echo "FAIL : sorties différentes"; rc=1; fi
rm -rf "$r"; exit $rc
