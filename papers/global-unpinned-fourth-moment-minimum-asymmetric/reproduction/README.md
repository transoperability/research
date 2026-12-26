# Global Unpinned Fourth-Moment Minimum on Asymmetric Supports [-L, M]

Version 1.0.1 (21 December 2026)
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)

## Contents

- `SELF-24961794-H106_v1.0.1.pdf`: compiled 2-page A4 manuscript.
- `paper.tex`: LaTeX source file.
- `fig1_global_asym_min.png`: 300 DPI dual-panel Figure 1.
- `raw/make_fig1.py`: reproducible figure generator (`pathlib.Path`, `numpy`, `matplotlib`).
- `verify_global_asym_min.py`: pure-stdlib exact rational verifier (`fractions.Fraction`, `sys`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification

```bash
python3 -I -B verify_global_asym_min.py
python3 -O verify_global_asym_min.py
python3 -I -B verify_global_asym_min.py --negative
```

The first two commands produce byte-identical output and exit with status 0 (`SUMMARY=6/6`). The third command executes the negative control (`P_asym(-3/2) < 0` outside `[-1, 2]`) and exits with status 1.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25480514
