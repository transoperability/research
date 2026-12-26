# One Visibility Number Does Not Decide a Bell Violation: Phase Damping and a Correlation Family

Version: `1.0.0`
Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)
DOI: `10.5281/zenodo.25535433`

## Contents
- `INTAKE-HARV-2330_1.0.0.pdf`: Compiled A4 manuscript (5 pages).
- `paper.tex`: LaTeX source (`lmodern`, `amsmath`, `amssymb`, `amsthm`, `booktabs`, `graphicx`, `geometry`, `microtype`, `hyperref`).
- `fig1_bell_visibility.pdf`: Two-panel vector figure comparing phase damping vs. isotropic visibility and plotting $t^*(q)$.
- `verify_bell_visibility.py`: Pure standard-library exact-rational verifier (`fractions.Fraction`, `sys`; zero floats, zero asserts, read-and-print only).
- `raw/make_fig1.py`: Figure generation script (not executed by the verifier).
- `CITATION.cff`: Citation metadata (`type: article`, no `date-released`).
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.txt`: Recorded command outputs and checks.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Verification
```bash
python3 -I -B verify_bell_visibility.py
python3 -I -B -O verify_bell_visibility.py
python3 -I -B verify_bell_visibility.py --negative
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25535433
