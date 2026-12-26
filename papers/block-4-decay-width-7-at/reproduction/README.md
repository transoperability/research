# Block-4 Decay to Width 7 at Order 955, Exact Tail Slope 841/412, and 34-for-34 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.1
**Concept DOI:** `10.5281/zenodo.25537645`
**Previous version (v1.0.0):** `10.5281/zenodo.25537646`
**License:** CC-BY-4.0

## Overview

This revision (v1.0.1) addresses findings from post-release review of v1.0.0: it aligns the claimed scope of Theorem 1, the Abstract, Table 2, and `verify_h146.py` output labels with the 87 orders actually evaluated by the script (`m=6` full window `[8,16]` plus the 43 pre-jump/reset pairs at sampled `c`), corrects the fourth/fifth decay step comparison in the order-979 discussion, and replaces the unproved Corollary 1 claim with a Remark recording an exact rational spot-check at `m=979` and `m=1004`.

Key results checked by pure standard-library exact integer binary-splitting rational arithmetic (`fractions.Fraction` and `math.comb`, zero floating-point operations):

1. **43 Transition Windows & 44 Plateau Offsets (`m=6` and 43 jump pairs, 87 orders)**: All 43 jump orders from `m_1 = 10` to `m_43 = 955` (crossing `m = 900`, `L_pre = 70`, and `c = 2100`), with newly added transitions `o = 41` (`m = 907, D_40 = 24, L_res = 11`), `o = 42` (`m = 931, D_41 = 24, L_res = 10`), and `o = 43` (`m = 955, D_42 = 24, L_res = 7`). Orders between jumps, full window interiors, and maximality of `k*(m)` are not certified by `verify_h146.py`.
2. **Exact Tail Slope `841/412` Across 824 Orders**: Extending the staircase `73 -> 97^3 -> 121^3`, the opening `(25, 24, 24, 24)` of block 4 brings the saturated tail `o = 9..42` (`131 <= m <= 954`, `824` orders, `34` plateaus) to twenty-six 24s and eight 25s, yielding exact mean duration `824/34 = 412/17`, jump density `34/824 = 17/412`, and effective slope `2 + 17/412 = 841/412`.
3. **Decay `13 -> 11 -> 10 -> 7` & 34/34 Sign Biconditional**: `L_pre(1..43)` climbs monotonically from `11` to `71`, every tabulated tail plateau satisfies `D_o = 25` iff `Delta L_res(o) > 0` and `D_o = 24` iff `Delta L_res(o) <= 0` (`34/34` exact), and `L_res(43) = 7` matches `L_res(38) = 7`.

## Files

- `main.pdf` — 3-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h146.png` — Two-panel 300 DPI summary figure (unchanged from v1.0.0).
- `verify_h146.py` — Pure standard-library exact binary-splitting rational verifier (5/5 checks).
- `CITATION.cff` — Citation metadata (placeholder DOI until version deposit).
- `CHANGELOG.md` — Summary of v1.0.1 post-release review revisions.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run the verifier in both standard and optimized isolated modes (zero writes):

```bash
python3 -I -S -B verify_h146.py
python3 -I -B -O verify_h146.py
```

Expected final line: `SUMMARY: 5/5 checks PASSED`.

## Acknowledgments

The author thanks the authors of the works cited in the manuscript, whose results this paper builds on.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25551492
