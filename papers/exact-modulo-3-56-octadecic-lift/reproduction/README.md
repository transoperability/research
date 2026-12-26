# MOD523347633027360537213511521-OCTADECIC

Exact modulo $3^{56}$ octadecic lift of the algebraic generating series $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$, opening the three-level pure-octadecic window $3^{56}$–$3^{58}$.

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig1_octadecic_3p56.pdf`, `paper/generate_fig.py`
- `verification/verify_mod523347633027360537213511521_octadecic.py` (pure Python stdlib: `fractions`, `math`, `sys`)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod523347633027360537213511521_octadecic.py
python3 -I -B -O verification/verify_mod523347633027360537213511521_octadecic.py
```
Expected: `passed=88 failed=0`, identical output under both modes (0-byte diff).

Built-in single-mutation and CLI checks:
```bash
python3 -I -B verification/verify_mod523347633027360537213511521_octadecic.py --mutate 1   # rc=1, passed=87 failed=1
python3 -I -B verification/verify_mod523347633027360537213511521_octadecic.py --mutate 2   # rc=1, passed=87 failed=1
python3 -I -B verification/verify_mod523347633027360537213511521_octadecic.py --mutate 3   # rc=1, passed=87 failed=1
python3 -I -B verification/verify_mod523347633027360537213511521_octadecic.py --negative   # rc=1, passed=87 failed=1
python3 -I -B verification/verify_mod523347633027360537213511521_octadecic.py --bogus      # rc=2
```

Concept DOI: https://doi.org/10.5281/zenodo.25542239
Prior release (v1.0.0): https://doi.org/10.5281/zenodo.25542240

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612416
