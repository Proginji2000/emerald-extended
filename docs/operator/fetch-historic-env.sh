#!/usr/bin/env bash
# Coordinateur, VM9501. Récupère l'export de Quentin (lecture accordée à p21-exec) et l'installe dans p21-ubuntu.
# Ne remplace jamais un fichier existant ; vérifie les SHA-256 ; supprime la copie intermédiaire. Rien ne va sur GitHub.
set -euo pipefail
SRC=${EE_EXPORT_DIR:?dossier d'export Windows de l'opérateur, ex. EE_EXPORT_DIR='C:\\Users\\<compte>\\P21Export\\emerald'}
t=$(mktemp); trap 'rm -f "$t"; ssh pc-principal "rmdir /s /q C:\\P21Workspace\\emerald-private & del C:\\P21Workspace\\fetch-env.ps1 C:\\P21Workspace\\place-env.sh" </dev/null >/dev/null 2>&1 || true' EXIT
cat > "$t" <<'PS'
param([string]$s)
$ErrorActionPreference = 'Stop'; $d = 'C:\P21Workspace\emerald-private'
New-Item -ItemType Directory -Force $d | Out-Null
Copy-Item "$s\*" $d
Push-Location $d
foreach ($l in Get-Content SHA256SUMS.txt) { $h, $n = $l -split '\s+\*?', 2; if ((Get-FileHash $n -Algorithm SHA256).Hash.ToLower() -ne $h) { throw "SHA-256 different: $n" } }
Pop-Location; 'COPIE ET SHA-256 OK'
PS
cat > "$t.sh" <<'SH'
set -euo pipefail
S=/mnt/c/P21Workspace/emerald-private
mkdir -p ~/gba_roms ~/.android ~/archive
[ -e ~/gba_roms/emerald-fr.gba ] || install -m600 $S/emerald-fr.gba ~/gba_roms/emerald-fr.gba
if [ -e ~/.android/debug.keystore ]; then mv ~/.android/debug.keystore ~/.android/debug.keystore.temp-p21; fi
install -m600 $S/debug.keystore ~/.android/debug.keystore
install -m644 $S/emerald-android-dev-0.5.0.3.apk ~/archive/
cp -n $S/emerald-android-dev-historic.bundle $S/historic-head.txt ~/archive/
sha1sum ~/gba_roms/emerald-fr.gba | cut -c1-40
SH
scp -q "$t" pc-principal:C:/P21Workspace/fetch-env.ps1 </dev/null
scp -q "$t.sh" pc-principal:C:/P21Workspace/place-env.sh </dev/null; rm -f "$t.sh"
ssh pc-principal "powershell -NoProfile -ExecutionPolicy Bypass -File C:\\P21Workspace\\fetch-env.ps1 -s \"$SRC\"" </dev/null
ssh pc-principal 'wsl.exe -d p21-ubuntu --cd ~ -- bash -c "tr -d \"\\r\" < /mnt/c/P21Workspace/place-env.sh | bash"' </dev/null | tr -d '\0'
echo "SHA-1 ROM attendu : ca666651374d89ca439007bed54d839eb7bd14d0 ; suite : preflight_fr.sh --roms ~/gba_roms --build"
