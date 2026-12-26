# Bounded-Stiffness Brownian Gyrator: Mean-Trace Critical Periods and Spectral Lower Bounds

Version: 1.0.3
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Website: https://www.transoperability.com/ · https://www.transoperability.org/
Date: December 25, 2026
Concept DOI: https://doi.org/10.5281/zenodo.25576011
Previous release (v1.0.2): https://doi.org/10.5281/zenodo.25618064
Earlier release (v1.0.1): https://doi.org/10.5281/zenodo.25609089
Earlier release (v1.0.0): https://doi.org/10.5281/zenodo.25576012

## Contents
- `paper/main.pdf` — Compiled manuscript.
- `paper/main.tex` — LaTeX source.
- `paper/figures/fig_period_bounds.pdf` / `.png` — Period-bound comparison figure.
- `code/verify_gyrator_stiffness_bounds.py` — Exact integer verifier (stdlib `sys` only, zero floats, zero asserts).
- `code/verify_gyrator_stiffness_bounds.c` — Independent C99 verifier (byte-identical output).
- `code/check_independent_gyrator_stiffness.py` — Exact rational and Q(sqrt(5)) checker (Section B verifies both the Lemma 2(2) expression and the true area/flux density ratio `(T1+T2 r^2)/|X| >= 2 sqrt(T1 T2)` including the counterexample `4.005 < 9` at `T1=4, (X,Y)=(2,0.1)`).
- `code/optimize_small_circle.py` — Two-stage grid and local-refinement optimizer reproducing Table 1 (`P_sc`, peak ratio `1.64497` near `tau_*`).
- `lean/GyratorStiffnessBounds.lean` — Lean 4 module containing 14 theorems (2 auxiliary lemmas and 12 main cleared-denominator polynomial facts only, not the analytic isoperimetric inequalities). No `lean` binary was available in the build environment.
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS` — Metadata, changelog, and SHA-256 digests of all other package files.

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error code/verify_gyrator_stiffness_bounds.py
python3 -I -S -B -O -W error code/verify_gyrator_stiffness_bounds.py
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic code/verify_gyrator_stiffness_bounds.c -o /tmp/verify_c && /tmp/verify_c
python3 -I -B code/check_independent_gyrator_stiffness.py
python3 -I -B code/optimize_small_circle.py
```

Expected verifier digest: `STATUS=PASS_ALL`, `TOTAL_FNV1A_64=928596049417c15e`.

Concept DOI: https://doi.org/10.5281/zenodo.25576011

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627077
