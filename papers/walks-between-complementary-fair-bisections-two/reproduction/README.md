# Walks between complementary fair bisections of two-coloured necklaces

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Version:** 1.0.1

## Contents

- `paper/main.tex` — LaTeX source of the paper (A4).
- `paper/k2_necklace_walks_1.0.1.pdf` — Compiled PDF (pdflatex).
- `code/verify_k2_flip_walk.py` — Standalone exact-integer Python 3 verifier for the `k = 2` flip-walk theorem (exhaustive non-monochromatic `n = 4..12`, `N_0 = a^6 b^2 a^2`, and 200 longer necklaces up to `n = 60`).
- `code/verify_k2_flip_walk.c` — Standalone ISO C99 verifier for the `k = 2` flip-walk theorem (exhaustive non-monochromatic `n = 4..12`, `N_0`, and 120 longer necklaces up to `n = 40`).
- `code/verify_k2_lower_bound.py` — Standalone exact-integer Python 3 verifier for the quadratic lower bound family `N_m` (exact BFS on `46 <= m <= 93`, 48 graphs, 65,752 vertices, gap `0/48`) and canonical `D_2`-orbit Burnside census (`m = 4..7`: `39, 135, 543, 2079`).
- `code/verify_k2_lower_bound.c` — Standalone ISO C99 verifier for the quadratic lower bound family `N_m` (`46 <= m <= 93`, gap `0/48`) and Burnside census (`m = 4..7`).
- `lean/K2FlipWalk.lean` — Pure `Init` Lean 4 formalization source for the square-grid lemmas, triangle parity, and boundary cases (no Mathlib, no `sorry`).
- `lean/K2QuadraticLowerBound.lean` — Pure `Init` Lean 4 formalization source for the two-slice lower-bound inequalities (no Mathlib, no `sorry`).
- `CITATION.cff` — Citation metadata (`type: article`).
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 checksums for all files in this package.

## Reproduction

Run the Python verifiers in isolated mode (`-I -B` and `-I -B -O`), and compile/run the ISO C99 verifiers with strict warnings and UBSan:

```bash
python3 -I -B code/verify_k2_flip_walk.py
python3 -I -B -O code/verify_k2_flip_walk.py
python3 -I -B code/verify_k2_flip_walk.py --negative   # expects exit code 1

python3 -I -B code/verify_k2_lower_bound.py
python3 -I -B -O code/verify_k2_lower_bound.py
python3 -I -B code/verify_k2_lower_bound.py --negative # expects exit code 1

gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_k2_flip_walk.c -o /tmp/verify_k2_flip_walk
/tmp/verify_k2_flip_walk
/tmp/verify_k2_flip_walk --negative                    # expects exit code 1

gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_k2_lower_bound.c -o /tmp/verify_k2_lower_bound
/tmp/verify_k2_lower_bound
/tmp/verify_k2_lower_bound --negative                 # expects exit code 1
```

## Note on Lean 4 Verification

The `lean` compiler binary is not installed in the local build environment used to assemble this package, so the two pure-`Init` Lean 4 files under `lean/` are included as source files pending external replay rather than claimed as locally replayed.

## Checksum Verification

```bash
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25581668  
Previous version (1.0.0): https://doi.org/10.5281/zenodo.25581669

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25607359
