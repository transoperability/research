# Fractional-inhibition cluster blowups, intra-cluster stability thresholds, and split-spectrum obstruction in competitive threshold-linear networks

**Author:** Henry Chan Jung (`0009-0007-6512-3326`)  
**Version:** 1.0.3 (22 December 2026)

## Contents
- `paper/main.tex` — LaTeX source (US Letter)
- `paper/main.pdf` — Compiled PDF manuscript
- `evidence/verify.py` — Pure-rational (`fractions.Fraction`) point-witness verifier
- `evidence/witnesses.json` — Exact rational witnesses, counterexamples, and sharpness checks
- `SHA256SUMS` — Deterministic SHA-256 manifest
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`

## Reproducibility
```bash
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```
Both runs produce identical output (`0`-byte diff) and match `evidence/witnesses.json`.

Concept record: https://doi.org/10.5281/zenodo.25309392 (previous release: https://doi.org/10.5281/zenodo.25499535)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25554684 (assigned on release)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25554684
