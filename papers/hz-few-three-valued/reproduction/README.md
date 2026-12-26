# Polynomial-Time eps-Equilibria and Rational Exact Equilibrium Existence for Hylland-Zeckhauser Markets with Few Three-Valued Buyers (v1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Status: Preprint (Version 1.0.0)

## Overview
- Target problem: Panageas, Shein, Taherijam, and Vazirani, *Exploring the Tractability Frontier of Hylland-Zeckhauser Models*, arXiv:2610.35848v2 (3 November 2026; v1, 26 October 2026), Section 7 open problem ("Few buyers with three utility values", PDF pp. 36-37 / printed pp. 34-35).
- Theorem 1: For every fixed k, a normalized additive eps-equilibrium can be computed in time (O(k))^{2k} * eps^{-2k-1} * poly(N). Consistent with PPAD-hardness (at eps = eps*/N this is N^{O(k)}, while hardness needs k = N). The stronger f(k) poly(N, 1/eps) goal stays open.
- Theorem 2 (existence only): Every k = 1 market with rational a in (0, 1) has a rational exact equilibrium of the form p_min(L(q)). Not all equilibria are rational or unique (the 4x4 witness has a continuum p_3 in [2/3, 1]).

## Package Contents
- `paper/main.pdf`, `paper/main.tex` — manuscript.
- `verification/verify_hz_few_three_valued.py` — 60 exact checks (FNV1A_64 = `0ed3242a55927390`).
- `verification/verify_hz_few_three_valued_c99.c` — exact C99 counterpart (`gcc -O2 -Wall -Wextra -std=c99`; byte-identical output to Python).
- `verification/verify_hz_few_three_valued.py.out`, `verification/verify_hz_few_three_valued_c99.c.out` — live outputs.
- `verification/check_independent_hz.py`, `verification/check_independent_hz.out`, `verification/check_independent_hz_mutations.out` — 11/11 independent checks, 5/5 mutations rejected (including k=2 rational exact equilibrium `(2, 3/2, 3/2, 0, 0)` and cubic bracket).
- `lean/VaziraniHZFewThreeValued.lean`, `lean/VaziraniHZFewThreeValued.lean.out` — integer identities only (Lean 4.35.0; Lean binary not installed in this build environment, `.out` carried verbatim from source bundle).
- `SHA256SUMS` — SHA-256 digests of all files above.

## Reproducing Python and C99 Checks
```bash
python3 verification/verify_hz_few_three_valued.py
python3 verification/check_independent_hz.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25596087
