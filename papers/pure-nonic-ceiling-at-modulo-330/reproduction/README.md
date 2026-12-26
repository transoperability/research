# Pure-Nonic Ceiling at Modulo 3^30

Preprint archive, version 1.0.0 (December 20, 2026).

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com · https://www.transoperability.org

## Contents

- `paper/MOD205891132094649_NONIC_1.0.0.pdf` — 3-page A4 manuscript
- `paper/MOD205891132094649_NONIC_1.0.0.tex` — LaTeX source
- `paper/fig_mod205891132094649_nonic.pdf` — 2-panel vector figure
- `verification/verify_mod205891132094649_nonic.py` — read-only pure standard-library verifier (64/64 checks)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
python3 -I -B verification/verify_mod205891132094649_nonic.py
python3 -I -B -O verification/verify_mod205891132094649_nonic.py
```

Both invocations produce byte-identical stdout (`64/64 PASS`) using only the
Python standard library (`fractions`, `sys`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25428292
