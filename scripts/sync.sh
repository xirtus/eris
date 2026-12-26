#!/usr/bin/env bash
# Brings Eris over from Foreplay, the one place where the code is edited.
#
#   scripts/sync.sh              fetches Foreplay's master and copies from it
#   scripts/sync.sh ../foreplay  copies from the commit a clone of yours is on
#
# Everything under crates/ and scripts/eris_page.sh is replaced. Never edit it
# here: a change belongs in https://github.com/xirtus/Foreplay and arrives by
# itself.
set -euo pipefail
cd "$(dirname "$0")/.."

from="${1:-}"
if [ -z "$from" ]; then
    from="$(mktemp -d)/foreplay"
    git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/xirtus/Foreplay "$from"
fi

# Eris and every crate of Foreplay that it needs, however far down. The shared
# island needs Foreplay's terrain and renderer, so it stays there.
crates=""
next="foreplay-eris"
while [ -n "$next" ]; do
    crates="$crates $next"
    needs=""
    for crate in $next; do
        needs="$needs $(git -C "$from" show "HEAD:crates/$crate/Cargo.toml" | sed -nE '/^foreplay-isla /d;s|.*path = "\.\./([a-z0-9-]+)".*|\1|p')"
    done
    next=""
    for crate in $needs; do
        case " $crates $next " in *" $crate "*) ;; *) next="${next:+$next }$crate" ;; esac
    done
done

# Only what git knows there, so that nothing unfinished slips in.
rm -rf crates
# shellcheck disable=SC2086
git -C "$from" archive HEAD scripts/eris_page.sh Cargo.toml $(printf 'crates/%s ' $crates) | tar -x -f - -C . \
    --transform='s|^Cargo.toml$|.foreplay.toml|'

# So the feature `isla` stays there too.
eris=crates/foreplay-eris
rm $eris/src/living/isla.rs $eris/tests/isla.rs $eris/examples/isla_life.rs
perl -0pi -e '
    s/^foreplay-isla = .*\n//m;
    s/^\[features\]\n(?:#.*\n)*isla = .*\n\n//m;
    s/^\[\[example\]\]\nname = "isla_life"\n(?:.+\n)*\n//m;
' $eris/Cargo.toml
perl -0pi -e 's/#\[cfg\(feature = "isla"\)\]\npub mod isla;\n//' $eris/src/living/mod.rs
sed -i 's#^The shared island (`foreplay-isla`) comes ready#In [Foreplay](https://github.com/xirtus/Foreplay), the shared island (`foreplay-isla`) comes ready#' $eris/README.md
if grep -rnE 'foreplay-isla|feature = "isla"|isla_life' $eris --include='*.toml' --include='*.rs'; then
    echo "The island changed in Foreplay: teach scripts/sync.sh to leave the lines above out." >&2
    exit 1
fi

# Links to papers that live only in Foreplay lead there.
find crates -name '*.md' -exec sed -i -E \
    's#\]\((\.\./)+docs/#](https://github.com/xirtus/Foreplay/blob/master/docs/#g' {} +

# The workspace, with the versions Foreplay uses.
{
    echo "# Written by scripts/sync.sh."
    echo "[workspace]"
    echo 'resolver = "3"'
    echo 'members = ["crates/*"]'
    echo
    sed -n '/^\[workspace.package\]/,/^$/p' .foreplay.toml
    echo "[workspace.dependencies]"
    cat crates/*/Cargo.toml | sed -nE 's/^([A-Za-z0-9_-]+) *= *\{.*workspace *= *true.*/\1/p' | sort -u |
        while read -r name; do grep -E "^$name = " .foreplay.toml; done
    echo
    sed -n '/^\[workspace.lints.rust\]/,/^$/p;/^\[workspace.lints.clippy\]/,/^$/p' .foreplay.toml
} > Cargo.toml
rm .foreplay.toml
git -C "$from" rev-parse HEAD > .foreplay-commit
cargo update --workspace --quiet
echo "Foreplay $(cut -c1-10 .foreplay-commit)"
