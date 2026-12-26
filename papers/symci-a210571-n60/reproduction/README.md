# Symmetric First-Order Correlation-Immune Boolean Functions: completing OEIS A210571 at n=1,2 and extending it to n=60

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/bfile_3_33.txt`
- `raw/c_1_60.txt`
- `raw/indep.log`
- `verification/SymCIArithmetic.lean`
- `verification/VERIFY.log`
- `verification/indep.py`
- `verification/symci.c`
- `verification/verify.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify.py`
- `lean -DwarningAsError=true verification/SymCIArithmetic.lean`
