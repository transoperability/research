# Fourth-Cycle Confirmation of Super-Period 97 at Order 592, 19-for-19 Sign-Biconditional Feedback, and the Reset Lengths (4, 1, 2, 4, 6) at the Block Boundaries

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Version:** 1.0.2
**Concept DOI:** `10.5281/zenodo.25535896`
**Previous version (v1.0.0):** `10.5281/zenodo.25535897`
**License:** CC-BY-4.0

## Overview

This revision (v1.0.2, following v1.0.1) addresses findings from post-release review of v1.0.0: it replaces the unproved Corollary 1 prediction with a verified Remark recording the exact continuation `o=29..32` (`m=616, 641, 665, 689`), corrects the "rising trough sequence (1,2,4,6)" wording throughout (since `L_res(28)=6` is not a local minimum and `L_res(12)=4`), and aligns the stated scope of Theorem 1, the Abstract, Table 2, and `verify_h141.py` labels with the 57 orders actually evaluated by checks 1–2 (`m=6` full `[8,16]` plus the 28 pre-jump/reset pairs at sampled `c`).

Key checks in `verify_h141.py` (pure stdlib `fractions.Fraction`, `math.comb`, `sys`, zero floats):

1. **28 Transition Windows & 29 Plateau Offsets (`m=6` and 28 jump pairs, 57 orders)**: Outer brackets, endpoints, midpoint, and sampled next-gap clearance. Orders between jumps, full window interiors, and maximality of `k*(m)` are not certified by this script.
2. **Four-Cycle Super-Period-97 Confirmation**: Four consecutive blocks `(25, 24, 24, 24)` linking `m_12=204, m_16=301, m_20=398, m_24=495, m_28=592` (block slope `198/97`, tail slope `941/461`).
3. **19/19 Sign Biconditional & Block-Boundary Reset Lengths `(4,1,2,4,6)`**: `L_pre(1..28)` non-decreasing from `11` to `56`; reset lengths at `m_12, m_16, m_20, m_24, m_28` are `(4,1,2,4,6)`.
4. **Continuation `o=29..32` (Remark 1, check 6)**: Exact rational check at `m_29=616, m_30=641, m_31=665, m_32=689` (`L_res = (3,11,10,9)`, `(D_28..D_31) = (24,25,24,24)`).

## Files

- `main.pdf` — 3-page A4 typeset manuscript.
- `main.tex` — LaTeX source (`extarticle`, 9pt A4).
- `fig1_h141.png` — Two-panel 300 DPI summary figure (unchanged from v1.0.0; clarified in caption).
- `verify_h141.py` — Pure standard-library exact binary-splitting rational verifier (6/6 checks).
- `CITATION.cff` — Citation metadata (placeholder DOI until version deposit).
- `CHANGELOG.md` — Summary of v1.0.1 and v1.0.2 post-release review revisions.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run the verifier in both standard and optimized isolated modes (zero writes):

```bash
python3 -I -S -B verify_h141.py
python3 -I -B -O verify_h141.py
```

Expected final line: `SUMMARY: 6/6 checks PASSED`.

Negative controls (widened window `[1321, 1328]` and `k+1=1203` at `m=592`):

```bash
python3 -I -B verify_h141.py --negative
```

Expected output: `NEGATIVE CONTROLS: 3/3 CAUGHT` (exit code `2`). Unknown CLI arguments are rejected with exit code `2`.

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616762
