#!/bin/bash
# Refreshes an add-on's Includes/Libraries/ from its .pkgmeta externals, the
# same versions Common-Core's release workflow vendors at tag time. Each
# external is fetched into a temporary folder and swapped in only when the
# fetch succeeds, so a failed download leaves the old copy in place.
#
# svn ignores HTTPS_PROXY, so the sandbox's proxy (credentials included) is
# handed to it through a config dir. A GitHub external is cloned with no
# template into the temp folder, since the sandbox refuses the .git/hooks and
# .git/config a clone writes inside the add-on folder.
#
# Usage: scripts/refresh-libraries.sh <add-on folder>
set -uo pipefail
cd "${1:?Usage: $0 <add-on folder>}" || exit 1
[ -f .pkgmeta ] || { echo "No .pkgmeta here, so not an add-on root"; exit 1; }
work="$(mktemp -d "${TMPDIR:-/tmp}/libs.XXXXXX")" || exit 1
p=${HTTPS_PROXY:-${https_proxy:-}}; p=${p#*://}; p=${p%%/*}; a=
case $p in *@*) a=${p%@*}; p=${p##*@};; esac
mkdir -p "$work/svn"
{
  echo '[global]'
  [ -n "$p" ] && printf 'http-proxy-host = %s\nhttp-proxy-port = %s\n' "${p%:*}" "${p##*:}"
  [ -n "$a" ] && printf 'http-proxy-username = %s\nhttp-proxy-password = %s\n' "${a%%:*}" "${a#*:}"
} > "$work/svn/servers"
awk '/^externals:/{e=1;next} e&&/^[^ ]/{e=0} e&&/^  [^ ]/{p=$1;sub(/:$/,"",p);if(NF>1)print p"|"$2} e&&/^ +url:/{print p"|"$2}' .pkgmeta | while IFS='|' read -r dest url; do
  rm -rf "$dest.new"; mkdir -p "$(dirname "$dest")"
  case "$url" in
    *curseforge.com*|*wowace.com*) svn export -q --force --non-interactive --config-dir "$work/svn" "$url" "$dest.new" ;;
    *) t="$work/clone"; rm -rf "$t"; git clone -q --depth 1 --template= "$url" "$t" && rm -rf "$t/.git" && mv "$t" "$dest.new" ;;
  esac && rm -rf "$dest" && mv "$dest.new" "$dest" || { rm -rf "$dest.new"; echo "Library not updated: $dest"; }
done
rm -rf "$work"
