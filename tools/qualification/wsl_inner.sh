#!/usr/bin/env bash
# Exécuté DANS WSL (cwd = ~/ee-run, archive du dépôt extraite) par run_qualification.sh via tools/p21/wsl_run.sh.
# Construit fixture_gen et pkhex_check, génère les fixtures synthétiques, lance pkhex_check, compare aux attentes.
set -uo pipefail
Q=tools/qualification
W=$(mktemp -d)
echo "== versions"; dotnet --version; uname -sr
echo "PKHeX.Core resolu : $(ls ~/.nuget/packages/pkhex.core/)"
sha256sum ~/.nuget/packages/pkhex.core/*/pkhex.core.*.nupkg 2>/dev/null | sed 's#  .*/#  #'
for p in fixture_gen pkhex_check; do
  echo "== build $p"; dotnet build "$Q/$p/$p.csproj" -c Release --nologo -v q 2>&1 | tail -3 || exit 3
done
FG=$Q/fixture_gen/bin/Release/net10.0/fixture_gen.dll
PC=$Q/pkhex_check/bin/Release/net10.0/pkhex_check.dll
echo "== fixture_gen"; dotnet "$FG" "$W"; gen=$?; echo "fixture_gen rc=$gen"
fails=0; [ $gen -ne 0 ] && fails=$((fails+1))
printf '%s\n' "== pkhex_check (fichier | statut attendu/obtenu | rc attendu/obtenu | extrait)"
check() { # fichier statut rc motif_erreur
  local f=$1 st=$2 rc=$3 pat=${4:-}
  local out; out=$(dotnet "$PC" "$W/$f" 2>&1); local got=$?
  local gst; gst=$(printf '%s\n' "$out" | sed -n 's/^  "status": "\(.*\)",\?$/\1/p' | head -1)
  local err; err=$(printf '%s\n' "$out" | sed -n 's/^  "error": "\(.*\)"\(,\)\?$/\1/p' | head -1)
  local n; n=$(printf '%s\n' "$out" | sed -n 's/^  "pokemon_count": \([0-9]*\).*/\1/p' | head -1)
  local ok=OK
  [ "$gst" = "$st" ] && [ "$got" = "$rc" ] || ok=MISMATCH
  if [ -n "$pat" ] && ! printf '%s' "$err" | grep -q -- "$pat"; then ok=MISMATCH; fi
  [ "$ok" = OK ] || fails=$((fails+1))
  printf '%-9s %-30s %s/%s  rc %s/%s  pokemon=%s %s\n' "$ok" "$f" "$st" "${gst:-?}" "$rc" "$got" "${n:-?}" "$err"
  [ "${VERBOSE:-0}" = 1 ] && printf '%s\n' "$out"
}
check valid_empty.sav               PASS_STRUCTURE_ONLY 0
check valid_empty_slot0_newest.sav  PASS_STRUCTURE_ONLY 0
check valid_starter.sav             PASS 0
[ -f "$W/valid_wild.sav" ] && check valid_wild.sav PASS 0
check invalid_forged.sav            FAIL 1
check neg_truncated.sav             ERROR 2 "Taille attendue"
check neg_checksum_active_slot.sav  ERROR 2 "Désaccord de slot"
check neg_checksum_both_slots.sav   ERROR 2 "Aucun slot complet"
check neg_equal_counters.sav        ERROR 2 "ambigus"
check absent.sav                    ERROR 2 "absent.sav"
echo "== sortie JSON complete (starter, forge)"
for f in valid_starter.sav invalid_forged.sav; do dotnet "$PC" "$W/$f" | grep -v '^          ' | grep -E '"(status|active_slot|pkhex_active_slot|detected_type|pokemon_count|species|valid|details|error)"' ; done
echo "== sha256 des fixtures (generees a la demande, non versionnees)"; (cd "$W" && sha256sum *.sav)
rm -rf "$W"
[ $fails -eq 0 ] && echo "QUALIFICATION RUN: ALL EXPECTATIONS MET" || echo "QUALIFICATION RUN: $fails MISMATCH(ES)"
exit $((fails>0))
