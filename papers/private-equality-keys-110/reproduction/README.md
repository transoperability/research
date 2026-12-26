# Exactly 110 Shared Key States for Perfectly Private Equality on Ten Inputs

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/BudgetArithmetic.lean`
- `verification/check_independent.py`
- `verification/verify.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify.py`
- `lean -DwarningAsError=true verification/BudgetArithmetic.lean`
- `python3 -I -B -O verification/check_independent.py`
