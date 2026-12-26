# semialgebraic-subspace-juntas-1.0.1

Companion reproduction package for:

**Local-Shattering Lower Bounds for Semi-Algebraic Subspace Juntas: Tightness Up to O(log(t(ℓ+1))) for Degree ℓ ≥ 2**

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Website: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `paper/main.tex`, `paper/main.pdf`: short note source and compiled PDF (Version 1.0.1).
- `verification/check_independent_subspace_juntas.py`: independent exact-rational checker (`fractions.Fraction`, zero floats, zero `assert`s), verifying all witness points with tangent step 1/10 and exhaustive small-case shattering.
- `verification/verify_semialgebraic_subspace_juntas.py`, `verification/verify_semialgebraic_subspace_juntas.c`: pure-integer Python and ISO C99 verifiers matching byte-for-byte (`SUMMARY|TOTAL=210|FNV1A_64=729ec7cf62942795`).
- `lean/semialgebraic_subspace_juntas.lean`: 16 integer identities and inequalities only (no VC-dimension, polynomials, or shattering; `thm11` restates its hypothesis; Lean 4 binary absent in packaging sandbox).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error verification/check_independent_subspace_juntas.py
python3 -I -S -B -W error verification/verify_semialgebraic_subspace_juntas.py
cc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_semialgebraic_subspace_juntas.c -lm -o /tmp/verify_c && /tmp/verify_c
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25585798 (previous release v1.0.0: https://doi.org/10.5281/zenodo.25585799)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25609881
