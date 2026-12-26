# Exact Spectral Gap Sharpness for the Vector-Balancing Ising Model (v1.0.0)

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
License: CC-BY-4.0

Short sharpness note for Guo, Spielman, and Zhang, *Subgaussian Vector Balancing by an Ising Model* (`arXiv:2610.18639v2`, 5 Nov 2026). Proves exact sharpness of Theorem 2 (`gap(P) = alpha_0/n`) and Lemma 10 (equality in approximate tensorization of variance with constant `1/alpha_0`) on disjoint parallel pairs, yielding `rho_MLSI(P) <= 2 alpha_0/n`. Does **not** prove or confirm the paper's MLSI conjecture.

## Contents
- `main.pdf`: 3-page A4 manuscript.
- `main.tex`: LaTeX source.
- `fig1_sharpness.png`: 300 DPI two-panel figure (gap/MLSI barrier vs. standard-LSI collapse, and all-parallel conditional marginal decay).
- `src/check_independent_sgzpair.py`: Independent exact `Fraction` checker (`CHECKS=70 FAILED=0`).
- `src/verify_sgz_ising_mlsi.py`: Pure-integer verifier (`CHECKS_PASSED=60/60`, `FNV1A_64=3aa17584f9344fbf`).
- `src/verify_sgz_ising_mlsi_c99.c`: C99 port matching the Python verifier byte-for-byte.
- `src/SpielmanGuoZhangIsingMlsi.lean` & `.out`: Lean 4 integer/polynomial ring identities only (no MLSI constant machine-checked; Lean CLI not run on the packaging host).
- `CITATION.cff`: Citation metadata (`doi: "10.5281/zenodo.25613775"` placeholder).
- `SHA256SUMS`: SHA-256 checksums for all files in this directory.

## Reproducing the Verification
```bash
python3 -I -B src/check_independent_sgzpair.py
python3 -I -B -O src/check_independent_sgzpair.py
python3 -I -B src/verify_sgz_ising_mlsi.py
python3 -I -B -O src/verify_sgz_ising_mlsi.py
gcc -std=c99 -O2 -Wall -Wextra -Werror src/verify_sgz_ising_mlsi_c99.c -o /tmp/verify_sgz_c99 && /tmp/verify_sgz_c99
```

Note on negative controls: `src/verify_sgz_ising_mlsi.py --negative <1|2|3>` flips individual check result bits rather than testing semantic mutations (such as weakening `1/alpha_0 -> 3`, flipping a sign, or using a wrong `R`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613775
