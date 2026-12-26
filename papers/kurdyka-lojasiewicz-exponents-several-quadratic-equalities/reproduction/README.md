# Kurdyka–Łojasiewicz Exponents with Several Quadratic Equalities (Version 1.0.4)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY ([https://www.transoperability.com/](https://www.transoperability.com/), [https://www.transoperability.org/](https://www.transoperability.org/))  
**ORCID:** 0009-0007-6512-3326  
**Date:** December 25, 2026

## Contents
- `paper/main.tex` — LaTeX source of the manuscript (8 pages, compiled PDF).
- `paper/main.pdf` — Compiled PDF manuscript.
- `scripts/verify_multi_quadratic_kl.py` — Exact rational Python 3 dual-mode verifier (`-I -B` and `-I -B -O`).
- `scripts/verify_multi_quadratic_kl.c` — Float-free ISO C99 verifier matching the Python FNV-1a checksum.
- `scripts/check_independent_multi_quadratic_kl.py` — Independent checker (explicit curves for `m = 2, 3`, 15,635-point rational grid, Sturm real-root test, SOS identities, `--mutate 1..4`).
- `scripts/multi_quadratic_kl_theorems.lean` — Lean 4.35.0 file proving integer arithmetic and polynomial identities over `Z` only (zero `sorry`, pure `Init`).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproducing Checks
```bash
python3 -I -B scripts/verify_multi_quadratic_kl.py
python3 -I -B -O scripts/verify_multi_quadratic_kl.py
gcc -std=c99 -O3 -Wall -Wextra -Werror scripts/verify_multi_quadratic_kl.c -o /tmp/vkl && /tmp/vkl
python3 -I -B scripts/check_independent_multi_quadratic_kl.py
```
Note: `multi_quadratic_kl_theorems.lean` verifies integer arithmetic identities over `Z` only; the real-variable analytic steps are proved by hand in `paper/main.pdf`.

Concept DOI: https://doi.org/10.5281/zenodo.25579588 (previous version v1.0.3: https://doi.org/10.5281/zenodo.25624804)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25635584
