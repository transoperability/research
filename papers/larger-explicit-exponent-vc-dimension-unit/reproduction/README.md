# A Larger Explicit Exponent for the VC Dimension of Unit-Cube Graph Balls via Mixed-Radix Sorting Rounds

**Version:** 1.0.2 (2026-12-26)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Website:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `unit-cube-vc-mixed-radix.tex` — LaTeX source.
- `unit-cube-vc-mixed-radix.pdf` — compiled PDF.
- `check_independent_cube_vc.py` — primary exact-rational geometric BFS checker (all 2^d ball traces on 12 instances).
- `check_independent_cube_vc.out` / `.mutations.out` — recorded outputs (including `--mut 1..6`, each exiting with status `1`).
- `verify_unit_cube_vc.py` / `.c` and `.out` — bundled reference verifiers (full shattering for d <= 5 only).
- `unit_cube_vc.lean` / `.out` — Lean 4.35.0 arithmetic companion (no graphs or graph distances).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproducing the checks
Primary exact-rational geometric checker:
```bash
python3 -I -B check_independent_cube_vc.py
python3 -I -B -O check_independent_cube_vc.py
```
Both commands print `SUMMARY fails=0` with byte-identical output and exit code `0`.

Mutation negative controls (each must exit with code `1`):
```bash
for m in 1 2 3 4 5 6; do
  python3 -I -B check_independent_cube_vc.py --mut "$m"
  echo "rc=$?"
done
```

Bundled reference verifiers (C99 and Python):
```bash
gcc -std=c99 -O2 -Wall -Wextra -Werror -o /tmp/verify_unit_cube_vc verify_unit_cube_vc.c -lm
/tmp/verify_unit_cube_vc
/tmp/verify_unit_cube_vc --negative 1
python3 -I -B verify_unit_cube_vc.py
```

Lean 4.35.0 arithmetic companion (requires Lean 4.35.0 toolchain):
```bash
lean unit_cube_vc.lean
```

Concept DOI: https://doi.org/10.5281/zenodo.25616553  
Previous version (1.0.1): https://doi.org/10.5281/zenodo.25631552  
Version 1.0.0: https://doi.org/10.5281/zenodo.25616554

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643987
