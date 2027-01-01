# Sharp three-point depth bounds for 1-Lipschitz neural networks (Version 1.0.1)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · https://www.transoperability.com

## Contents

- `paper/main.pdf` — Typeset A4 manuscript (6 pages, Version 1.0.1, January 1, 2027)
- `paper/main.tex` — Complete LaTeX source
- `verification/verify_huang_2612_49038_lipschitz_depth.py` — Pure integer Python verifier (`sys` only, zero floats, zero true division)
- `verification/verify_huang_2612_49038_lipschitz_depth.c` — Pure integer ISO C99 verifier matching the Python stdout byte-for-byte
- `verification/huang_2612_49038_lipschitz_depth_formal.lean` — Pure `Init` Lean 4.35.0 formalization of the algebraic core (22 theorems)
- `RUN_RECORD.md` — Verification commands, exit codes, and stdout digest
- `CITATION.cff` — Machine-readable citation metadata
- `CHANGELOG.md` — Version history
- `SHA256SUMS` — SHA-256 digests of every other file in this package

## Start here

Run the pure Python verifier with no arguments from this folder:

```bash
python3 -I -S -B -W error verification/verify_huang_2612_49038_lipschitz_depth.py
```

Both `-I -S -B -W error` and `-I -S -B -O -W error` produce byte-identical stdout ending with `ALL_CHECKS_PASSED`.
To cross-check against the ISO C99 implementation:

```bash
gcc -std=c99 -Wall -Wextra -Werror -pedantic -O3 verification/verify_huang_2612_49038_lipschitz_depth.c -o /tmp/verify_c99
/tmp/verify_c99
```

To test the 4 negative mutation guards, pass `--negative 1` through `--negative 4` (each exits with code 1).

## Scope

This work extends Yanliang Huang, *Depth Bounds for 1-Lipschitz Neural Networks* (`arXiv:2612.49038v1`, [cs.LG], December 30, 2026). General non-constant-curvature decision boundaries (such as non-circular ellipses) and tight simultaneous `(d+1)`-point bounds for asymmetric `d`-simplices remain open.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25868360
