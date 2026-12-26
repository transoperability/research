# SELF-24763403-H157 (v1.0.0)

**Title:** Quadruple Period 121 Return, Centennial Jump $o=100$, Twin $+1$ Shifted Blocks, Periodic Pre-Jump Drops, and Reset Width 22 Through Order 2359

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Website:** https://www.transoperability.com/
**Date:** December 22, 2026

## Contents

- `main.tex` — LaTeX source of the manuscript.
- `main.pdf` — Compiled 3-page A4 PDF.
- `fig1_h157.png` — Two-panel window-width figure (300 DPI) generated directly from `verify_h157.py`.
- `verify_h157.py` — Pure standard-library exact rational verifier (`fractions.Fraction`, `math.comb`, `sys`; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Reproducing Verification

```bash
python3 -I -S -B verify_h157.py
python3 -I -B -O verify_h157.py
```

Both isolated modes produce byte-identical output passing `5/5` checks.

## Verification Scope

`verify_h157.py` certifies outer positive brackets and interior nonpositive probe points at every exact jump pair $(m_o - 1, m_o)$ for $1 \le o \le 101$ ($6 \le m \le 2359$), sampled next-gap clearance at $k+1$, and the exhaustive start boundary at $m = 6$. Intermediate non-jump orders $m_o < m < m_{o+1}$ are stated explicitly as Conjecture 4 and are not exhaustively scanned by the script.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510150
