# Twin Period-121 Lock-In at Order 737, 25-for-25 Sign-Biconditional Feedback, and Trough-Threshold Consistency

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.3
**Concept DOI:** `10.5281/zenodo.25538677`
**Previous version (v1.0.2):** `10.5281/zenodo.25567308`
**License:** CC-BY-4.0

## Overview

This package contains the manuscript, publication figure, and pure standard-library exact rational and certified-integer verifiers establishing the **35-plateau breakdown staircase** (34 jump transitions) of the blow-up defect ratio sequence over `6 <= m <= 737`. Maximality of `k*(m)` is checked only in the search band `k+1` with `c in [max(k+4, c_mid-12), c_mid+13]`; larger `k` and `c` outside this band are not excluded here.

Version 1.0.3 addresses post-release review findings on v1.0.2 by adding `https://www.transoperability.org/` to the Page 1 author block alongside `.com`, replacing leftover `"trigger"` phrasing in this README and Figure 1 panel (b) with `"trough threshold (observed)"`, adding built-in `--negative` self-tests to both verifiers, widening `find_window`'s left search hint and correcting its docstring, qualifying the Hausdorff `a=2` connection with both original DOIs, fixing the Corollary 1 whiplash range arithmetic (`+9` to `+11`), and aligning `CHANGELOG.md` and `CITATION.cff`.

Key results:

1. **Exact 35-Plateau Staircase (`6 <= m <= 737`)**: All 34 jump orders from `m_1 = 10` to `m_34 = 737` (crossing `m = 700` and `k = 1400`), with new transitions `o = 32` (`m = 689, D_31 = 24, L_res = 9`), `o = 33` (`m = 713, D_32 = 24, L_res = 6`), and `o = 34` (`m = 737, D_33 = 24, L_res = 2`).
2. **Twin Period-121 Lock-In (`73 -> 97^3 -> 121^2`)**: A second consecutive identical five-plateau block `(25, 24, 24, 24, 24)` of length `121 = 25 + 4 * 24` locks `m_24 = 495, m_29 = 616, m_34 = 737` (exact block slope `247/121`). Across all 25 tail plateaus `o = 9..33` (`131 <= m <= 736`, 606 orders), there are nineteen 24s and six 25s (exact jump density `25/606`, effective slope `1237/606`).
3. **25/25 Sign-Biconditional Feedback & Trough-Threshold Consistency (`L_res <= 4` at every cycle head so far; no mechanism proved)**: `L_pre(1..34)` climbs monotonically from `11` to `62`. Every tail plateau `o = 9..33` obeys `D_o = 25` iff `Delta L_res(o) > 0` and `D_o = 24` iff `Delta L_res(o) <= 0` (`25/25` exact). Both 121-blocks decay from peak `11` in exactly four `24`-order steps down to a trough `<= 4` (`11 -> 9 -> 8 -> 6 -> 3` and `11 -> 10 -> 9 -> 6 -> 2`).

## Files

- `main.pdf` — 3-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h143.png` — Two-panel 300 DPI summary figure (panel (b) updated to `trough threshold (observed)`).
- `verify_h143.py` — Pure standard-library exact binary-splitting rational verifier (5/5 checks at `m = 6` and the 34 jump pairs; supports `--negative`).
- `verify_allorders_h143.py` — Pure standard-library certified-integer all-order verifier (`SHIFT = 1600`, exact binary-splitting `Fraction` fallback; 3/3 checks across all 732 consecutive orders `6 <= m <= 737`; supports `--negative`).
- `CHANGELOG.md` — Summary of changes in Version 1.0.3 and prior versions.
- `CITATION.cff` — Citation metadata (placeholder DOI `10.5281/zenodo.25584630` prior to Zenodo deposit).
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run both verifiers in standard and optimized isolated modes (byte-identical output, zero writes, exit code `0`):

```bash
python3 -I -S -B verify_h143.py
python3 -I -B -O verify_h143.py
python3 -I -S -B verify_allorders_h143.py
python3 -I -B -O verify_allorders_h143.py
```

Expected final lines:
- `verify_h143.py`: `SUMMARY: 5/5 checks PASSED`
- `verify_allorders_h143.py`: `SUMMARY: 3/3 checks PASSED` (`STATS: orders=732, evals=82295, fallbacks=0, shift=1600`)

Negative self-test mode (must fail with `[FAIL]` and exit code `1`):

```bash
python3 -I -B verify_h143.py --negative
python3 -I -B verify_allorders_h143.py --negative
```

Both modes perturb the final reset window upper bound `1650 -> 1651` in memory (no files modified) and verify that the tampered window is caught (`exit 1`).

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25538677
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25567308

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25584630
