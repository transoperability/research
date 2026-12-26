# Recursive teaching in VC dimension two

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.3`).
- `paper/main.tex` — LaTeX source (`1.0.3`).
- `verification/ParityCollapse.lean`
- `verification/RTD_LOCAL_PARITY_LEAN_v1.0.zip`
- `verification/RTD_REPLAY_v1.1.zip`
- `verification/TwinFront.lean`
- `verification/control_no_side.py`
- `verification/locus_16row_control.py`
- `verification/parity_exact_locus_audit.py`
- `verification/parity_exact_structure.py`
- `verification/triangle_parity.py`
- `verification/twin-front-replay-v1.1.txt`

## Replay

Run from this folder (identical stdout under `python3 -I -B` and `python3 -I -B -O`):

- `python3 -I -B verification/triangle_parity.py`
- `python3 -I -B verification/control_no_side.py`
- `python3 -I -B verification/locus_16row_control.py`
- `python3 -I -B verification/parity_exact_locus_audit.py`
- `python3 -I -B verification/parity_exact_structure.py`

Note on `ALL-EQUAL` terminology in the two exact-locus scripts: `parity_exact_locus_audit.py` tests both `ALL-EQUAL` (requiring *every* nonzero triple in `{0,1}^3 \ {000}` to be monochromatic, which has `0` solutions) and `ALL-EQUAL-SUBSET` (requiring the monochromatic subset `R` to exclude `000` and cover all 4 patterns on every pair, which has `24` solutions identical to `EXACT-LOCUS` and matches `parity_exact_structure.py`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25533279
