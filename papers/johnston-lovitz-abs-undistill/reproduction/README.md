# Sharper Eigenvalue-Ratio Thresholds and Dual-Cone Ceilings for Absolutely Undistillable NPT States

Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.2 (23 December 2026) · Preprint (Zenodo DOI pending)

## Contents

- `paper/main.pdf`, `paper/main.tex`: Manuscript and LaTeX source.
- `proof_files/JohnstonLovitz261234897AbsUndistill.lean`: Pure `Init` Lean 4.35.0 source (`lean` binary is not installed in the local packaging environment).
- `verification/verify_johnston_lovitz_2612_34897_abs_undistill.py`: Exact rational Python 3.9+ verifier (read-only, stdlib only, dual-mode `-I -S -B -W error` and `-O`, plus `--negative` suite).
- `verification/verify_johnston_lovitz_2612_34897_abs_undistill.c`: Float-free ISO C99 companion verifier (`-std=c99 -Wall -Wextra -Werror -O2`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error verification/verify_johnston_lovitz_2612_34897_abs_undistill.py
python3 -I -S -B -O -W error verification/verify_johnston_lovitz_2612_34897_abs_undistill.py
python3 -I -S -B -W error verification/verify_johnston_lovitz_2612_34897_abs_undistill.py --negative
cc -std=c99 -Wall -Wextra -Werror -O2 verification/verify_johnston_lovitz_2612_34897_abs_undistill.c -o /tmp/verify_jl && /tmp/verify_jl
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25555455

- Additional polynomial certificate verifier: `python3 -I -S -B -W error verification/verify_all_d_dominance.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613332
