# The Catalan-Constant Limit of the Tang–Wang Polygon Lower Bound for Lorentzian Matrices

Version 1.0.0 · December 26, 2026  
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
Web: https://www.transoperability.com · https://www.transoperability.org

## Contents

- `paper/paper.pdf` and `paper/paper.tex`: manuscript (8 pages, A4).
- `verifiers/verify_lorentzian_rank2_catalan.py`: exact integer-arithmetic verifier (Python 3, standard library only).
- `verifiers/verify_lorentzian_rank2_catalan_c99.c`: matching ISO C99 verifier.
- `verifiers/lorentzian_rank2_catalan.lean`: core Lean 4 file (no imports; eleven integer and algebraic statements; takes decimal brackets for π, ln 2, G, and √5 as inputs).
- `RUN_RECORD.md`: exact commands, outputs, file sizes, and SHA-256 checksums for this release.
- `CHANGELOG.md`: version history.
- `CITATION.cff`: citation metadata.
- `SHA256SUMS`: SHA-256 manifest for all packaged files.

## Main Result

Along the canonical subfamily `(p, q, r) = (4m + 1, 2m, m)` (`n = 6m + 1`, `d = 2m(m + 1)`), the normalized Tang–Wang regular-polygon lower bound (arXiv:2612.38194v1, Proposition 5.4) converges to `(1/4) exp(8G / pi) = 2.57588424459...`, where `G` is Catalan's constant, and `alpha* = 1/4` is the unique global maximizer of the limit exponent `g(alpha)` on `(0, 1/2)`. Two finite witnesses are certified: `F_{13,2} > 2.2277` and `F_{109,18} > 2.513`.

The rank `<= 2` bound `R_beta(P) <= 2` is included as background, credited to S. Vaseghi (doi:10.5281/zenodo.24346395, Lemma 2.1 and Theorem 2.2), with a short self-contained re-proof and explicit cut-cone duality over `t in R`.

## Quick Verification

```bash
python3 -I -S -B -W error verifiers/verify_lorentzian_rank2_catalan.py
python3 -I -S -O -B -W error verifiers/verify_lorentzian_rank2_catalan.py
gcc -std=c99 -O3 -Wall -Wextra -Werror verifiers/verify_lorentzian_rank2_catalan_c99.c -lm -o verify_c99
./verify_c99
```

Both programs emit byte-identical output ending in `OUTPUT_DIGEST_64=d3d1d467c42a7f78` and exit with status `1` on `--negative 1..4`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646351
