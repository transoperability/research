# Characteristic-Two Obstructions for Three-Qubit 14-CNOT Patterns

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
**Version:** 1.0.0
**Date:** 2027-01-01
**Web:** https://www.transoperability.com

## Contents
- `paper/main.tex` — LaTeX source (A4)
- `paper/main.pdf` — Compiled PDF
- `verification/verify_cnot3q_mod2_obstruction.py` — Pure-integer Python stdlib verifier (deterministic under `-I -B` and `-O -I -B`, supports `--negative 1..4`)
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`

## Reproducing
```bash
python3 -I -B verification/verify_cnot3q_mod2_obstruction.py
python3 -I -B -O verification/verify_cnot3q_mod2_obstruction.py
python3 -I -B verification/verify_cnot3q_mod2_obstruction.py --negative 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25867894
