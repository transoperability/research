# Residue Extinction and Quadratic Collision Families for Mirror-Only Symmetric First-Order Correlation-Immune Boolean Functions (OEIS A210571)

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/known_60.txt`
- `raw/mitm_61_68.log`
- `verification/LEAN.log`
- `verification/SymCIResidueExtinction.lean`
- `verification/VERIFY.log`
- `verification/indep_theorems.py`
- `verification/mitm_int128.c`
- `verification/replay_counts.py`
- `verification/verify_symci_extinction_exact.py`

## Replay

Run from this folder:

- `python3 -I -B verification/replay_counts.py`
- `lean -DwarningAsError=true verification/SymCIResidueExtinction.lean`
