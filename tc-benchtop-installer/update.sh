#!/bin/bash
# SPDX-License-Identifier: MIT
# Writes the package list of tc-benchtop-installer.productcompose: every
# package that the product's patterns install, as zypper resolves them, without
# recommended packages, from the repositories that OBS builds the medium from.
# Needs zypper and root; the workflow runs it in a Tumbleweed container.
# Prints a commit message line when the list changes, nothing otherwise.
set -euo pipefail
cd "$(dirname "$0")"
file=tc-benchtop-installer.productcompose
# the patterns of agama-products-tcbl/tcbl.yaml
patterns=(tc-benchtop_base selinux tc-benchtop_admin tc-benchtop_languages)

root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
z() { zypper --root "$root" --non-interactive --gpg-auto-import-keys "$@"; }
{
    z addrepo --priority 90 \
        https://download.opensuse.org/repositories/home:/technicomp:/benchtop/openSUSE_Tumbleweed/ tcbl
    z addrepo https://download.opensuse.org/tumbleweed/repo/oss/ oss
    z refresh
} >&2

new=$(z --xmlout install --type pattern --no-recommends --auto-agree-with-licenses --dry-run "${patterns[@]}" |
    sed -n '/<to-install>/,/<\/to-install>/s/^<solvable type="package" name="\([^"]*\)".*/  - \1/p' |
    LC_ALL=C sort -u)
if [ -z "$new" ]; then
    echo "zypper resolved no packages" >&2
    exit 1
fi

head=$(sed '/^  packages:$/q' "$file")
old=$(sed '1,/^  packages:$/d' "$file")
[ "$new" = "$old" ] && exit 0
printf '%s\n%s\n' "$head" "$new" > "$file"
echo "- tc-benchtop-installer: package list ($(wc -l <<<"$new") packages)"
