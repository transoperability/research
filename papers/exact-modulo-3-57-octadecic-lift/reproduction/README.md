# MOD1570042899082081611640534563-OCTADECIC

Exact modulo $3^{57}$ octadecic lift of the algebraic generating series $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$, advancing the three-level pure-octadecic window $3^{56}$--$3^{58}$.

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig1_octadecic_3p57.pdf`, `paper/generate_fig.py`
- `verification/verify_mod1570042899082081611640534563_octadecic.py` (pure Python stdlib: `fractions`, `math`, `sys`)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod1570042899082081611640534563_octadecic.py
python3 -I -B -O verification/verify_mod1570042899082081611640534563_octadecic.py
python3 -I -B verification/verify_mod1570042899082081611640534563_octadecic.py --negative 1
python3 -I -B verification/verify_mod1570042899082081611640534563_octadecic.py --negative 2
python3 -I -B verification/verify_mod1570042899082081611640534563_octadecic.py --negative 3
```
Expected: `passed=89 failed=0` (exit code `0`) with identical output under both normal and optimized modes (0-byte diff), and `passed=88 failed=1` (exit code `1`) for each mutation flag `--negative {1,2,3}` (alias `--mutate {1,2,3}`). Unrecognized arguments exit with code `2`. Expected runtime per run is approximately 2--4 minutes depending on CPU load.

Concept DOI: https://doi.org/10.5281/zenodo.25540397
Previous release (v1.0.0): https://doi.org/10.5281/zenodo.25540398

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620865
