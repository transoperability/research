# First Breakdown of Super-Period 97 into Period 121 at Order 616, Record +8 Reset Whiplash, and 22-for-22 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.3
**Concept DOI:** `10.5281/zenodo.25536533`
**Previous version (v1.0.2):** `10.5281/zenodo.25614521`
**Series Concept DOI:** `10.5281/zenodo.24763403`
**License:** CC-BY-4.0

## Overview

This package contains the manuscript, publication figure, and pure standard-library exact verifiers establishing the **32-plateau breakdown staircase** (31 exact jump transitions) of the blow-up defect ratio sequence over `6 <= m <= 665` within the stated search range. Version 1.0.3 addresses items raised in post-release review of v1.0.2 by scoping the `+8` reset whiplash to `1 <= o <= 31` with explicit threshold `Delta L_res >= 6`, refining the Abstract and Observation indexing, tightening the Hausdorff sentence and Theorem 1 search-range statement, adding `--negative` to `verify_h142.py`, and aligning front-matter/changelog/CITATION metadata.

Key results certified by exact arithmetic (`fractions.Fraction`, `math.comb`, and 2^1500-bit certified-integer interval arithmetic with exact `Fraction` fallback; zero floating-point operations):

1. **Exact 32-Plateau Staircase (`6 <= m <= 665`, within the stated search range)**: All 31 jump orders from `m_1 = 10` to `m_31 = 665`, with new transitions `o = 29` (`m = 616, D_28 = 24, L_res = 3`), `o = 30` (`m = 641, D_29 = 25, L_res = 11`), and `o = 31` (`m = 665, D_30 = 24, L_res = 10`).
2. **Block Staircase `73 -> 97 -> 97 -> 97 -> 121`**: The first breakdown of super-period `97` occurs at `o = 28 -> 29` (`m = 616`), forming the five-plateau block `(25, 24, 24, 24, 24)` of length `121 = 25 + 4 * 24` (exact block slope `247/121`). Across all 22 tail plateaus `o = 9..30` (`131 <= m <= 664`, 534 orders), there are sixteen 24s and six 25s (exact jump density `11/267`, effective slope `545/267`).
3. **Record `+8` Whiplash (`3 -> 11`) & 22/22 Sign-Biconditional Law**: `L_pre(1..31)` climbs monotonically from `11` to `60`. Every tail plateau `o = 9..30` obeys `D_o = 25` iff `Delta L_res(o) > 0` and `D_o = 24` iff `Delta L_res(o) <= 0` (`22/22` exact). At `o = 29 -> 30` (`m = 641`), the reset window jumps from `3` to `11`, setting the record `+8` whiplash over the certified range `1 <= o <= 31` (whiplash jumps defined as `Delta L_res >= 6`; remaining positive tail jumps are `+3` at `o=9` and `+2` at `o=12`).

## Files

- `main.pdf` — Typeset A4 manuscript (version 1.0.3).
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h142.png` — Two-panel 300 DPI summary figure.
- `verify_h142.py` — Pure standard-library exact binary-splitting rational verifier for the 31 jump pairs and `m = 6` (5/5 checks).
- `verify_allorders_h142.py` — Pure standard-library certified-integer all-660-orders verifier over `6 <= m <= 665` (100,191 evaluations, 0 fallbacks, 3/3 checks).
- `CHANGELOG.md` — Summary of changes in version 1.0.3.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run both verifiers in standard and optimized isolated modes (byte-identical output, zero writes):

```bash
python3 -I -S -B verify_h142.py
python3 -I -B -O verify_h142.py
python3 -I -S -B verify_allorders_h142.py
python3 -I -B -O verify_allorders_h142.py
python3 -I -S -B verify_h142.py --negative   # expected failure (bad=1, exit 1)
```

Expected final lines:
- `verify_h142.py`: `SUMMARY: 5/5 checks PASSED`
- `verify_allorders_h142.py`: `SUMMARY: 3/3 checks PASSED` (`orders=660, evals=100191, fallbacks=0, shift_bits=1500`)

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25536533
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25614521

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623282
