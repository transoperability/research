# Dimension-Collapsed Tangent Lifting and Sharpened Bounds for Wicket-Free Linear Hypergraphs

- Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
- Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com)
- Version: 1.0.0 (January 1, 2027)
- Building on: B. Móricz and Z. L. Nagy, *Linear hypergraphs without triangles and wickets via finite geometry*, `arXiv:2612.50041v1` (2026)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript (A4, 4–5 pages) presenting the $d=6$ dimension-collapsed lift count $m(6,q) = 15 q^2(q+1)$ (odd primes $q \ge 7$), the sharpened $Q_0(r) \le 3r^5$ threshold for `Lemma 3.3` ($r \ge 5$), deterministic verification of $q_{\min}(5) = 19$ and small translation-free witnesses, the characteristic-2 collapse ($\lambda^2 + \lambda + 1 = 0$), and explicit separation of deterministic checks from external CP-SAT solver-certified results.
- `verification/verify_wicket_lift.py`: Pure-integer Python 3 verifier (`CHECK1`–`CHECK5`, dual-mode `-I -B` and `-I -B -O`, 4 negative controls).
- `verification/verify_wicket_lift.c`: ISO C99 companion verifier producing byte-identical stdout to Python.
- `proof_files/verify_wicket_lift.lean`: Companion Lean 4.35.0 certificate (24 theorems; Lean compiler not installed in the build VM).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Verification
Run from the top-level directory:
```bash
python3 -I -B verification/verify_wicket_lift.py
python3 -I -B -O verification/verify_wicket_lift.py
python3 -I -B verification/verify_wicket_lift.py --negative 1
gcc -std=c99 -O2 -Wall -Wextra -o /tmp/verify_wicket_lift verification/verify_wicket_lift.c
/tmp/verify_wicket_lift
```
Standard runs exit `0` with identical stdout; negative controls `--negative 1` through `--negative 4` exit `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25870018
