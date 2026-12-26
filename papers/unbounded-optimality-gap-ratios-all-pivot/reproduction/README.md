# Unbounded Optimality-Gap Ratios and All-Pivot Strict-Gap Counterexamples to the Forced Apery Lower Bound (Version 1.0.1)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
**Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
**Date:** December 22, 2026

## Revision Notes (1.0.0 -> 1.0.1)

Following post-release review:
- **Theorem 2 (Structural mechanism):** Removed the overly broad universal claim that every pivot inherits an unavoidable strict optimality gap on every `{2,3} x {r,s}` grid, and recorded the exact verified counterexamples `(5,6): (12,0,12,0)`, `(6,7): (0,18,0,18)`, `(6,11): (0,0,30,30)`, and `(6,13): (0,0,42,42)` alongside the six all-pivot strict-gap pairs in Table 1 and the remaining coprime pairs with `5 <= r < s <= 13`.
- **Section 4 (Open Question 2):** Reframed as characterizing which coprime pairs `(r, s)` produce a strictly positive optimality gap at all four pivots, citing the verified failures and successes across `5 <= r < s <= 13`.
- **Window count wording (Abstract, Table 1):** Clarified that `[86, 220]` contains `135` integers including both endpoints.
- **Header & docstring:** Updated PDF header to `December 22, 2026 · Version 1.0.1` and verifier header to `(1.0.1)`.

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF (US Letter).
- `verification/verify_self_w2_p01_oq36.py` — Pure-integer dual-mode verifier (`sys` only; zero floats, zero divisions, zero asserts).
- `SHA256SUMS.txt` — SHA-256 checksums for all package files.

## Verification

```bash
python3 -I -B verification/verify_self_w2_p01_oq36.py
python3 -I -B -O verification/verify_self_w2_p01_oq36.py
python3 -I -B verification/verify_self_w2_p01_oq36.py --negative
```

Expected: `SUMMARY PASSED=17 FAILED=0 UNBOUNDED_CHECKS=8 ALL_PIVOT_CASES=6 WIN_INTS=135` identically in both `-B` and `-O` modes; `--negative` exits with code `1` (`PASSED=15 FAILED=2`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25508972
