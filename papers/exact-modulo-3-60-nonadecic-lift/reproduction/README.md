# MOD42391158275216203514294433201-NONADECIC

Exact modulo $3^{60}$ nonadecic lift of $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$, closing the second level of the nonadecic window with shifted precision $h - 3 = 57$ and $B = 3^{13}$ stability certified through $3^{63}$.

## Contents
- `paper/main.tex`, `paper/main.pdf` (5 pp., A4)
- `paper/generate_fig.py`, `paper/fig1_nonadecic_3p60.pdf`
- `verification/verify_mod42391158275216203514294433201_nonadecic.py` (pure Python stdlib: `fractions`, `math`, `sys`)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Verification
Full verification (95 exact checks; the direct $B = 3^{13}$ inversion loop dominates runtime):
```bash
python3 -I -B verification/verify_mod42391158275216203514294433201_nonadecic.py
python3 -I -B -O verification/verify_mod42391158275216203514294433201_nonadecic.py
```
Expected: `passed=95 failed=0`, identical output under both modes (0-byte diff).

Fast replay skipping the direct $B = 3^{13}$ block (48 exact checks):
```bash
python3 -I -B verification/verify_mod42391158275216203514294433201_nonadecic.py --skip-b
python3 -I -B -O verification/verify_mod42391158275216203514294433201_nonadecic.py --skip-b
```
Expected: `passed=48 failed=0`.

Built-in mutation and CLI controls:
- `--mutate 1` (or `--negative`): perturbs `c19_mod_D` by `+1`, exits with code `1`.
- `--mutate 2`: perturbs `octadecic_only_mismatches` from `50` to `49`, exits with code `1`.
- `--mutate 3` (full mode only; rejected with `--skip-b` exit `2`): perturbs `B13_BS1_mod_3p60` by `+1`, exits with code `1`.
- Unknown argument (e.g., `--bogus`): exits with code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25541855
Prior release (v1.0.0): https://doi.org/10.5281/zenodo.25541856

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612396
