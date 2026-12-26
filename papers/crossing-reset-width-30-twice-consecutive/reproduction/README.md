# Crossing Reset Width 30 Twice, Consecutive Period-121 Blocks, and Fifteen Pre-Jump Drops through Order 4294

**Author:** Henry Chan Jung (`0009-0007-6512-3326`), B2AGI · TRANSOPERABILITY  
**Version:** 1.0.0  
**Date:** 2026-12-22  

## Contents

- `main.pdf` — Typeset manuscript (3 pages, A4)
- `main.tex` — LaTeX source
- `fig1_h165.png` — Window-width and macro-block evolution figure (`o = 1..181`, `6 <= m <= 4294`)
- `verify_h165.py` — Pure standard-library exact rational verifier (dual-mode compatible, zero floating-point arithmetic, zero `assert` statements)
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 checksums for package files

## Verification

Run the exact verifier in both standard and optimized isolated modes:

```bash
python3 -I -S -B verify_h165.py
python3 -I -B -O verify_h165.py
```

Expected result: `SUMMARY: 5/5 checks PASSED` with byte-identical stdout across both modes.

## Scope

Check 1 certifies outer positive brackets (`c_min - 1`, `c_max + 1`) and interior nonpositive probe points (`c_min`, `c_max`, midpoint) at every exact jump pair `(m_o - 1, m_o)` for `1 <= o <= 181`. Check 2 certifies next-gap clearance at `k + 1` at left/mid/right of each active window and exhaustively checks the start boundary `m = 6`. Intermediate non-jump orders are not exhaustively scanned by `verify_h165.py` and are stated separately as Conjecture 4 in the manuscript.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25512789
