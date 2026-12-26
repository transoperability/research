# Closed-Form Operating-Window Optima for Compensated LGADs under Exponential Removal

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY / www.transoperability.com · www.transoperability.org / ORCID 0009-0007-6512-3326
Version: 1.0.2 (December 25, 2026)
Concept DOI: `doi:10.5281/zenodo.25615066`
Previous version (1.0.0): `doi:10.5281/zenodo.25615067`

## Contents
- `main.tex`: LaTeX manuscript source.
- `fig_lgad_window.pdf`: Two-panel vector figure of optimal operating-window trajectories and model fluence gains.
- `compensated_lgad_window_1.0.2.pdf`: Compiled PDF (byte-identical to standalone PDF).
- `compensated_lgad_window_checks.py`: Exact rational verifier (16/16 gates, `--negative`, `--mutate 1..4`).
- `compensated_lgad_window_replay.py`: Replay verifier (8/8 checks, canonical digest `de36ece0b0d4810283d449d504891bac8d3b847bfc6b874bf33d8ea29a14c1d5`).
- `check_independent_compensated_lgad_window.py`: Independent exact checker.
- `CompensatedLGADWindow.lean`: Lean 4 core integer identities and power comparisons (no Mathlib, no `sorry`, no `native_decide`; check with `lean CompensatedLGADWindow.lean`).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksums of all package files.

## Verification
```bash
python3 -I -S -B -W error compensated_lgad_window_checks.py
python3 -I -S -B -O -W error compensated_lgad_window_checks.py
python3 -I -S -B -W error compensated_lgad_window_replay.py
python3 -I -S -B -O -W error compensated_lgad_window_replay.py
python3 -I -S -B -W error check_independent_compensated_lgad_window.py
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25615066
Previous version (1.0.0): https://doi.org/10.5281/zenodo.25615067

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627246
