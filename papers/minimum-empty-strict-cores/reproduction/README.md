# Minimum orders of empty strict cores in altruistic hedonic games

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/ahg_strict_core_proof.md`
- `verification/AhgStrictCore.lean`
- `verification/mapping_anthropos_ahg.md`
- `verification/verify_ahg_strict_core_v1.py`
- `verification/verify_isolated_extension_v1.py`
- `witnesses/ahg_strict_core_witnesses.json`

## Replay

Run from this folder:

- `lean verification/AhgStrictCore.lean`
- `python3 -I verification/verify_ahg_strict_core_v1.py`
- `python3 -I -B verification/verify_isolated_extension_v1.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25237086
