# Run Record — rank-two-bounded-ratios-cw7 Version 1.0.2

- **Date:** 2026-12-25
- **Manuscript:** `paper/main.pdf` (7 pp. A4, `391,861` bytes, `pdflatex` build)
- **PDF SHA-256:** `882e4de98e1ef56a7bd4776fa58e1ec61f1127020a6388c32ff9dd5b12264f05`

## Verifier Runs

1. `scripts/check_independent_lorentzian_bounded_ratios.py`: `python3 -I -B` and `-O` exit `0`, byte-identical stdout, `ALL PASS`.
2. Mutation tests `--mutate 1..4`: all exit `1` (`4/4` caught).
3. `scripts/rank_two_bounded_ratio_checks.py` and `scripts/rank_two_bounded_ratio_checks.c` (`cc -std=c99 -O2 -Wall -Wextra -Werror`): byte-identical stdout, `CHECK4_2APEX_CUTS=768`, `TOTAL_FNV1A_64=39919e211d2d00e9`.
4. `scripts/RankTwoBoundedRatios.lean`: arithmetic side facts only; **not recompiled** in this environment (Lean 4 CLI is not installed).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617232
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
