# MOD4710128697246244834921603689-OCTADECIC (v1.0.1)

Exact modulo $3^{58}$ octadecic lift of the algebraic generating series $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$, closing the three-level pure-octadecic window $3^{56}$--$3^{58}$.

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig1_octadecic_3p58.pdf`, `paper/generate_fig.py`
- `verification/verify_mod4710128697246244834921603689_octadecic.py` (pure Python stdlib: `fractions`, `math`, `sys`)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod4710128697246244834921603689_octadecic.py
python3 -I -B -O verification/verify_mod4710128697246244834921603689_octadecic.py
```
Expected: `passed=95 failed=0`, identical output under both modes (0-byte diff).

Negative controls (all expect exit code `1`):
```bash
python3 -I -B verification/verify_mod4710128697246244834921603689_octadecic.py --mutate 1
python3 -I -B verification/verify_mod4710128697246244834921603689_octadecic.py --mutate 2
python3 -I -B verification/verify_mod4710128697246244834921603689_octadecic.py --mutate 3
```
Unknown or out-of-range arguments exit with code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25541973
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25541974

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623846
