# Run Record
- **Version:** 1.0.2 (December 25, 2026)
- **Previous release:** 1.0.1, https://doi.org/10.5281/zenodo.25622467 (Concept DOI: https://doi.org/10.5281/zenodo.25579258)
- **Python dual-mode (`-I -B` == `-I -B -O`) == ISO C99 (`gcc -O3 -std=c99 -Wall -Wextra -Werror`):** PASS (exit 0, stderr 0 B, byte-identical)
- **Digest:** `TOTAL_FNV1A_64=1e593653917ff772`, `STATUS=PASS_ALL`
- **Negative controls:** `--negative 1`, `--negative 2`, `--negative 3` each returned exit code `1` in both Python and C99 (6/6 caught); `check_independent_modular_correlation.py --negative` returned exit code `1`
- **Invalid CLI args:** `--bogus` returned exit code `2` on all three scripts
- **Independent check:** `check_independent_modular_correlation.py` PASS (exit 0, stderr 0 B; enforces exit 1 if `ok4` or `bf` fails)
- **Lean 4:** 12 theorems bundled in `code/ModularCorrelation.lean` (not re-compiled locally; Lean 4 CLI unavailable in build environment)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25635077
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
