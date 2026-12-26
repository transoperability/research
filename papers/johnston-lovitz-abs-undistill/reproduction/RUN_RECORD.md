# Verification Run Record (1.0.0)

- Build date: 2026-12-23 (KST)
- `pdflatex`: 3-pass compilation recorded below.
- Python 3 exact rational verifier (`verification/verify_johnston_lovitz_2612_34897_abs_undistill.py`):
  - Dual-mode `-I -S -B -W error` vs `-I -S -B -O -W error`: identical stdout, empty stderr, exit `0`, `AST_6ZERO=0/0/0/0/0/0`, `TOTAL_FNV1A_64=4756e02f186f2f87`.
  - Negative control `--negative`: `NEGATIVE_SUITE: 4/4 CAUGHT`, exit `1`.
- ISO C99 verifier (`verification/verify_johnston_lovitz_2612_34897_abs_undistill.c`):
  - Compiled with `gcc -std=c99 -Wall -Wextra -Werror -O2`, exit `0`, `TOTAL_FNV1A_64=4756e02f186f2f87`.
- Lean 4.35.0 (`proof_files/JohnstonLovitz261234897AbsUndistill.lean`):
  - Included for independent replay; `lean` binary is not installed in the local packaging environment.
- Archive hygiene: single root `SHA256SUMS`, zero `.pyc`, standalone PDF byte-identical to `paper/main.pdf`, header comments free of internal seat/role identifiers.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25555455
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Version 1.0.2 Post-Release Review Checks

- `verification/verify_all_d_dominance.py`: dual-mode (`-I -S -B -W error` == `-O`) exit `0/0`, empty stderr, stdout SHA-256 `d3e6e2df291d4d52c6a1f61a0e055716efaba4cc88873abc0be271b6da80c668`, `--negative` exit `1`.
- `verification/verify_johnston_lovitz_2612_34897_abs_undistill.py`: unchanged, dual-mode exit `0/0`, `TOTAL_FNV1A_64=4756e02f186f2f87`.
- `paper/main.pdf`: 3-pass `pdflatex` on `paper/main.tex` -> 7 pages, A4, exit `0`, zero overfull boxes.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25613332
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
