# Triangular Block-5 Decay 14-13-11-8 at Order 1076, Exact Tail Slope 643/315, and 39-for-39 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.3
**Previous version (v1.0.1) DOI:** `10.5281/zenodo.25615575`
**Concept DOI:** `10.5281/zenodo.25547283`
**Series Concept DOI:** `10.5281/zenodo.24763403`
**License:** CC-BY-4.0

## Overview

This package contains the revised manuscript (v1.0.3, following post-release review), publication figure, and pure standard-library exact rational verifier extending probe certification of the **49-plateau breakdown staircase** (`o = 0..48`, including the initial plateau `o = 0` on `6 <= m <= 9` and 48 probed jump transitions) to `m_48 = 1076`, crossing `L_pre = 75` and `c = 2400`.

**Certification scope:** Window endpoints, midpoint, and outer neighbours are probed at the 48 jump pairs, next-gap clearance `k+1` is probed at three indices per jump pair, and the `m = 6` boundary `(6, 2)` is verified over its full interior `[8, 16]` and outer neighbours. Window interiors beyond these probes, `k >= k* + 2`, and non-jump orders are not certified here.

Key results verified by exact integer binary-splitting rational arithmetic (`fractions.Fraction` and `math.comb`, zero floating-point operations):

1. **48 Probed Jump Transitions (`m_1 = 10` to `m_48 = 1076`)**: Newly probed transitions `o = 46` (`m = 1028, D_45 = 24, L_res = 13`), `o = 47` (`m = 1052, D_46 = 24, L_res = 11`), and `o = 48` (`m = 1076, D_47 = 24, L_res = 8`, crossing `L_pre = 75` and `c = 2400`).
2. **Block-5 Opening `(25, 24, 24, 24)` & Exact Tail Slope `643/315`**: Extending the locked staircase `73 -> 97^3 -> 121^4`, the saturated tail `o = 9..47` (`131 <= m <= 1075`, `945` orders, `39` plateaus) contains thirty 24s and nine 25s, yielding exact mean duration `945/39 = 315/13`, jump density `39/945 = 13/315`, and effective slope `2 + 13/315 = 643/315` (cutoff-dependent on `o = 48`, not evidence of an asymptotic slope).
3. **Triangular Decay `14 -> 13 -> 11 -> 8` & 39/39 Sign Biconditional**: From the largest reset width seen up to `o = 48`, `L_res(45) = 14`, block 5 descends by consecutive triangular steps `(-1, -2, -3)` to `L_res(48) = 8`, setting up the conditional `m_49 = 1100` threshold test (if `D_48 = 24` and step `-4`, then `L_res(49) = 4`). `L_pre(1..48)` climbs monotonically from `11` to `75`, and every tail plateau satisfies `D_o = 25` iff `Delta L_res(o) > 0` and `D_o = 24` iff `Delta L_res(o) <= 0` (`39/39` exact).

## Files

- `main.pdf` — 3-page A4 typeset manuscript (v1.0.3).
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h148.png` — Two-panel 300 DPI summary figure (unchanged from v1.0.0).
- `verify_h148.py` — Pure standard-library exact binary-splitting rational verifier (Checks 1–5, plus `--sample` and `--negative`).
- `CITATION.cff` — Citation metadata (version `1.0.3`, placeholder DOI `10.5281/zenodo.25619499`; Concept DOI `10.5281/zenodo.25547283`; previous v1.0.1 DOI `10.5281/zenodo.25615575`).
- `CHANGELOG.md` — Summary of v1.0.3 revisions.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Full dual-mode isolated replay (zero writes; expect several minutes on constrained VMs):

```bash
python3 -I -S -B verify_h148.py
python3 -I -B -O verify_h148.py
```

Expected final line: `SUMMARY: 5/5 checks PASSED`.

Fast exact sample replay (transitions `o = 46, 47, 48` Check 1+2 probes plus `(6, 2)` full interior `[8, 16]` and outer neighbours = 59 probes, plus Checks 3–5):

```bash
python3 -I -B verify_h148.py --sample
python3 -I -B -O verify_h148.py --sample
```

Expected final lines: `SAMPLE probes=59 bad=0` and `SUMMARY: 5/5 checks PASSED`.

Built-in negative control (two perturbations: `o = 48` `cmax_res` `2413 -> 2414` and `m_48` `1076 -> 1077`, reporting `mutations=2/2`):

```bash
python3 -I -B verify_h148.py --negative
```

Expected output includes `NEGATIVE_CONTROL: PASS (mutations=2/2 caught; returning exit 1)` with exit code `1`.

## Acknowledgments

No external funding or institutional support was received for this work.

Concept DOI: https://doi.org/10.5281/zenodo.25547283
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25615575

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619499
