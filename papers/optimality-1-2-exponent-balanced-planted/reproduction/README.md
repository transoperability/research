# Optimality of the $\theta + 1/2$ Exponent for Balanced Planted-Null Rank-One Quadratic Reductions

Version 1.0.1 — December 24, 2026
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` and `paper/main.pdf`: short research note.
- `scripts/check_independent_tracking_barrier.py`: independent exact `Fraction` checker (19/19 checks; `--mutate 1..5` must exit 1).
- `scripts/verify_tracking_oco_bound.py` and `scripts/verify_tracking_oco_bound.c`: scalar/diagonal exact verification scripts (60/60 checks; `--negative 1` exits 1, invalid CLI arguments exit 2).
- `lean/HazanTrackingOcoReductionBarrier.lean`: Pure `Init` Lean 4 scalar arithmetic identities (no matrices, probability, or Hanson–Wright formalized).
- `RUN_RECORD.md`: verification and build record.
- `SHA256SUMS`: SHA-256 digests of all package files.

## Reproduction
```bash
python3 -I -B scripts/check_independent_tracking_barrier.py
python3 -I -B scripts/verify_tracking_oco_bound.py
python3 -I -B -O scripts/verify_tracking_oco_bound.py
cc -std=c99 -O2 -Wall -Wextra -Werror -o verify_c scripts/verify_tracking_oco_bound.c && ./verify_c
```

Concept DOI: https://doi.org/10.5281/zenodo.25596744 (previous v1.0.0: https://doi.org/10.5281/zenodo.25596745)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25609967
