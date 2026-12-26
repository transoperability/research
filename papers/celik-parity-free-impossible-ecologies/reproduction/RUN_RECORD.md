# Run Record

- **Date:** 2026-12-23
- **Package:** `celik-parity-free-impossible-ecologies-1.0.1`
- **Context:** Post-release review update to v1.0.0 (`doi:10.5281/zenodo.25554120`).
- **Python verifier (`verification/verify_parity_free_eco_6zero.py`, unchanged from v1.0.0):**
  - SHA-256: `6bcf1f0290a4fb89be42265112d02d9ea5ac042bfffbda5335183c5cc81e8087`.
  - `python3 -I -S -B -W error`: exit 0, empty stderr, `CHECKS=5 FAILS=0 AST_OK=True`, `TOTAL_FNV1A_64=2b4f66c31fd14861`.
  - `python3 -I -S -B -O -W error`: exit 0, empty stderr, identical stdout.
  - `--negative`: `NEGATIVE_CAUGHT=4/4` (exit code 0 by design when all four faults are caught).
- **ISO C99 verifier (`verification/verify_parity_free_eco.c`, unchanged from v1.0.0):**
  - Verified in v1.0.0 (`gcc -std=c99 -Wall -Wextra -Werror -O2`, `C99_FNV1A_64=eb8b55cd8657190e`).
- **Lean 4.35.0 (`proof_files/ParityFreeEcoMMatrixTrace.lean`, unchanged from v1.0.0):**
  - Verified upstream with `-DwarningAsError=true` (exit 0, zero `sorryAx`, zero custom axioms). Local packaging environment does not have the `lean` binary installed.
- **PDF build:** 3-pass `pdflatex` on `paper/main.tex` -> `paper/main.pdf`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25613827
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
