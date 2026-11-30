#!/usr/bin/env bash
# Exécute un script bash dans la distribution WSL p21-ubuntu (utilisateur p21dev) du PC principal, via le canal SSH P21.
# Usage : wsl_run.sh SCRIPT.sh [ARCHIVE.tar]   (l'archive est extraite dans ~/ee-run avant l'exécution)
# Limites : travaille sous ~ de p21dev seulement ; aucun accès à la Thor, aucun GitHub, aucune ROM publiée.
set -euo pipefail
script=${1:?script} ; tarball=${2:-}
id=$$-$RANDOM
scp -q "$script" "pc-principal:C:/P21Workspace/wr-$id.sh" </dev/null
[ -n "$tarball" ] && scp -q "$tarball" "pc-principal:C:/P21Workspace/wr-$id.tar" </dev/null
pre=""; [ -n "$tarball" ] && pre='rm -rf ~/ee-run; mkdir -p ~/ee-run; tar x -f /mnt/c/P21Workspace/wr-'$id'.tar -C ~/ee-run; cd ~/ee-run; '
ssh pc-principal "wsl.exe -d p21-ubuntu --cd ~ -- bash -c \"export DOTNET_ROOT=\$HOME/.dotnet PATH=\$HOME/.dotnet:\$PATH DOTNET_NOLOGO=1; $pre tr -d '\\\\r' < /mnt/c/P21Workspace/wr-$id.sh | bash\"" </dev/null 2>&1 | tr -d '\0'
rc=${PIPESTATUS[0]}
ssh pc-principal "del C:\\P21Workspace\\wr-$id.sh C:\\P21Workspace\\wr-$id.tar" </dev/null >/dev/null 2>&1 || true
exit $rc
