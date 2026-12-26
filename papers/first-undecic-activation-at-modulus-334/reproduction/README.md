# First Undecic Activation at Modulus 3^34

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
**Status:** Preprint archive  
**Modulus:** `3^34 = 16,677,181,699,666,569` (delta `3^31 = 617,673,396,283,947`)

## Contents
- `paper/main.tex` — LaTeX source (3-page A4 manuscript)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_undecic_3p34.pdf` — 2-panel vector figure (onset class inversion and twin repunit tower)
- `verification/verify_mod16677181699666569_undecic.py` — Pure standard-library dual-mode verifier (`67/67 PASS`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod16677181699666569_undecic.py
python3 -I -B -O verification/verify_mod16677181699666569_undecic.py
```
Both runs produce identical byte-for-byte output (`67/67 PASS, 0 FAIL`) using only Python standard library integer and `Fraction` arithmetic.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25431439
