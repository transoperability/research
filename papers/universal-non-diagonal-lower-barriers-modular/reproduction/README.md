# Universal Non-Diagonal Lower Barriers, Modular-Collision Jumps Above 1/2, and the 1/4-to-1/2 Dichotomy on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID 0009-0007-6512-3326)  
**Version:** 1.0.1  
**Previous version:** `doi:10.5281/zenodo.25467349`  
**License:** CC-BY-4.0  
**DOI (placeholder):** `10.5281/zenodo.25485057`

## Contents
- `main.pdf` — Compiled 8-page manuscript (A4, 0 warnings, 0 overfull boxes, 379778 bytes, SHA-256 `3a02055bfbd0de887af0813adc158c1c626d4ecedf8684b41fbba2b3cf17dbd0`).
- `main.tex` — Complete LaTeX source with 33 references.
- `fig_nondiagbarrier.pdf` — Two-panel vector figure (modular-collision jumps above 1/2 and 1/4-to-1/2 dichotomy; byte-identical to Version 1.0.0).
- `verify_nondiagbarrier.py` — Standalone pure-stdlib exact rational verifier (`fractions.Fraction`, `sys` only; zero floats; zero `assert`s; 431 checks; byte-identical to Version 1.0.0).
- `CITATION.cff` — Machine-readable citation metadata (Version 1.0.1).
- `RUN_RECORD.txt` — Exact verification command outputs, dual-mode diff, negative control output, and PDF build record.
- `SHA256SUMS.txt` — SHA-256 digests of the 7 payload files in this bundle.

## Reproducibility
```bash
python3 -I -S -B verify_nondiagbarrier.py
python3 -I -S -B -O verify_nondiagbarrier.py
python3 -I -S -B verify_nondiagbarrier.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25485057
