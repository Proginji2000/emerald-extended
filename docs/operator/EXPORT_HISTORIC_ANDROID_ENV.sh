#!/usr/bin/env bash
# À exécuter par Quentin dans SA distribution WSL « Ubuntu » (utilisateur quentin).
# Dépose, pour p21-exec, les seules ressources nécessaires au build Android FR.
# Rien n'est envoyé sur GitHub. Aucune ressource d'origine n'est modifiée ni supprimée.
set -euo pipefail
FR_SHA1=ca666651374d89ca439007bed54d839eb7bd14d0
# Dossier du profil de Quentin (C:\Users\Quentin\P21Export\emerald) : lecture accordée au seul compte p21-exec,
# comme operator/Export-RustifiedWindows.ps1. C:\P21Workspace\import n'est pas inscriptible par un compte non administrateur.
WINPROFILE="$(wslpath "$(cmd.exe /c 'echo %USERPROFILE%' 2>/dev/null | tr -d '\r')")"
OUT="$WINPROFILE/P21Export/emerald"
REPO="$HOME/emerald-android-dev"
mkdir -p "$OUT"
ROM=""
for f in "$HOME"/gba_roms/*.gba; do
  [ "$(sha1sum "$f" | cut -d' ' -f1)" = "$FR_SHA1" ] && { ROM="$f"; break; }
done
[ -n "$ROM" ] || { echo "ROM FR (SHA-1 $FR_SHA1) introuvable"; exit 1; }
cp -n "$ROM" "$OUT/emerald-fr.gba"
# Même clé de signature que l'APK 0.5.0.3 installé : sans elle, pas de mise à jour sur place.
cp -n "$HOME/.android/debug.keystore" "$OUT/debug.keystore"
cp -n "$REPO/build/android-dev/emerald-android-dev.apk" "$OUT/emerald-android-dev-0.5.0.3.apk"
git -C "$REPO" bundle create "$OUT/emerald-android-dev-historic.bundle" --all
git -C "$REPO" status --short > "$OUT/historic-git-status.txt"
git -C "$REPO" rev-parse HEAD > "$OUT/historic-head.txt"
( cd "$OUT" && sha256sum emerald-fr.gba debug.keystore emerald-android-dev-0.5.0.3.apk emerald-android-dev-historic.bundle historic-head.txt historic-git-status.txt > SHA256SUMS.txt )
icacls.exe "$(wslpath -w "$OUT")" /grant 'p21-exec:(OI)(CI)R' >/dev/null && echo "lecture accordée à p21-exec (révocation : icacls <dossier> /remove p21-exec)"
echo "OK : $OUT"; cat "$OUT/SHA256SUMS.txt"
echo "Quand p21-exec a importé les fichiers : supprimez $OUT (ROM et clé privées)."
