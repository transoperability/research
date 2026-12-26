# Center-Stripped Commuting-Pair Inequalities and Sharp Harada Lower Bounds for Finite p-Groups (v1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `paper/main.tex`, `paper/main.pdf`: Manuscript proving the center-stripped commuting-pair inequality (Theorem 1), computer-assisted sharp lower bounds $h(G) \ge 2^{2n-4}$ for $3 \le n \le 12$ (Theorem 2), closed-form bounds at orders $p^3, p^4, p^5$ (Theorem 3), and maximal-class groups with an abelian maximal subgroup (Theorem 4).
- `verification/check_harada_independent.py`: Independent exact-rational checker (verifier of record; standard library only; hardened with explicit `require()` checks that persist under `python3 -O` and strict `NMAX` validation in `4..12`).
- `verification/verify_harouni_harada_bounds.py`: Pure-integer Farkas dual certificate verifier across all 83,581 feasible quadruples for $4 \le n \le 12$ (supports `--strong` raised-target replay for $9 \le n \le 12$, strict `--negative`/`--mutate` `1..4` validation, and raises `RuntimeError` on dual-construction failure).
- `verification/verify_harouni_harada_bounds.c`: Companion float-free C99 implementation (compiled with `gcc -O3 -std=c99 -Wall -Wextra`, 0 warnings, exit `0`, stdout byte-identical to the Python verifier ending in `DIGEST=da71c660584d95a8` and `ALL_CHECKS_PASSED`; `--bogus` exits `2`).
- `verification/harouni_harada_bounds.lean`: Lean 4.35.0 core checker covering arithmetic identities, typed-in comparisons, and a Boolean checker for $n \le 10$ only (no group theory formalized).

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/check_harada_independent.py
python3 -I -B verification/verify_harouni_harada_bounds.py
python3 -I -B verification/verify_harouni_harada_bounds.py --strong
```

Expected output tokens:
- `INDEPENDENT_CHECK_PASSED` (`TOTAL plain=72853 centre-stripped=10727 tie=1 failures=0`)
- `ALL_CHECKS_PASSED` (`SUMMARY total_plain=72853 total_cshk=10727 total_ties=1 total_certified=83581`, `DIGEST=da71c660584d95a8`)
- `STRONG_CHECK_PASSED` (`e>2n-2` passes for `n=09..12`; `e>2n-1` passes for `n=09..11` and reports single failing tuple `(1, 3, 265)` at `n=12`)

Concept DOI: https://doi.org/10.5281/zenodo.25632049
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25635103

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640639
