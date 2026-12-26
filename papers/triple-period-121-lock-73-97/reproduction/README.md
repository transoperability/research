# Tabulated Triple Period-121 Lock-In (73 -> 97^3 -> 121^3) at Order 883, Reset Width 13 (Largest Through o=40), and 31-for-31 Sign-Biconditional Feedback

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.3
**Concept DOI:** `10.5281/zenodo.25537552`
**Previous version (v1.0.2):** `10.5281/zenodo.25573407`
**Earlier versions:** `10.5281/zenodo.25551474` (v1.0.1), `10.5281/zenodo.25537553` (v1.0.0)
**License:** CC-BY-4.0

## Overview

This revision (v1.0.3) addresses findings from post-release review of v1.0.2:

- Defines `k*(m)`, the forward difference operator `Delta`, the failure direction `A(m,k,c) <= 0`, `J_40 = (m_1, ..., m_40)`, and `cycle head` in Section 1, and explicitly identifies `TRANSITIONS` in `verify_h145.py` as the source of `[c_min, c_max]` defining `L_pre` and `L_res`.
- Adds `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on Page 1 and prunes non-topical `pdfkeywords` to match the mathematical topic only.
- Adds strict CLI parsing to `verify_h145.py` (unknown arguments print usage to stderr and exit `2`), a `--tail-only` mode for fast Checks 3-5 verification, and a `--negative` trap (mutating `o=40` `cmax_res` from `1983` to `1982` so Check 5 fails with exit `1`). Renames Check 3 token from `Thm1_41_plateau_offset_formula` to `Thm1_40_plateau_offset_formula (transitions=40, bad=0)`.
- Updates the title/metadata to specify `"Tabulated"`, explains why `m_12` (`L_res = 4`) is excluded from the six saturated-tail cycle heads after `m_12`, notes follow-up `10.5281/zenodo.25496656` (`o = 72`, `L_res = 19`, cycle-head trough `7`) in Observation 1 and Open Question 2, narrows Acknowledgments to Hausdorff and Liu--Pego, and adds Liu & Pego's 2026 corrigendum (`Trans. Amer. Math. Soc. 379, 3009--3010`, `doi:10.1090/tran/9582`).

Key results on the tabulated sequence `J_40` checked by pure standard-library exact integer binary-splitting rational arithmetic (`fractions.Fraction`, `math.comb`, `sys`; zero floats, zero `assert` statements):

1. **40 Tabulated Transition Windows (`m=6` full `[8,16]` and 40 jump pairs, 81 of 878 orders)**: `m_1 = 10` to `m_40 = 883` (`233` of `1960` interior `c` probed plus outer brackets and sampled `k+1` clearance). Intermediate orders (`797`), untested interiors (`1727`), jump-list completeness, and maximality of `k*(m)` are not certified by `verify_h145.py`.
2. **Tabulated Triple Period-121 Lock-In (`73 -> 97^3 -> 121^3`)**: Three consecutive identical five-plateau blocks `(25, 24, 24, 24, 24)` of length `121` lock `m_24 = 495, m_29 = 616, m_34 = 737, m_39 = 858`. Across `o = 9..39` (`131 <= m <= 882`, 752 orders), there are twenty-three `24`s and eight `25`s (mean `752/31`, density `31/752`, slope `1535/752`).
3. **Largest Width `13` Through `o = 40`, Trough Threshold `<= 4`, & 31/31 Sign Biconditional**: `L_pre(1..40)` rises monotonically from `11` to `69`. All six saturated-tail cycle heads after `m_12` (`o in {16, 20, 24, 29, 34, 39}`) land at `L_res = (1, 2, 4, 3, 2, 3) <= 4`, and the sign biconditional `D_o = 25 <=> Delta L_res(o) > 0` holds `31/31` across `9 <= o <= 39`.

## Files

- `main.pdf` — 3-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h145.png` — Two-panel 240 DPI summary figure (byte-identical from v1.0.2).
- `verify_h145.py` — Pure standard-library exact binary-splitting rational verifier with strict CLI guard, `--tail-only`, and `--negative` trap.
- `CITATION.cff` — Citation metadata (Concept DOI `10.5281/zenodo.25537552`).
- `CHANGELOG.md` — Summary of v1.0.3, v1.0.2, and v1.0.1 post-release review revisions.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

```bash
python3 -I -S -B verify_h145.py              # Full Checks 1-5 (not re-run in v1.0.3; v1.0.0 dual-mode PASS)
python3 -I -S -B verify_h145.py --tail-only  # Checks 3-5 exact arithmetic (3/3 PASSED in v1.0.3)
python3 -I -S -B -O verify_h145.py --tail-only
python3 -I -S -B verify_h145.py --negative   # Mutates o=40 cmax_res 1983->1982 (exits 1)
python3 -I -S -B verify_h145.py --bogus      # Unknown flag guard (stderr usage, exits 2)
```

Expected final line for full run: `SUMMARY: 5/5 checks PASSED`. Expected final line for `--tail-only`: `SUMMARY: 3/3 checks PASSED`.

## Acknowledgments

The author thanks F. Hausdorff and J.-G. Liu & R. L. Pego for the classical and modern moment-sequence results on which this note builds.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25606174
