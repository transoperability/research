# Rational Interior-Boundary Three-Point Laws and Exact Dual Certificates Below the Kink-Contact Threshold on [0,1]

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.0 (19 December 2026)

## Contents
- `SELF-24961794-H51_1.0.1.pdf`: 2-page A4 manuscript
- `paper.tex`: LaTeX source
- `interior_right_dual.pdf` / `make_figure.py`: Figure 1 vector asset and generator
- `verify_mmv_interior_right.py`: Pure `fractions.Fraction` verifier (zero floats, zero divisions)
- `out_norm.txt` / `out_opt.txt`: Identical dual-mode outputs (`-I -B` and `-I -B -O`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verify_mmv_interior_right.py
python3 -I -B -O verify_mmv_interior_right.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25405741
