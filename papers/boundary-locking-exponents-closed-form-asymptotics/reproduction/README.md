# Boundary-Locking Exponents and Closed-Form Asymptotics of the Stretched-Exponential Peak Variance Family

Concept family: `SELF-24961794-H118`
Version: `1.0.4`
Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326), B2AGI - TRANSOPERABILITY
Websites: https://www.transoperability.com/ | https://www.transoperability.org/

## Files
- `SELF-24961794-H118_v1.0.4.pdf`: Compiled 3-page A4 manuscript PDF (pdfTeX 3.141592653-2.6-1.40.24).
- `paper.tex`: Complete LaTeX source.
- `verify_boundary_locking_exponent.py`: Pure standard-library exact rational verifier (`fractions.Fraction`, `sys`; zero floats, zero asserts).
- `out_norm.txt`, `out_opt.txt`: Captured standard (`-I -B`) and optimized (`-O -I -B`) verification outputs (`DIFF_BYTES=0`).
- `raw/make_fig1.py`: Script that generates `raw/fig1_boundary_locking_exponent.png` (300 DPI).
- `raw/fig1_boundary_locking_exponent.png`: Figure 1 image.
- `RUN_RECORD.txt`: Exact verification run log and AST import audit.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Release history.
- `SHA256SUMS`: SHA-256 digests for all packaged companion files.

## Reproduction
```bash
python3 -I -B verify_boundary_locking_exponent.py
python3 -O -I -B verify_boundary_locking_exponent.py
python3 -I -B verify_boundary_locking_exponent.py --negative
python3 raw/make_fig1.py
```

Previous public version DOIs:
- v1.0.3: https://doi.org/10.5281/zenodo.25555854
- v1.0.2: https://doi.org/10.5281/zenodo.25544562
- v1.0.1: https://doi.org/10.5281/zenodo.25510525
Concept DOI: https://doi.org/10.5281/zenodo.25472840

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613364
