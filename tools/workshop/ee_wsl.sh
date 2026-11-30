#!/usr/bin/env bash
# Run an `ee` subcommand in WSL p21-ubuntu (the Linux box that holds the built FR decomp tree).
# Usage: tools/workshop/ee_wsl.sh PACK_DIR 'ee-command-line using $PACK $TREE $REPO $PY' [--with-repo]
#   PACK_DIR   local pack directory (shipped in the tarball, extracted to ~/ee-run/pack)
#   --with-repo also ships android_port/ (needed by `ee build`) to ~/ee-run/repo
# Env in WSL: TREE=~/ee-work/tree (work copy, made from the pristine built tree on first use),
#             PRISTINE=~/projects/emerald-android-dev/build/release-fr (read only), PY = project venv python.
# The pristine tree and the checkout are never modified; the ROM is read there, never copied.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; repo="$(cd "$here/../.." && pwd)"
pack="${1:?pack dir}"; cmd="${2:?ee command}"; shift 2
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/stage"
cp -r "$here" "$tmp/stage/workshop"; rm -rf "$tmp/stage/workshop/tests" "$tmp/stage/workshop/__pycache__"
mkdir -p "$tmp/stage/pack"; cp -r "$pack/." "$tmp/stage/pack/"
if [ "${1:-}" = "--with-repo" ]; then
  mkdir -p "$tmp/stage/repo"; tar -C "$repo" --exclude=build --exclude=__pycache__ -c android_port | tar -x -C "$tmp/stage/repo"
fi
tar -C "$tmp/stage" -c . > "$tmp/ship.tar"
prep='if [ ! -d "$TREE" ]; then $PY -I $EE prepare-tree --src $PRISTINE --dst $TREE; fi'
case "$cmd" in *prepare-tree*) prep=true;; esac
cat > "$tmp/run.sh" <<RUN
set -euo pipefail
export PRISTINE=\$HOME/projects/emerald-android-dev/build/release-fr TREE=\$HOME/ee-work/tree
export PY=\$HOME/projects/emerald-android-dev/build/venv/bin/python
export PACK=\$HOME/ee-run/pack REPO=\$HOME/ee-run/repo EE=\$HOME/ee-run/workshop/ee.py
mkdir -p \$HOME/ee-work
$prep
$cmd
RUN
exec "$repo/tools/p21/wsl_run.sh" "$tmp/run.sh" "$tmp/ship.tar"
