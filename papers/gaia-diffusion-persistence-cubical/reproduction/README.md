# Corner-vanishing eigenvectors and signed persistence on cubical grids

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/DISCOVERY_v2.md`
- `inputs/SOURCES.md`
- `raw/REPORT.md`
- `raw/REPORT_v2.md`
- `verification/CubicalDiffusion.lean`
- `verification/CubicalDiffusion_v2.lean`
- `verification/REPLAY_LOG_20261203.txt`
- `verification/lean_scope.md`
- `verification/lean_scope_v2.md`
- `verification/verify_cubical_persistence_20261203.py`
- `verification/verify_cubical_persistence_v2.py`
- `verification/verify_cyclotomic_simple_spectrum.py`
- `witnesses/cubical_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin/lean" -DwarningAsError=true verification/CubicalDiffusion_v2.lean`
- `/usr/bin/python3 -I -B -O verification/verify_cubical_persistence_v2.py`
- `/usr/bin/python3 -I -B -O verification/verify_cyclotomic_simple_spectrum.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25314412
