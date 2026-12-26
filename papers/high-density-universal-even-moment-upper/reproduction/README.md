# High-Density Universal Even-Moment Upper Envelope on Asymmetric Supports [-L, M]

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Manuscript PDF: `high_density_universal_even_upper_v1.0.0.pdf` (2 pages, A4)
Source: `paper.tex`, `raw/make_fig1.py`, `raw/fig1.png`
Exact Rational Verifier: `verify_high_density_upper.py`

## Verification

```bash
python3 -I -B verify_high_density_upper.py
python3 -O verify_high_density_upper.py
python3 -I -B verify_high_density_upper.py --negative
```

The first two commands produce byte-identical exact rational (`fractions.Fraction`) output and exit `0`. The third command perturbs a dual coefficient by `-1/1000` and exits `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469499
