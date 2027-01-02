#!/bin/bash
# Writes the permission template into .claude/settings.local.json in every
# installed add-on folder that is a git checkout or already has a .claude folder,
# in every game client. Given an add-on folder name, writes only the current
# folder's file, for that name (a new add-on whose folder doesn't exist yet).
# The maintainer runs it in Terminal; a session never does.
set -euo pipefail
ADDONS="${WOW_DIR:-/Applications/World of Warcraft}"
URL="https://raw.githubusercontent.com/Gogo1951/Common-Core/main/Add-on%20Guide/References/Permission%20Template.json"
template="$(curl -fsSL "$URL")"
write() { # <folder> <add-on name>
  mkdir -p "$1/.claude"
  printf '%s\n' "$template" | sed "s|{{ADDON}}|$2|g" > "$1/.claude/settings.local.json"
}
if [ $# -gt 0 ]; then
  write . "$1"
  echo "Permissions written here for $1"
  exit 0
fi
count=0
for d in "$ADDONS"/*/Interface/AddOns/*/; do
  [ -e "$d.git" ] || [ -d "$d.claude" ] || continue
  write "${d%/}" "$(basename "$d")"
  count=$((count + 1))
done
echo "Permissions written in $count add-on folders"
