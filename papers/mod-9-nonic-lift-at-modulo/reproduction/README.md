# Mod-9 Nonic Lift at Modulo 3^29

Preprint archive, version 1.0.0 (December 20, 2026).

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com · https://www.transoperability.org

## Contents

- `paper/MOD68630377364883_NONIC_1.0.0.pdf` — 3-page A4 manuscript
- `paper/MOD68630377364883_NONIC_1.0.0.tex` — LaTeX source
- `paper/fig_mod68630377364883_nonic.pdf` — 2-panel vector figure
- `verification/verify_mod68630377364883_nonic.py` — read-only pure standard-library verifier (61/61 checks)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
python3 -I -B verification/verify_mod68630377364883_nonic.py
python3 -I -B -O verification/verify_mod68630377364883_nonic.py
```

Both invocations produce byte-identical stdout (`61/61 PASS`) using only the
Python standard library (`fractions`, `sys`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25427208
