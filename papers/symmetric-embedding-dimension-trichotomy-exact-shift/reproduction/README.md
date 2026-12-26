# The Symmetric Embedding-Dimension Trichotomy

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0  
**DOI:** `10.5281/zenodo.25455521`  
**Previous version:** `10.5281/zenodo.25454905`

## Contents

- `symembdrop_1.0.0.pdf` — Compiled manuscript (A4, `pdflatex`).
- `main.tex` — Complete LaTeX source.
- `fig_symembdrop.pdf` — Vector figure (2 panels: embedding-dimension trichotomy and three-run AP decomposition).
- `verify_symembdrop.py` — Standalone pure-integer and exact-rational (`fractions.Fraction`) verifier.
- `CITATION.cff` — Citation metadata (CC-BY-4.0).
- `SHA256SUMS` — SHA-256 checksums of all package files.

## Reproducibility

Run the exact verifier with zero external dependencies (Python 3.9+):

```bash
python3 -I -S -B verify_symembdrop.py
python3 -I -S -B -O verify_symembdrop.py
python3 -I -S -B verify_symembdrop.py --negative   # exits with code 2
```

Verify archive integrity:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25455521
