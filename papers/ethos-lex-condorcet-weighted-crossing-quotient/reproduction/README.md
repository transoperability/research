# Deletion identities and pair covers for the weighted crossing quotient (1.0.1)

Python 3.9 or later, a C++17 compiler, and `sha256sum` (or `shasum -a 256`) are sufficient for the numerical checks.
Run the following commands from the archive root.

## Replay

**Root checksums**

~~~sh
sha256sum -c SHA256SUMS
~~~

**Nine-alternative alternating domain and clique-slack lower bound**

~~~sh
python3 -I -S -B verification/verify_nine.py
python3 -I -S -B verification/verify_nine_slack.py
python3 -I -S -B -O verification/verify_nine_slack.py
~~~

**Deletion identities**

~~~sh
python3 -I -S -B verification/weighted-quotient/verify_v14_weighted_quotient.py
~~~

**Five-alternative census**

~~~sh
cd verification/weighted-quotient && d=$(mktemp -d) && trap "rm -rf "$d"" EXIT && g++ -O2 -std=c++17 -o "$d/check" check_n5_r2_overlap.cpp && "$d/check" > "$d/result" && diff -u check_n5_r2_overlap_run.txt "$d/result" && cat "$d/result"
~~~

**Component bounds**

~~~sh
python3 -I -S -B verification/component-bounds/verify_v14_never_middle_components.py
~~~

**Lean check (preserved verbatim from Version 1.0.0; not re-executed in Version 1.0.1)**

From a Mathlib project matching Lean 4.35.0, run:

~~~sh
lake env lean /path/to/archive/verification/DeletionSlack.lean
~~~

The general comparison-block and clique-slack proofs appear in the paper.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25394375
