# Linear Pebbling Upper Bounds for Odd Kneser Graphs K(2t+1, t)

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · www.b2agi.com · www.transoperability.com · www.transoperability.org · ORCID 0009-0007-6512-3326)
- Status: Preprint (Version 1.0.1)
- Date: December 25, 2026
- Concept DOI: https://doi.org/10.5281/zenodo.25616428
- Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25616429

## Contents
- `kneser-pebbling-linear-bound-1.0.1.tex` / `.pdf`: Manuscript source and compiled A4 PDF (Version 1.0.1).
- `check_independent_kneser_pebbling.py` / `.out`: Independent exact rational graph-level checker (builds K(2t+1,t) via bitmasks for t=1..8; checks linear inequality for t=1..600; 161/161 PASS).
- `verify_kneser_linear_pebbling.py` / `.c` / `.out`: Release verifier using closed-form parameters (Python dual-mode and C99 with `__uint128_t` extension match byte-identically: `TOTAL_FNV1A_64=4760c39b93baee39`, `STATUS=PASS_ALL`).
- `KneserLinearPebbling.lean`: Pure `Init` Lean 4.35 formalization (12 named theorems, 0 `sorry`; covers polynomial identities and finite checks; Lean compiler absent in packaging sandbox).
- `SHA256SUMS`: SHA-256 digests of all companion files.

## Reproducing the Checks

```bash
python3 -I -B verify_kneser_linear_pebbling.py
python3 -O -I -B verify_kneser_linear_pebbling.py
python3 -I -B verify_kneser_linear_pebbling.py --negative 1
python3 -I -B verify_kneser_linear_pebbling.py --negative 2
python3 -I -B verify_kneser_linear_pebbling.py --negative 3

gcc -std=c99 -O2 -Wall -Wextra -o verify_kneser_linear_pebbling verify_kneser_linear_pebbling.c
./verify_kneser_linear_pebbling
./verify_kneser_linear_pebbling --negative 1
./verify_kneser_linear_pebbling --negative 2
./verify_kneser_linear_pebbling --negative 3

python3 -I -B check_independent_kneser_pebbling.py
for m in 1 2 3 4 5; do python3 -I -B check_independent_kneser_pebbling.py --mutate $m; done
```

Lean 4.35 (not executed in the packaging sandbox because `lean` is absent):
```bash
lean KneserLinearPebbling.lean
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627205
