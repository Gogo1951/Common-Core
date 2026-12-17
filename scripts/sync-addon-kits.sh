#!/bin/bash
# Copies Common-Core's shared kits (addon-kits/<Kit>/) into one or more add-on
# clones, overwriting what is there. Commit the result in each add-on.
#
# A kit's folder mirrors the add-on's own paths (addon-kits/Options-Kit/Options/
# Options-Kit.lua lands at Options/Options-Kit.lua). An add-on has adopted a kit
# once any of the kit's Lua files exists in it (art alone doesn't count: Play It
# Forward borrows Menu-Kit's plate without the kit); a plain run refreshes every
# kit each add-on has adopted and leaves the rest alone. --adopt <Kit> copies
# that kit in for the first time (then add its file to the TOC, as the kit's
# spec says).
#
# A kit may live in its owning add-on's repo instead of addon-kits/: each
# EXTERNAL_KITS entry names the kit and the repo whose main holds it at
# <Kit>/. The script clones that repo's main and reads the kit from there.
#
# Usage: scripts/sync-addon-kits.sh [--adopt Menu-Kit] ../Magic-Eraser ../GogoLoot ...
set -euo pipefail
KITS="$(cd "$(dirname "$0")/../addon-kits" && pwd)"
EXTERNAL_KITS=(
  "Buff-Duty-Kit=https://github.com/Gogo1951/Good-to-Go.git"
)
adopt=""
if [ "${1:-}" = "--adopt" ]; then
  adopt="${2:?--adopt needs a kit name}"
  shift 2
fi
[ $# -gt 0 ] || { echo "Usage: $0 [--adopt <Kit>] <add-on folder> [...]"; exit 1; }
kit_dirs=("$KITS"/*/)
tmp="$(mktemp -d "${TMPDIR:-/tmp}/kits.XXXXXX")" || exit 1
trap 'rm -rf "$tmp"' EXIT
for entry in "${EXTERNAL_KITS[@]}"; do
  name="${entry%%=*}"
  git clone --quiet --depth 1 "${entry#*=}" "$tmp/$name"
  if [ -d "$tmp/$name/$name" ]; then
    kit_dirs+=("$tmp/$name/$name/")
  else
    echo "Note: ${entry#*=} has no $name/ on main yet"
  fi
done
if [ -n "$adopt" ]; then
  found=""
  for kit in "${kit_dirs[@]}"; do [ "$(basename "$kit")" = "$adopt" ] && found=1; done
  [ -n "$found" ] || { echo "No kit named $adopt"; exit 1; }
fi
for target in "$@"; do
  [ -f "$target/.pkgmeta" ] || { echo "Skipping $target: no .pkgmeta, so not an add-on root"; continue; }
  for kit in "${kit_dirs[@]}"; do
    kit="${kit%/}"
    name="$(basename "$kit")"
    files="$(cd "$kit" && find . -type f | sed 's|^\./||')"
    adopted=""
    while IFS= read -r file; do
      case "$file" in *.lua) [ -f "$target/$file" ] && adopted=1 ;; esac
    done <<< "$files"
    [ -n "$adopted" ] || [ "$name" = "$adopt" ] || continue
    while IFS= read -r file; do
      mkdir -p "$target/$(dirname "$file")"
      cp "$kit/$file" "$target/$file"
    done <<< "$files"
    echo "== $target: $name"
  done
  git -C "$target" status --short 2>/dev/null || true # Not yet a clone on a first Session Prep
done
