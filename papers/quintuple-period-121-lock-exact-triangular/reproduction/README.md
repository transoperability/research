# Quintuple Period-121 Lock-In via Exact Triangular Decay at Order 1100 and 41-for-41 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.1 (see `CHANGELOG.md` for changes since v1.0.0)
**DOI:** `10.5281/zenodo.25475293`
**Concept DOI:** `10.5281/zenodo.24763403`
**License:** CC-BY-4.0

## Overview

This package contains the manuscript, publication figure, and pure standard-library exact rational verifier certifying the **50 exact jump-transition pairs** (`m_1 = 10` to `m_50 = 1125`) and the starting boundary `(6, 2)` of the blow-up defect ratio sequence, crossing `m = 1100` and `c = 2500`.

Key results verified by exact integer binary-splitting rational arithmetic (`fractions.Fraction` and `math.comb`, zero floating-point operations):

1. **50 Exact Transition Windows (`J_50` and `(6, 2)`)**: Outer strict positivity, window interior admissibility (left endpoint, midpoint, and right endpoint; full interval `[8, 16]` at `(6, 2)`), and next-gap clearance for `k+1` (left, midpoint, right) are verified at the 50 jump pairs and `(6, 2)`. Extending `k^*(m) = 2m - 10 + o(m)` with non-decreasing `o(m)` to all intermediate orders `6 <= m <= 1125` is stated as Conjecture 1.
2. **Exact Triangular Decay `14 -> 13 -> 11 -> 8 -> 4` & Quintuple Period-121 Lock-In (`73 -> 97^3 -> 121^5`)**: Block 5 completes consecutive triangular steps `(-1, -2, -3, -4)` from peak `14` directly onto the trough threshold `L_res(49) = 4`, locking five consecutive period-121 blocks (`1100 - 979 = 121`).
3. **Exact Tail Slope `2029/994`, Tied Max Width `14`, & Observed 41/41 Sign Biconditional**: Across `o = 9..49` (`m_50 - m_9 = 1125 - 131 = 994`, `41` plateaus), there are thirty-one 24s and ten 25s, yielding exact mean duration `994/41`, jump density `41/994`, and effective slope `2029/994`. `L_res(50) = 14` ties the all-time maximum reset width via a `+10` whiplash jump (`4 -> 14`, first pullback from `+11`). `L_pre(1..50)` climbs monotonically from `11` to `78`, and `D_o = 25` iff `Delta L_res(o) > 0` holds `41/41` as a finite observation on the certified tail.

## Files

- `main.pdf` — 3-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h149.png` — Two-panel 300 DPI summary figure.
- `verify_h149.py` — Pure standard-library exact binary-splitting rational verifier (5/5 checks, unchanged from v1.0.0).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Changes since v1.0.0.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run the verifier in both standard and optimized isolated modes (byte-identical output, zero writes):

```bash
python3 -I -S -B verify_h149.py
python3 -I -B -O verify_h149.py
```

Expected final line: `SUMMARY: 5/5 checks PASSED`.

## Acknowledgments

The author thanks the authors of the works cited in the manuscript, whose results this paper builds on.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25475293

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25500018
