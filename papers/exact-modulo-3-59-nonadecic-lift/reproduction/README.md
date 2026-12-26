# MOD14130386091738734504764811067-NONADECIC

Version 1.0.1 — Exact modulo $3^{59}$ nonadecic lift of the algebraic generating series $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$, opening the nonadecic window with block size upgraded to $B = 3^{13}$.

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig1_nonadecic_3p59.pdf`, `paper/generate_fig.py`
- `verification/verify_mod14130386091738734504764811067_nonadecic.py` (pure Python stdlib: `fractions`, `math`, `sys`)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod14130386091738734504764811067_nonadecic.py
python3 -I -B -O verification/verify_mod14130386091738734504764811067_nonadecic.py
python3 -I -B verification/verify_mod14130386091738734504764811067_nonadecic.py --mutate 1
python3 -I -B verification/verify_mod14130386091738734504764811067_nonadecic.py --mutate 2
python3 -I -B verification/verify_mod14130386091738734504764811067_nonadecic.py --mutate 3
python3 -I -B verification/verify_mod14130386091738734504764811067_nonadecic.py --negative
```
Expected: `passed=97 failed=0`, identical output under both normal and optimized modes (0-byte diff, stdout SHA-256 `843bfe67488bbe75890b73808c093917d2acda62ee62d5aebaaa93858df688bd`). Perturbation flags `--mutate {1,2,3}` and `--negative` exit with code `1`; invalid arguments exit with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25539731

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620594
