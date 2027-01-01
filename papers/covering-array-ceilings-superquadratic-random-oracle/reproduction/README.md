# Covering-Array Ceilings for Superquadratic Random-Oracle Quantum Speedups

Version: `1.0.1`
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Website: https://www.transoperability.com
Keywords: quantum query complexity, random oracle model, covering arrays, dual adversary method, binomial moments, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents
- `paper/main.tex` — LaTeX source of the manuscript (two-column A4).
- `paper/main.pdf` — Compiled PDF manuscript (5 pages, A4).
- `verify_random_oracle_ceiling.py` — Standalone verification script (pure Python stdlib, zero external dependencies; runs from the top-level directory with no arguments). Uses exact integer/rational arithmetic for T1, T2 peak checks, T3, T4, and T5, and IEEE-754 floats (relative slack >= 3e-3) for the exhaustive finite scan and analytic tail check in T2b.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verify_random_oracle_ceiling.py
python3 -I -B -O verify_random_oracle_ceiling.py
python3 -I -B verify_random_oracle_ceiling.py --negative 1   # expected exit code 1
python3 -I -B verify_random_oracle_ceiling.py --negative 2   # expected exit code 1
python3 -I -B verify_random_oracle_ceiling.py --negative 3   # expected exit code 1
python3 -I -B verify_random_oracle_ceiling.py --negative 4   # expected exit code 1
```
Expected result: `ALL_CHECKS=PASS`, exit code `0`, identical stdout under `-I -B` and `-O -I -B` (including `T2B_CEILINGS=PASS bal_max=2.4904e-05 unopt_max=1.0233e-06`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856644
