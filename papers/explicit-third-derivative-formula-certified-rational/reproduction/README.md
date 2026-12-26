# Explicit Third-Derivative Formula for c'''(m) and Certified Rational Interval Enclosure of L''(sqrt(m))

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Version: 1.0.1
Previous public version DOI: doi:10.5281/zenodo.25493266

## Package Contents
- `third_derivative_enclosure_v1.0.1.pdf` — 2-page A4 compiled manuscript
- `paper.tex` — LaTeX source
- `verify_third_derivative_enclosure.py` — Pure standard-library exact rational interval verifier (`fractions.Fraction`, `sys`)
- `raw/make_fig1.py` — Figure 1 generator script
- `raw/fig1_third_derivative_enclosure.png` — 300 DPI dual-panel figure
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS.txt`

## Verification
```bash
python3 -I -S -B -W error verify_third_derivative_enclosure.py
python3 -I -S -B -O -W error verify_third_derivative_enclosure.py
python3 -I -S -B -W error verify_third_derivative_enclosure.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25548970
