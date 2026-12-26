# Twin Triangular Decay in Block 6: 53-Plateau Staircase Through Order 1173 and 43-for-43 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.3
**Previous versions:** v1.0.2 `10.5281/zenodo.25545601`, v1.0.1 `10.5281/zenodo.25502972`, v1.0.0 `10.5281/zenodo.25477956`
**Concept DOI:** `10.5281/zenodo.25477955`
**License:** CC-BY-4.0

## Overview

This package contains the manuscript, publication figure, and pure standard-library exact rational verifier certifying endpoints and three sampled probe points at the **52 jump-transition pairs** `(m_j - 1, m_j)` and the full bracket `[8, 16]` at starting boundary `(6, 2)` (`105` orders total) of the blow-up defect ratio sequence up to `m_52 = 1173`.

Key results certified by exact integer binary-splitting rational arithmetic (`fractions.Fraction` and `math.comb`, zero floating-point operations):

1. **52 Certified Jump-Order Windows (`m_1 = 10` to `m_52 = 1173`)**: Exact bracket endpoints, outer strict positivity, three sampled window probe points, and next-gap clearance at three sampled indices for each jump pair, plus the full boundary window `[8, 16]` at `(6, 2)`. Intermediate non-jump orders and maximality over all `c >= k + 4` are stated separately as Conjecture 1. Newly certified transitions: `o = 51` (`m = 1149, D_50 = 24, L_res = 13`, step `-1`) and `o = 52` (`m = 1173, D_51 = 24, L_res = 11`, step `-2`).
2. **Twin Triangular Decay Onset `14 -> 13 -> 11` (`-1, -2`)**: Block 6 opens with the exact same peak width `14` and consecutive step decreases `(-1, -2)` as Block 5's completed triangular decay `14 -> 13 -> 11 -> 8 -> 4` (`-1, -2, -3, -4`), preserving the quintuple period-121 lock-in (`73 -> 97^3 -> 121^5`: one period-73 block, three period-97 blocks, five period-121 blocks).
3. **Exact Tail Slope `2127/1042` & Observed 43/43 Sign Biconditional**: Across `o = 9..51` (`131 <= m <= 1172`, `1042` orders, `43` plateaus), there are thirty-three 24s and ten 25s, yielding exact mean duration `1042/43`, jump density `43/1042`, and effective slope `2127/1042`. `L_pre(1..52)` climbs monotonically from `11` to `79`, and the observed finite relation `D_o = 25` iff `Delta L_res(o) > 0` holds `43/43` on the certified tail.

## Files

- `main.pdf` — 4-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h150.png` — Two-panel 300 DPI summary figure.
- `verify_h150.py` — Pure standard-library exact binary-splitting rational verifier (5/5 checks; Check 5 covers all 10 cycle-head troughs with exact equivalence, plus `--negative` control and unknown-argument guard).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Revision notes through v1.0.2.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run the verifier in both standard and optimized isolated modes (byte-identical output, zero writes):

```bash
python3 -I -S -B verify_h150.py
python3 -I -B -O verify_h150.py
```

Expected final line: `SUMMARY: 5/5 checks PASSED`.

Negative control (widened-window false claim `c = 2633` at `(1173, 2388)`):

```bash
python3 -I -B verify_h150.py --negative
```

Expected output: `NEGATIVE CONTROL CAUGHT` (exit code `2`).

## Acknowledgments

The author thanks the authors of the works cited in the manuscript, whose results this paper builds on.

Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25545601

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616199
