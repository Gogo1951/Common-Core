#!/bin/bash
# One entry point for the shell work a session does in an add-on folder, so the
# session's own command stays plain: Claude Code asks the maintainer to approve
# any command with a loop, a variable, $(...) or a heredoc, whatever the
# permission file allows. Run from the add-on folder as:
#
#   curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/scripts/addon.sh" | bash -s -- <task> [args]
#
# Tasks:
#   permissions  Render the permission template for this folder and compare it
#                with .claude/settings.local.json. Prints "Permissions current",
#                "Permissions need rendering: <file>" (the rendered copy to write
#                there) or "Template not fetched". Never writes .claude/ itself.
#   rules        Refresh CLAUDE.local.md from References/Add-on CLAUDE.md.
#   kits         Copy the shared kits and shared files from main over the add-on's.
#   adopt <Kit>  Copy one kit from main into the add-on for the first time.
#   libraries    Refresh Includes/Libraries/ from .pkgmeta.
#   check [file ...]
#                stylua (line endings ignored), luac -p and luacheck on the given
#                Lua files, or on every changed or new Lua file outside the kits
#                and Includes/, then Tests/Run.lua when it exists.
#   freshness    Print each Data/*/*.lua file's Last Validated heading.
#   same-code [file ...]
#                Prove a comments-only edit left the code unchanged. The first run
#                saves each file's masked bytecode listing (luac5.1 -s, then
#                luac5.1 -l -l -p, line pairs and addresses masked) outside the
#                add-on folder; the next run compares against it, prints each file
#                whose code changed, and clears the saved set. Default files: every
#                Lua file outside the kits and Includes/. Prints nothing when the
#                code is unchanged.
set -uo pipefail
RAW="https://raw.githubusercontent.com/Gogo1951/Common-Core/main"
GUIDE="$RAW/Add-on%20Guide"
TMP="${TMPDIR:-/tmp}"

clone() {
  local t
  t="$(mktemp -d "$TMP/common-core.XXXXXX")" || return 1
  git clone -q --depth 1 https://github.com/Gogo1951/Common-Core.git "$t" || return 1
  echo "$t"
}

task="${1:-}"
[ $# -gt 0 ] && shift
case "$task" in
  permissions)
    t="$(mktemp "$TMP/settings.local.XXXXXX")" || exit 1
    curl -fsSL "$GUIDE/References/Permission%20Template.json" | sed "s|{{ADDON}}|$(basename "$PWD")|g" > "$t" || { echo "Template not fetched"; exit 0; }
    if cmp -s "$t" .claude/settings.local.json; then echo "Permissions current"; else echo "Permissions need rendering: $t"; fi
    ;;
  rules)
    r="$(mktemp "$TMP/rules.XXXXXX")" && curl -fsSL "$GUIDE/References/Add-on%20CLAUDE.md" -o "$r" && mv "$r" CLAUDE.local.md && echo "Rules refreshed" || echo "Rules not refreshed"
    ;;
  kits)
    c="$(clone)" && "$c/scripts/sync-addon-kits.sh" . > /dev/null && "$c/scripts/sync-addon-files.sh" . > /dev/null && echo "Kits refreshed" || echo "Kits not refreshed"
    ;;
  adopt)
    [ $# -gt 0 ] || { echo "Usage: addon.sh adopt <Kit>"; exit 1; }
    c="$(clone)" && "$c/scripts/sync-addon-kits.sh" --adopt "$1" . && echo "$1 adopted" || echo "$1 not adopted"
    ;;
  libraries)
    c="$(clone)" && "$c/scripts/refresh-libraries.sh" . || echo "Libraries not refreshed"
    ;;
  check)
    if [ $# -gt 0 ]; then
      files=("$@")
    else
      files=()
      while IFS= read -r f; do [ -f "$f" ] && files+=("$f"); done < <(
        { git diff --name-only HEAD 2>/dev/null; git ls-files -o --exclude-standard 2>/dev/null; } |
          grep '\.lua$' | grep -v -e '-Kit\.lua$' -e '^Includes/' | sort -u
      )
    fi
    [ ${#files[@]} -gt 0 ] || { echo "No changed Lua files to check"; exit 0; }
    rc=0
    for f in "${files[@]}"; do
      luac -p "$f" || rc=1
      if ! stylua --syntax lua51 --check "$f" > /dev/null 2>&1; then
        tr -d '\r' < "$f" | stylua --syntax lua51 --check - > /dev/null 2>&1 || {
          echo "stylua: $f"
          tr -d '\r' < "$f" | stylua --syntax lua51 --check - | head -30
          rc=1
        }
      fi
    done
    luacheck "${files[@]}" --no-color -q 2>&1 | tail -20
    [ "${PIPESTATUS[0]}" -eq 0 ] || rc=1
    if [ -f Tests/Run.lua ]; then lua5.1 Tests/Run.lua || rc=1; fi
    [ $rc -eq 0 ] && echo "All checks pass (${#files[@]} files)" || echo "Checks failed"
    exit $rc
    ;;
  freshness)
    for f in Data/*/*.lua; do
      [ -f "$f" ] || continue
      grep -H -A1 '^Last Validated' "$f" || echo "$f: no Last Validated heading"
    done
    ;;
  same-code)
    dir="$TMP/same-code.$(basename "$PWD")"
    listing() {
      local b
      b="$(mktemp "$TMP/same-code-luac.XXXXXX")" || return 1
      luac5.1 -s -o "$b" "$1" && luac5.1 -l -l -p "$b" |
        sed -E 's/<\?:[0-9]+,[0-9]+>/<?>/; s/0x[0-9a-f]+/0x/g'
      local rc=$?
      rm -f "$b"
      return $rc
    }
    if [ $# -gt 0 ]; then
      files=("$@")
    else
      files=()
      while IFS= read -r f; do [ -f "$f" ] && files+=("$f"); done < <(
        { git ls-files 2>/dev/null; git ls-files -o --exclude-standard 2>/dev/null; } |
          grep '\.lua$' | grep -v -e '-Kit\.lua$' -e '^Includes/' | sort -u
      )
    fi
    if [ ! -d "$dir" ]; then
      mkdir -p "$dir" || exit 1
      for f in "${files[@]}"; do
        listing "$f" > "$dir/${f//\//%}" || echo "Not compiled: $f"
      done
      exit 0
    fi
    rc=0
    for f in "${files[@]}"; do
      s="$dir/${f//\//%}"
      [ -f "$s" ] || continue
      if ! listing "$f" | cmp -s - "$s"; then echo "Code changed: $f"; rc=1; fi
    done
    rm -rf "$dir"
    exit $rc
    ;;
  *)
    echo "Usage: addon.sh permissions|rules|kits|adopt <Kit>|libraries|check [file ...]|freshness|same-code [file ...]"
    exit 1
    ;;
esac
