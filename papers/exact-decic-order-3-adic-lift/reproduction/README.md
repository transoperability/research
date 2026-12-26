# Exact Decic-Order 3-Adic Lift at Modulus 3^32

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
**Status:** Preprint archive  
**Modulus:** `3^32 = 1,853,020,188,851,841` (delta `3^29 = 68,630,377,364,883`)

## Contents
- `paper/main.tex` — LaTeX source (3-page A4 manuscript)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_decic_3p32.pdf` — 2-panel vector figure (ablation breakdown and twin repunit tower)
- `verification/verify_mod1853020188851841_decic.py` — Pure standard-library dual-mode verifier (`64/64 PASS`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod1853020188851841_decic.py
python3 -I -B -O verification/verify_mod1853020188851841_decic.py
```
Both runs produce identical byte-for-byte output (`64/64 PASS, 0 FAIL`) using only Python standard library integer and `Fraction` arithmetic.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25481924
