# Three-Point Symmetric Design, Robustness Trade-Offs, and Shared Internal-Resistance Uncertainty for Integrated Heat Generation in Multilayer Slabs

Version: 1.0.0 (December 2026)
Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)

## Contents
- `multilayer_slab_heat_design_v1.0.0.pdf`: 6-page A4 manuscript.
- `main.tex`, `fig_heat_slab.pdf`: LaTeX source and 2-panel vector figure.
- `heat_slab_design_checks.py` (`heat_slab_design_checks.out`): 16/16 exact rational Fraction checks (`--mutate N` as two arguments, N in {1,2,3,4,99}).
- `heat_slab_design_replay.py` (`heat_slab_design_replay.out`): 8/8 exact rational replay checks (`--negative`, `--mutate N` for N in {1,2,3,4}).
- `check_independent_heat_slab_design.py` (`check_independent_heat_slab_design.out`): independent checks A-F (`--mutate N` for N in {1,2,3,4}).
- `HeatSlabDesign.lean`: archival Lean 4.35.0 core certificate (8 theorems, no `sorry`, no `native_decide`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Reproducibility
Run each Python 3 script in standard and optimized isolated modes:
```bash
python3 -I -B heat_slab_design_checks.py
python3 -I -B -O heat_slab_design_checks.py
python3 -I -B heat_slab_design_replay.py
python3 -I -B -O heat_slab_design_replay.py
python3 -I -B check_independent_heat_slab_design.py
python3 -I -B -O check_independent_heat_slab_design.py
```
Verify checksums with `sha256sum -c SHA256SUMS.txt`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621243
