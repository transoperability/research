# Sequence Span and Calendar Ambiguity on Radiocarbon Calibration Plateaus

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), https://www.transoperability.com/ · https://transoperability.org/ · ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (Version 1.0.2).
- `raw/intcal20.14c`
- `verification/PlateauBenchmarkLiterals.lean`
- `verification/PlateauIdentifiability.lean`
- `verification/mapping_historia_plateau.md`
- `verification/plateau-benchmark-axioms_20261201.log`
- `verification/replay_plateau_binding_20261201.py`
- `verification/verify_historia_plateau_v1.py`
- `verification/verify_sharp_residual_bound.py`
- `witnesses/historia_plateau_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_sharp_residual_bound.py`
- `python3 -I verification/verify_historia_plateau_v1.py`
- `python3 -I -B verification/replay_plateau_binding_20261201.py`
- `lean verification/PlateauIdentifiability.lean` (certifies the earlier 4*n*eta*(M+eta) bound)

This archive accompanies version 1.0.2 of the paper, https://doi.org/10.5281/zenodo.25217153.
