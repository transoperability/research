# Strong popularity separates fractional and modified fractional hedonic games

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/mfhg_n10_solver.log`
- `verification/verify_mfhg_grand_n10.py`
- `verification/verify_mfhg_separation.py`
- `witnesses/witnesses_and_stats.json`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_mfhg_separation.py` (reads `witnesses/witnesses_and_stats.json` relative to the archive root)
- `python3 -I -B -O verification/verify_mfhg_grand_n10.py` (pure-integer zero-dependency verifier for $K_4,K_6$ controls, exact $n=4$ exclusion, $P_3$ fixed comparisons, and archived `raw/mfhg_n10_solver.log`; optional OR-Tools CP-SAT generator in `raw/generate_mfhg_grand_n10_cpsat.py`)
- `python3 -I -B -O verification/verify_mfhg_comparisons.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25395112
