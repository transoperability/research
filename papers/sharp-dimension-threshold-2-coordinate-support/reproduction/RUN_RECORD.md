# Run Record — `slf-boolean-2covering-n5-1.0.0`

- **Date:** 2026-12-15
- **Version:** `1.0.0`
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)

## 1. Compiler & Runtime Environment

- `pdflatex` (TeX Live, 3 passes): 0 warnings, 0 overfull hboxes, `NONZERO_BORDERS=0`.
- `python3`: zero-dependency exact-integer execution under both `python3 -I -B` and `python3 -I -B -O` (0-byte diff).
- `g++`: `-std=c++20 -Wall -Wextra -Werror` under both `-O0` and `-O3` (0-byte diff).

## 2. Python 3 Verifier (`verification/verify_slf_2covering_threshold.py`)

- **Exact-Integer Static AST Audit:** `{'float_lit': 0, 'float_call': 0, 'assert': 0, 'div': 0, 'floordiv': 0, 'eval_exec': 0}` (0 violations).
- **Mode Parity:** `diff -u` between `python3 -I -B` and `python3 -I -B -O` exited with code `0` (identical stdout).
- **Certified Assertions:**
  - `BOUNDS_PASS: (2,2)=4 [8>2], (3,2)=6 [12>5], (4,2)=8 [16>12], (5,2)=10 [20<=27], (5,3)=14 [28>27], (6,2)=12`
  - `Q4_HARPER_PASS: 65536 subsets checked, mu4 exact, eq(2)=80, eq(5)=16`
  - `CODIM1_GE11_PASS: all |A|>=11 force |N_1[A]|>=24 (>22)`
  - `EXTREMAL_240_PASS: 240 extremal 10-sets = 80 edge-balls (miss 6 pairs) + 160 dist-2 balls (6 leaves, miss 3 pairs); 0 are 2-covering`
  - `PROJECTION_HULL_PY_N2_4_PASS: n=2 (7/7, 0 hits), n=3 (63/63, 0 hits), n=4 (4095/4095, 0 hits)`
  - `REALIZATION_N6_9_PASS: C_{2n} and C_{2n}^21 verified for n=6..9; explicit self-loop-free BSCCs verified for n=6,7`
  - `BOUNDARY_SELF_LOOP_PASS: n=5 with self-loops realizes (C_10, C_10^5) at d_H=1`
  - `UNRESTRICTED_N2_N3_PASS: n=2 (same_support=0, both_connected=0), n=3 (same_support=1 [parity], both_connected=0)`
  - `CONTROLS_PASS: A14 leaves=6 (not 2-edge-connected); tampered F6 caught`
  - `ALL_CHECKS_PASSED`

## 3. C++20 Exhaustive Verifier (`verification/verify_projection_hull_exclusion.cpp`)

- **Compiler Flags:** `-std=c++20 -Wall -Wextra -Werror` (0 warnings).
- **Optimization Parity:** `diff -u` between `-O0` and `-O3` exited with code `0` (identical stdout).
- **Certified Assertions:**
  - `PROJECTION_HULL_N2_PASS: checked=7 |D_2|=3 hits=0`
  - `PROJECTION_HULL_N3_PASS: checked=63 |D_3|=6 hits=0`
  - `PROJECTION_HULL_N4_PASS: checked=4095 |D_4|=12 hits=0`
  - `PROJECTION_HULL_N5_PASS: checked=16777215 |D_5|=24 hits=0`
  - `CONTROLS_PASS: n=5 d_H=1 parity control & n=6 C_12 separated-hull control verified`
  - `ALL_PROJECTION_HULL_CHECKS_PASSED`

## 4. Revision Notes (`1.0.0` -> `1.0.0`)

- Corrected Table 1 row 1 (`(2,2),(3,2)`): proved in Proposition 2 that distinct BSCCs with identical $2$-coordinate projection supports are impossible at $n=2$ and $n=3$ even when self-dependence is allowed, and added exhaustive unordered-pair verification to `verification/verify_slf_2covering_threshold.py`.
- Clarified Table 1 row `(5,3)` to distinguish single $3$-covering BSCCs, $3$-covering BSCC pairs, and general non-$3$-covering support-matching.
- Fixed Table 1 and verifier-path line-wrap overflows (0 warnings, 0 overfull hboxes), updated author affiliation and institutional URLs (`transoperability.com` before `transoperability.org`), added author contributions and `Use of AI tools.` disclosure, and removed internal process terminology.
- Regenerated root `SHA256SUMS` covering all 7 non-manifest files (0 unmanifested files).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25609831
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
