# A New Infinite Special Case of the Planar Discrete Brunn-Minkowski Conjecture: Hexagonal Zonotopes with Generators u, v, u+v

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: `0009-0007-6512-3326`)
Date: December 25, 2026
Version: 1.0.4 (post-release review update to 1.0.3, see `CHANGELOG.md`)

- **Concept DOI:** `10.5281/zenodo.25452978`
- **Previous version (v1.0.3):** `doi:10.5281/zenodo.25602474`

## Contents
- `Jung_2026_hexagonal-zonotope-discrete-bm_1.0.4.pdf`: the paper (A4 manuscript, 8 pages).
- `main.tex`: LaTeX source.
- `UnconditionalHexagonalZonotopeDiscreteBMAddendum.lean`: Lean 4 formalization of the integer identities and inequalities (13 theorems, no `sorry`). The geometric steps are proved in the paper.
- `verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py`: main exact checks, for `w = u + v`.
- `check_generators.py`: exact checks for other third generators, including the counterexample to the count in 1.0.0.
- `CITATION.cff`: citation metadata.
- `RUN_RECORD.md`: what was run and the results.
- `CHANGELOG.md`: what changed.
- `SHA256SUMS`: checksums.

## Reproduction
```bash
python3 -I -B verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py
python3 -I -B check_generators.py
lean -DwarningAsError=true UnconditionalHexagonalZonotopeDiscreteBMAddendum.lean
```

Concept DOI: https://doi.org/10.5281/zenodo.25452978

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615803
