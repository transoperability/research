# Improved lower bounds on the Shannon capacities of C15, C19, and C23

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (version `1.0.3`).
- `paper/main.tex` — LaTeX source.
- `raw/c5_2_ge6.cnf`
- `raw/c5_2_ge6.lrat`
- `raw/c7_2_ge11.cnf`
- `raw/c7_2_ge11.lrat`
- `verification/verify_shannon_20261201.py`
- `verification/verify_c23_monotonicity_and_decimals.py`
- `witnesses/Substitutions_bpz.lean.txt`
- `witnesses/TerminalCodes_bpz.lean.txt`
- `witnesses/c15_4_witness.json`
- `witnesses/c19_4_witness.json`
- `witnesses/c23_4_witness.json`
- `witnesses/dag_C15.json`
- `witnesses/dag_C19.json`
- `witnesses/dag_C23.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_c23_monotonicity_and_decimals.py`
- `python3 -I -B -O verification/verify_c23_monotonicity_and_decimals.py`
- `python3 -I -B verification/verify_shannon_20261201.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25396436
