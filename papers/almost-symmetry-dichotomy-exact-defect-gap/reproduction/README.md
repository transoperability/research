# Almost-Symmetry Dichotomy, Exact Defect Gap, and Type-4 Inversion for <x, x-d, x-1, x+1>

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents
- `paper/main.tex` — Complete LaTeX manuscript (US Letter, 4 pages).
- `paper/main.pdf` — Compiled PDF document.
- `verification/verify_self_w2_p01_oq61.py` — Pure-integer standard-library verification script (`sys` only; zero floating-point arithmetic, zero division/modulo operators, zero `assert` statements).
- `SHA256SUMS.txt` — SHA-256 manifest for all files in the package.

## Reproduction
```bash
python3 -I -B verification/verify_self_w2_p01_oq61.py
python3 -I -B -O verification/verify_self_w2_p01_oq61.py
python3 -I -B verification/verify_self_w2_p01_oq61.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467709
