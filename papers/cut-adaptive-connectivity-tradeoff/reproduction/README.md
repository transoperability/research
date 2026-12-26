# A Cut-Adaptive Tradeoff Point for Fault-Tolerant Connectivity Sketches

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Web: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the short research note (`1.0.1`).
- `paper/main.tex` — LaTeX source (`1.0.1`).
- `paper/fig_frontier.pdf` — vector comparison plot of exponent frontiers.
- `verification/verify_kps_connectivity.py` — dual-mode exact integer verifier (60/60 checks; Suites 1–2 cover this note's arithmetic, Suites 3–6 cover excluded streaming/distance claims).
- `verification/verify_kps_connectivity.c` — ISO C99 mirror of the verifier (60/60 checks).
- `verification/check_independent_kps.py` — independent exact arithmetic checker (17/17 checks, updated for the x2 normalization, `16 sqrt(na) + 64n` square completion, `f`-cut step, and mask-size tail threshold `m >= 25`).
- `lean/KpsConnectivity.lean` — 15 integer/natural-number arithmetic identities (unchanged from v1.0.0; tautological `thm09` already removed).

## Replay

Run from this directory:

- Dual-mode Python verifier (`-I -B` and `-I -B -O` yield identical output):
  `python3 -I -B verification/verify_kps_connectivity.py`
  `python3 -I -B -O verification/verify_kps_connectivity.py`
  Expected output:
  `KPS_2611_06626_FAULT_STREAM_DIST_VERIFIER`
  `CHECKS_PASSED=60/60`
  `FNV1A_64=6d6200678b1278e5`
  `STATUS=PASS_ALL`
- Negative controls (`--negative 1`, `2`, `3`): each reports `CHECKS_PASSED=59/60`, `STATUS=FAIL`, exit code `1`.
- C99 verifier:
  `cc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_kps_connectivity.c -o /tmp/verify_kps_c && /tmp/verify_kps_c`
- Independent exact checker (dual-mode):
  `python3 -I -B verification/check_independent_kps.py`
  `python3 -I -B -O verification/check_independent_kps.py`
  Expected final line: `RESULT PASS 0 failed`
- Lean 4 kernel check (requires Lean 4.35.0; **not re-executed** in the build environment because `lean` is absent):
  `$HOME/.elan/bin/lean lean/KpsConnectivity.lean`

Scope note: Machine checks cover arithmetic, constants, the algebraic `f`-cut step, and finite-graph invariants only. The probabilistic mask-family lemma and induction in the paper are hand proofs.

Preprint (version DOI pending assignment). Concept DOI: https://doi.org/10.5281/zenodo.25614883 · Prior v1.0.0: https://doi.org/10.5281/zenodo.25614884

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618960
