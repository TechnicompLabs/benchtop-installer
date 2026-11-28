#!/bin/bash
# SPDX-License-Identifier: MIT
# Refreshes the copy of the OBS project's public key, which OBS reissues when
# it extends the key's validity. Accepts only the same key (by fingerprint).
# Needs curl and gpg. Prints a commit message line when the file changes,
# nothing otherwise.
set -euo pipefail
cd "$(dirname "$0")"
file=gpg-pubkey-9f72b2da-68977be8.asc
fingerprint=32D5F9BC48EF47BA5F0ACBD954A472D59F72B2DA
url=https://download.opensuse.org/repositories/home:/technicomp:/benchtop/openSUSE_Tumbleweed/repodata/repomd.xml.key

new=$(curl -sSfL -m 60 "$url")
found=$(gpg --show-keys --with-colons <<<"$new" | awk -F: '$1 == "fpr" { print $10; exit }')
if [ "$found" != "$fingerprint" ]; then
    echo "the repository's key is not $fingerprint" >&2
    exit 1
fi
[ "$new" = "$(cat "$file")" ] && exit 0
printf '%s\n' "$new" > "$file"
echo "- agama-products-tcbl: the OBS project's key, reissued"
