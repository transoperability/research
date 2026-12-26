# A Cubic Counterexample to Symmetric Optimality in Modular Counting at MOD_7 and Matching Power-of-Two Limits

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Version:** 1.0.2 (December 25, 2026)

## Contents
- `paper/main.pdf` and `paper/main.tex` — Compiled manuscript and LaTeX source.
- `code/verify_modular_correlation.py` — Pure-integer Python 3 verifier (`TOTAL_FNV1A_64=1e593653917ff772`; `--negative 1|2|3` exit 1; invalid args exit 2).
- `code/verify_modular_correlation.c` — Matching ISO C99 exact verifier (`CROSS_LANG_XDIFF = 0`; `--negative 1|2|3` exit 1; invalid args exit 2).
- `code/check_independent_modular_correlation.py` — Independent 60-digit exact `Z[zeta_7]` verifier (`n = 6..30`, `MOD_4`, finite-B families; enforces exit 1 on failure or `--negative`; invalid args exit 2).
- `code/ModularCorrelation.lean` — Companion Lean 4 file (12 arithmetic/combinatorial theorems; not re-compiled locally without Lean 4 CLI). `thm12_decoupled_prefix_no_go_and_excess` encodes a trivial monotonicity fact rather than a no-go theorem and is retained only for archive continuity.

## Reproduction
```bash
python3 -I -B code/verify_modular_correlation.py
python3 -I -B -O code/verify_modular_correlation.py
gcc -O3 -std=c99 -Wall -Wextra -Werror code/verify_modular_correlation.c -o verify_c && ./verify_c
python3 -I -B code/check_independent_modular_correlation.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25579258 (previous v1.0.1: https://doi.org/10.5281/zenodo.25622467)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25635077
