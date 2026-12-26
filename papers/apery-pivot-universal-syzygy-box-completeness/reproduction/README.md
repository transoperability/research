# Apéry-Pivot Universal Syzygy-Box Completeness, O(1) Direct Witness Construction, and Sharp Floor Dominance for Arbitrary Numerical Semigroups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.2 (`doi:10.5281/zenodo.25546673`, License: CC-BY-4.0)  
**Previous public version (1.0.1):** `doi:10.5281/zenodo.25511062` (concept record `doi:10.5281/zenodo.25454218`)

## Contents

- `aperypivot_frob_1.0.2.pdf` — Compiled paper PDF.
- `main.tex` — Complete LaTeX source.
- `fig_aperypivot_frob.pdf` — Publication 2-panel vector figure illustrating log-scale box volume compression across $s = 2 \dots 6$ and exact 1-unit sharpness at $V_0^* - 1$.
- `verify_aperypivot_frob.py` — Standalone exact rational verifier (`fractions`, `sys` only; zero floats; zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all release files.

## Reproducing the Exact Rational Verification

```bash
python3 -I -S -B verify_aperypivot_frob.py
python3 -I -S -B -O verify_aperypivot_frob.py
python3 -I -S -B verify_aperypivot_frob.py --negative   # expected exit code 2
```

## Building the PDF

```bash
pdflatex main.tex
pdflatex main.tex
pdflatex main.tex
```

Previous public version (1.0.1): https://doi.org/10.5281/zenodo.25511062

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546673
