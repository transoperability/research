# Reproduction Archive: Where Do the Best Points for Spanned Lines Sit?

Companion archive for *Where Do the Best Points for Spanned Lines Sit? Werman's Open Problem 8 for Lines in Every Convex Body* (Version 1.0.0, 26 December 2026) by Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

## Contents

- `spanned-lines-convex-bodies-fermat-weber-1.0.0.pdf` — manuscript PDF (byte-identical to the standalone PDF)
- `main.tex` — LaTeX source
- `figures/fig1_variable_latitudes.pdf`, `figures/fig2_bcc_ratio.pdf` — vector figures
- `figures/make_figures.py` — Matplotlib figure generator (uses `pathlib.Path`)
- `src/verify_werman_planks.py` — standalone exact-rational Python verifier
- `src/verify_werman_planks.c` — standalone C99 verifier
- `src/verify_werman_planks.lean` — Lean 4 algebraic checker (included for independent checking; not re-run in the build environment where `lean` is absent)
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 digests for all other files in this archive

## Running the Verifiers

```bash
python3 -I -B src/verify_werman_planks.py
python3 -O -I -B src/verify_werman_planks.py
for k in 1 2 3 4; do python3 -I -B src/verify_werman_planks.py --negative "$k"; done

cc -std=c99 -O2 -Wall -Wextra -o verify_werman_planks src/verify_werman_planks.c
./verify_werman_planks
```

Both Python (in `-I -B` and `-O -I -B` modes) and C99 exit with code `0` and emit byte-identical output with digest `FNV1A_64=da0d7d77f6123ffd`. All four negative self-tests exit with code `1`.

## Notes on PDF Numbering & Scope

- In `src/verify_werman_planks.py` and `src/verify_werman_planks.c`, the internal counter name `table1_ok` and comment `Table 1` correspond to **Table 2** of Werman, arXiv:2612.32629v1 (19 December 2026), PDF numbering.
- The comment in `src/verify_werman_planks.py` mentioning `N = 64` describes an earlier draft; the executed code uses `N = 256` subintervals.
- The continuous proofs (polar reduction, boundary collapse, strict interior margin, asymptotic limits, continuous BCC covering radius, and `j -> infinity` suprema) are proved by hand in the paper rather than by the checkers.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641030
