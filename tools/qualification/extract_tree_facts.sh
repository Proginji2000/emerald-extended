#!/usr/bin/env bash
# Extrait en lecture seule les faits d'obtention de l'arbre pokeemerald (WSL p21-ubuntu, via tools/p21/wsl_run.sh) :
# l'arbre construit (patches appliques) et son HEAD vanilla (git archive vers un dossier temporaire WSL, supprime ensuite).
# Usage : extract_tree_facts.sh DOSSIER_SORTIE   -> DOSSIER_SORTIE/vanilla.json et tree.json (non versionnes, contiennent seulement des faits cites)
# Puis  : python3 tools/qualification/fill_species_matrix.py DOSSIER/vanilla.json DOSSIER/tree.json tools/qualification/species_matrix.csv
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd); out=${1:?dossier de sortie}; mkdir -p "$out"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cp "$root/tools/qualification/extract_tree_facts.py" "$tmp/extract.py"; tar c -C "$tmp" -f "$tmp/x.tar" extract.py
cat > "$tmp/run.sh" <<'IN'
T=~/projects/emerald-android-dev/build/release-fr
rm -rf ~/ee-vanilla-tmp; mkdir -p ~/ee-vanilla-tmp
git -C "$T" archive HEAD data src asm | tar -x -C ~/ee-vanilla-tmp
echo "###HEAD $(git -C "$T" rev-parse HEAD)"
echo "###VANILLA"; python3 ~/ee-run/extract.py ~/ee-vanilla-tmp
echo "###TREE"; python3 ~/ee-run/extract.py "$T"
echo "###END"; rm -rf ~/ee-vanilla-tmp
IN
"$root/tools/p21/wsl_run.sh" "$tmp/run.sh" "$tmp/x.tar" > "$tmp/all.txt"
python3 - "$tmp/all.txt" "$out" <<'PY'
import sys, json
t = open(sys.argv[1], encoding='utf-8').read()
print(t.split('###VANILLA')[0].strip())
v = t.split('###VANILLA\n')[1].split('\n###TREE')[0]; tr = t.split('###TREE\n')[1].split('\n###END')[0]
json.dump(json.loads(v), open(sys.argv[2] + '/vanilla.json', 'w')); json.dump(json.loads(tr), open(sys.argv[2] + '/tree.json', 'w'))
PY
