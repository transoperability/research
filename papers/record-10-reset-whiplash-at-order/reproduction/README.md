# Record +10 Reset Whiplash at Order 762, Exact Tail Slope 198/97 at Order 810, and 28-for-28 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.3
**Concept DOI:** `10.5281/zenodo.25538955`
**Previous version (v1.0.2):** `10.5281/zenodo.25568623`
**License:** CC-BY-4.0

## Overview

This package contains the manuscript, publication figure, and pure standard-library exact rational and certified-integer verifiers establishing the **38-plateau breakdown staircase** (37 jump transitions) of the blow-up defect ratio sequence over `6 <= m <= 810` (with `k*(m)` maximality checked only for `k+1` within the stated search band `[max(k+4, c_mid-12), c_mid+13]`; larger `k` and `c` outside this band are not excluded here). Version 1.0.3 addresses a post-release review of v1.0.2 by aligning the Theorem 1 proof closing sentence and README with the stated search band, clarifying the Hausdorff sign direction in Section 1, adding the `--negative` self-check mode to `verify_h144.py`, printing both `.com` and `.org` URLs on Page 1, and qualifying the endpoint dependence of `198/97` in the Abstract. Version 1.0.2 addressed a post-release review of v1.0.1 by explicitly scoping `k*(m)` maximality to `k+1` inside `[max(k+4, c_mid-12), c_mid+13]`, adding DOIs and Hausdorff (1921) to the references, noting endpoint dependence of `198/97`, fixing the Page 1 author URL block, and updating metadata. Version 1.0.1 shipped `verify_allorders_h144.py` (all 805 consecutive orders `6 <= m <= 810`), correcting the scope descriptions in the Theorem 1 proof and Table 2, explicitly stating the next-gap search bounds for maximality, defining `g_c(a)` and `f_{e,c}(a)` in Section 1, and tightening wording in Corollary 1.

Key results:

1. **Exact 38-Plateau Staircase (`6 <= m <= 810`, within the stated search band)**: All 37 jump orders from `m_1 = 10` to `m_37 = 810` (crossing `m = 800` and `k = 1600`), with new transitions `o = 35` (`m = 762, D_34 = 25, L_res = 12`), `o = 36` (`m = 786, D_35 = 24, L_res = 10`), and `o = 37` (`m = 810, D_36 = 24, L_res = 9`).
2. **Record +10 Reset Whiplash & Max Width 12**: At `o = 34 -> 35` (`m = 762`, `D_34 = 25`), the reset window jumps from `L_res(34) = 2` to `L_res(35) = 12`, producing a record jump `Delta L_res(34) = +10` (extending the cycle-head sequence `+6, +6, +7, +8, +10` at `o = 16, 20, 24, 29, 34`) and maximum reset width `12` within `6 <= m <= 810`.
3. **Exact Tail Slope `198/97` & 28/28 Sign-Biconditional Law**: Across all 28 tail plateaus `o = 9..36` (`131 <= m <= 809`, `679 = 7 * 97` orders), there are twenty-one 24s and seven 25s (`7/28 = 1/4`), yielding exact mean duration `679/28 = 97/4 = 24.25`, jump density `28/679 = 4/97`, and effective slope `2 + 4/97 = 198/97` (endpoint-dependent across `9 <= o <= 36`, not evidence about the asymptotic slope). `L_pre(1..37)` increases monotonically from `11` to `65`, and every tail plateau satisfies `D_o = 25` iff `Delta L_res(o) > 0` and `D_o = 24` iff `Delta L_res(o) <= 0` (`28/28` exact).

## Files

- `main.pdf` — 3-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h144.png` — Two-panel 300 DPI summary figure.
- `verify_h144.py` — Pure standard-library exact binary-splitting rational verifier (5/5 checks at `m = 6` and the 37 jump pairs).
- `verify_allorders_h144.py` — Pure standard-library certified-integer all-order verifier (`SHIFT = 1600`, exact binary-splitting `Fraction` fallback; 3/3 checks across all 805 consecutive orders `6 <= m <= 810`).
- `CHANGELOG.md` — Summary of changes in Versions 1.0.1, 1.0.2, and 1.0.3.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run both verifiers in standard and optimized isolated modes (byte-identical output, zero writes):

```bash
python3 -I -S -B verify_h144.py
python3 -I -B -O verify_h144.py
python3 -I -S -B verify_allorders_h144.py
python3 -I -B -O verify_allorders_h144.py
python3 -I -S -B verify_h144.py --negative  # exits 1 (mutation caught)
```

Expected final lines:
- `verify_h144.py`: `SUMMARY: 5/5 checks PASSED`
- `verify_allorders_h144.py`: `SUMMARY: 3/3 checks PASSED` (`STATS: orders=805, evals=71884, fallbacks=0, shift=1600`)

## Acknowledgments

The author thanks the authors of the works cited in the manuscript, whose results this paper builds on.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25538955
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25568623

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25584913
