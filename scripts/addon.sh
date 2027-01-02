#!/bin/bash
# One entry point for the shell work a session does in an add-on folder, so the
# session's own command stays plain: Claude Code asks the maintainer to approve
# any command with a loop, a variable, $(...) or a heredoc, whatever the
# permission file allows. Run from the add-on folder as:
#
#   ~/Common-Core/scripts/addon.sh <task> [args]
#
# It runs from the clone, never piped from curl: auto mode ignores allow rules for
# "bash -s", but keeps the template's rule for this path. It then runs main's copy
# of itself, so an old clone never matters.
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
#                and Includes/, then Tests/Run.lua when it exists. Also fails on
#                a panel key Options/ registers that ns.OPTIONS_REGISTRY in
#                Data/Data.lua lacks, which errors at login on every client.
#   freshness    Print each Data/*/*.lua file's Last Validated heading.
set -uo pipefail
RAW="https://raw.githubusercontent.com/Gogo1951/Common-Core/main"
GUIDE="$RAW/Add-on%20Guide"
TMP="${TMPDIR:-/tmp}"

if [ -z "${ADDON_SH_LIVE:-}" ] && [ -f "$0" ]; then
  live="$(mktemp "$TMP/addon.XXXXXX")" && curl -fsSL "$RAW/scripts/addon.sh" -o "$live" &&
    ADDON_SH_LIVE=1 exec bash "$live" "$@"
fi

clone() {
  local t
  t="$(mktemp -d "$TMP/common-core.XXXXXX")" || return 1
  git clone -q --depth 1 https://github.com/Gogo1951/Common-Core.git "$t" || return 1
  echo "$t"
}

# The given Lua files on one line, without comments.
lua_code() { cat "$@" | tr -d '\r' | sed 's/--.*$//' | tr '\n' ' '; }

# Names each literal Kit.RegisterPanel("Key") in Options/ whose key isn't in
# ns.OPTIONS_REGISTRY; a key held in a variable can't be checked here.
check_panel_keys() {
  local used known key bad=0
  [ -d Options ] || return 0
  used="$(lua_code Options/*.lua | grep -oE 'Kit\.RegisterPanel\([[:space:]]*"[^"]+"' | sed 's/^[^"]*"//; s/"$//' | sort -u)"
  [ -n "$used" ] || return 0
  known="$(lua_code Data/Data.lua | sed 's/\["\([^"]*\)"\]/ \1/g' |
    grep -oE 'OPTIONS_REGISTRY[[:space:]]*=[[:space:]]*\{[^}]*\}|OPTIONS_REGISTRY\.[A-Za-z0-9_]+[[:space:]]*=' |
    sed 's/OPTIONS_REGISTRY[[:space:]]*=//; s/OPTIONS_REGISTRY\.//' |
    grep -oE '[A-Za-z0-9_]+[[:space:]]*=' | tr -d '= \t')"
  for key in $used; do
    printf '%s\n' "$known" | grep -qxF -- "$key" || {
      echo "Options panel \"$key\" is registered in Options/ but missing from ns.OPTIONS_REGISTRY in Data/Data.lua"
      bad=1
    }
  done
  return $bad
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
    check_panel_keys || rc=1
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
  *)
    echo "Usage: addon.sh permissions|rules|kits|adopt <Kit>|libraries|check [file ...]|freshness"
    exit 1
    ;;
esac
