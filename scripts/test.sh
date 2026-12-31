#!/usr/bin/env bash
# Runs every test of Eris and of the toolkit under it.
#
# Some tests put a limit on how long something may take, down to millionths of a
# second, and a shared machine misses one now and then. So whatever fails runs
# again by itself, one test at a time, up to three times. Eris is deterministic:
# a test that finds a real mistake fails each time, and then so does this script.
set -euo pipefail
cd "$(dirname "$0")/.."

tests=(cargo test --release --locked --no-fail-fast -p foreplay-eris -p foreplay-ai)
log="$(mktemp)"
if "${tests[@]}" 2>&1 | tee "$log"; then
    exit 0
fi
mapfile -t failed < <(sed -nE 's/^test (.*) \.\.\. FAILED$/\1/p' "$log" | sort -u)
if [ "${#failed[@]}" = 0 ]; then
    echo "It did not get as far as a failing test." >&2
    exit 1
fi
for try in 1 2 3; do
    echo "Again, one at a time (try $try of 3):"
    printf '  %s\n' "${failed[@]}"
    if "${tests[@]}" -- --exact --test-threads=1 "${failed[@]}" > "$log" 2>&1 &&
        [ "$(grep -cE '^test .* \.\.\. ok$' "$log")" -ge "${#failed[@]}" ]; then
        echo "All passed."
        exit 0
    fi
    grep -E 'panicked at|FAILED$' -A1 "$log" || true
done
exit 1
