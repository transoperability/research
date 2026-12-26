#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp="$(mktemp -d /tmp/quandle-verification.XXXXXX)"
trap 'rm -r "$tmp"' EXIT HUP INT TERM
py="$(command -v python3)"
cxx="$(command -v c++)"

"$cxx" -std=c++17 -O2 -Wall -Wextra -Werror verification/psl34.cpp -o "$tmp/psl34"
"$tmp/psl34" > "$tmp/psl34_action.json"
cmp "$tmp/psl34_action.json" data/psl34_action.json
for name in psl34 d4_2 twisted_e6_2; do
    "$py" -I -B verification/regular_set.py "data/$name"_action.json > "$tmp/$name"_result.json
    cmp "$tmp/$name"_result.json "data/$name"_result.json
done
"$py" -I -B verification/verify_examples.py
"$py" -I -B verification/verify_type_a_arithmetic.py
"$py" -I -B verification/verify_frontier.py
"$py" -I -B verification/verify_type_a_and_d4_extended.py
"$py" -I -B verification/verify_orthogonal_and_d4_20261206.py
