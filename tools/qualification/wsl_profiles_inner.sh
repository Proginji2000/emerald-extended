#!/usr/bin/env bash
# Dans WSL : seule une fixture synthétique est utilisée ; sorties dans un temporaire privé.
set -euo pipefail
umask 077
q=tools/qualification
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for p in fixture_gen profile_gen pkhex_check; do
  echo "== build $p"
  dotnet build "$q/$p/$p.csproj" -c Release --nologo -v q
done
fg=$q/fixture_gen/bin/Release/net10.0/fixture_gen.dll
pg=$q/profile_gen/bin/Release/net10.0/profile_gen.dll
pc=$q/pkhex_check/bin/Release/net10.0/pkhex_check.dll
dotnet "$fg" "$work/base" > "$work/fixture.log"
base=$work/base/valid_empty.sav
for run in a b; do
  mkdir "$work/$run"
  dotnet "$pg" normal "$base" "$work/$run/normal.sav" --seed 1346458451 --manifest "$work/$run/normal.json" > "$work/$run/normal.stdout"
  dotnet "$pg" limites "$base" "$work/$run/limites" --seed 1346458451 --manifest "$work/$run/limites.json" > "$work/$run/limites.stdout"
done
# Les chemins de sortie ne sont pas inclus dans le manifeste : comparaison octet à octet possible.
for f in normal.sav normal.json limites.json; do cmp "$work/a/$f" "$work/b/$f"; done
for f in "$work/a/limites/"*.sav; do cmp "$f" "$work/b/limites/${f##*/}"; done
echo 'Reproductibilité : fichiers et manifestes identiques pour les deux exécutions.'
python3 - "$work" "$pc" <<'PY'
import hashlib, json, pathlib, subprocess, sys
root, checker = pathlib.Path(sys.argv[1]), sys.argv[2]
expected = {
    'normal.sav': ('PASS', 0),
    '01_un_pokemon_ko.sav': ('PASS', 0),
    '02_equipe_et_boites_pleines.sav': ('PASS', 0),
    '03_sac_plein.sav': ('PASS', 0),
    '04_argent_max.sav': ('PASS', 0),
    '05_argent_zero.sav': ('PASS', 0),
    '06_slot_zero_plus_recent.sav': ('PASS', 0),
    '07_compteur_modulo.sav': ('PASS', 0),
    '08_slot_actif_corrompu.sav': ('ERROR', 2),
    '09_checksums_invalides.sav': ('ERROR', 2),
    '10_tronque.sav': ('ERROR', 2),
}
files = [root / 'a' / 'normal.sav', *(root / 'a' / 'limites').glob('*.sav')]
assert {f.name for f in files} == set(expected), 'liste de sorties différente des attentes'
manifest = {}
for name in ('normal.json', 'limites.json'):
    for item in json.loads((root / 'a' / name).read_text())['files']:
        assert item['file'] not in manifest
        manifest[item['file']] = item
assert set(manifest) == set(expected)
failures = 0
for file in sorted(files):
    exp_status, exp_rc = expected[file.name]
    result = subprocess.run(['dotnet', checker, str(file)], capture_output=True, text=True)
    report = {}
    try:
        report = json.loads(result.stdout)
        status = report['status']
    except (ValueError, KeyError):
        status = 'JSON_INVALIDE'
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    entry = manifest[file.name]
    ok = (status == exp_status and result.returncode == exp_rc and entry['expected'] == exp_status and entry['sha256'] == digest)
    if exp_status == 'PASS':
        ok &= bool(entry['pokemon']) and all(p['valid'] for p in entry['pokemon'])
        ok &= len(entry['pokemon']) == report.get('pokemon_count')
        if file.name == 'normal.sav':
            ok &= len(entry['pokemon']) == 6 and all(36 <= p['level'] <= 40 for p in entry['pokemon'])
        if file.name == '01_un_pokemon_ko.sav':
            ok &= len(entry['pokemon']) == 1 and entry['pokemon'][0]['hp_current'] == 0
        if file.name == '02_equipe_et_boites_pleines.sav':
            ok &= len(entry['pokemon']) == 426
    print(f"{'OK' if ok else 'ECHEC'} {file.name}: {status}/{exp_status}, rc={result.returncode}/{exp_rc}, sha256={digest}")
    if not ok:
        failures += 1
        print(result.stdout, result.stderr)
if failures:
    raise SystemExit(1)
print('PROFILES RUN: ALL EXPECTATIONS MET')
PY
