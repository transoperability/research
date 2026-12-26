# Minimum Order and Median-Graph Spectrum of Coup-Unstable Networks (Version 1.0.0)

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents

- `coup-unstable-networks-minimum-order-median-spectrum-1.0.0.pdf`: Compiled manuscript (7 pp. A4, 358463 bytes, SHA-256 `12c7513e032c3d73497f4ebfb4f7397fa3603ed478eddb02d1126d7fb4e337a9`).
- `main.tex`: LaTeX source (`pdflatex`, 3 passes, 0 warnings, 0 overfull/underfull boxes).
- `verify_jackson_median_coup.py`: Pure exact-integer Python 3.9+ verifier (`60/60` checks, `FNV1A_64=a903d1ee6556d316`).
- `verify_jackson_median_coup_c99.c`: Matching C99 verifier (`gcc -O2 -std=c99 -Wall -Wextra`, byte-identical stdout).
- `check_independent_coup.py`: Independent `18/18` verifier with 5 negative-control mutations (`--mutate 1..5`).
- `exhaustive_all_labelled_c99.c`: Full labelled connected-graph enumerator for `2 <= n <= 8` (no Proposition 1 skip).
- `median_spectrum_from_q3.py`: `Q_3`-seeded Mulder convex-expansion enumerator with exact canonical-form deduplication.
- `JacksonPoliticalNetworksMedianCoup.lean`: Lean 4 arithmetic-only formalization (16 theorems, zero `sorry`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Reproducing the verifications

```bash
python3 -I -S -B -W error verify_jackson_median_coup.py
python3 -I -S -B -O -W error verify_jackson_median_coup.py
gcc -O2 -std=c99 -Wall -Wextra -o verify_c99 verify_jackson_median_coup_c99.c && ./verify_c99
python3 -I -B check_independent_coup.py
for k in 1 2 3 4 5; do python3 -I -B check_independent_coup.py --mutate "$k"; done
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25596598
