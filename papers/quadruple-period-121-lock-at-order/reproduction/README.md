# Quadruple Period-121 Lock-In at Order 979, Record +11 Reset Whiplash at Order 1004, and Exact Tail Slope 198/97

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.2
**Previous version:** `10.5281/zenodo.25585659` (`v1.0.0`: `10.5281/zenodo.25546856`)
**Concept DOI:** `10.5281/zenodo.25546855`
**License:** CC-BY-4.0

## Overview

This package contains the revised manuscript (`v1.0.2`), publication figure, and upgraded pure standard-library verifier (`verify_h147.py`) certifying all **999 integer orders** `6 <= m <= 1004` (crossing `m = 1000` and `k = 2000`) and all **45 exact jump transitions** of the blow-up defect ratio sequence.

Key results verified by pure-integer dyadic interval arithmetic with exact binary-splitting fallback (`fractions.Fraction`, `math.comb`, `sys`; zero floating-point operations):

1. **All 999 Orders & 45 Full Transition Windows (`6 <= m <= 1004`)**: Every order `6 <= m <= 1004` contains a non-empty integer interval `[cmin(m), cmax(m)]` at `k = 2m - 10 + o(m)` with `A(m, k, c) <= 0` on it and strictly positive outer neighbours and `A(m, k+1, c) > 0` for all `c in [max(k+4, cmin(m)-10), cmax(m)+13]` (`55,690` evaluations, plus `2,995` evaluations confirming `A(6, 3, c) > 0` on `6 <= c <= 3000`). All 45 jump transition windows are checked at every interior integer (`2,540` evaluations, `bad=0`).
2. **Quadruple Period-121 Lock-In (`73 -> 97^3 -> 121^4`) & Exact Tail Slope `198/97`**: Across the 36-plateau saturated tail `o = 9..44` (`131 <= m <= 1003`, `873` orders), there are twenty-seven `24`s and nine `25`s (`9/36 = 1/4`), yielding exact mean duration `97/4 = 24.25`, jump density `4/97`, and effective slope `198/97` — also attained from `m = 131` at `m = 616, 713, 810, 907`, and `1004`.
3. **Record `+11` Whiplash (`3 -> 14`), Max Width `14`, & 36/36 Sign Biconditional**: `L_pre(1..45)` climbs monotonically from `11` to `73`, `L_res(45) = 14`, and every tail plateau satisfies `D_o = 25` iff `Delta L_res(o) > 0` and `D_o = 24` iff `Delta L_res(o) <= 0` (`36/36` exact).

## Files

- `main.pdf` — Typeset manuscript (v1.0.2).
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h147.png` — Two-panel 300 DPI summary figure.
- `verify_h147.py` — Pure standard-library exact verifier (6/6 checks + `--negative` mutation control).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Revision summary.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

```bash
python3 -I -S -B verify_h147.py
python3 -I -B verify_h147.py --negative
```

Expected output: `SUMMARY: 6/6 checks PASSED` (exit `0`), and `--negative` exits `1` (`NEG_CTRL_caught_window_mutation`).

## Acknowledgments

The author thanks the authors of the works cited in the manuscript, whose results this paper builds on.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25607188
