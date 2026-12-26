# Two-Sided Rational Quadrature Bounds for Ideal-Solution Osmotic Pressure and Kirchhoff Isochore Extremum Domains (v1.0.0)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)
- **Contents:**
  - `Jung_2026_osmotic-quadrature-bounds_1.0.0.pdf` — 4-page typeset manuscript
  - `main.tex` — LaTeX source
  - `verify_bounds.py` — Pure rational (`fractions.Fraction`) 5-gate verifier (100 rational inputs)
  - `expected.txt` — Reference output of `python3 -I -B verify_bounds.py`
  - `SHA256SUMS` — SHA-256 manifest

## Clean Reproducibility Check
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_bounds.py > out.txt
python3 -I -B -O verify_bounds.py > out_O.txt
diff -u expected.txt out.txt
diff -u expected.txt out_O.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141111
