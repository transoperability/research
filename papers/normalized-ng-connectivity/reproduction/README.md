# normalized-ng-connectivity (Version 1.0.0)

**Title:** The Nordhaus–Gaddum Conjecture for Normalized Algebraic Connectivity Holds for Every n ≥ 32, with Lower-Order Constants in the Large-n Regime  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Date:** December 25, 2026

## Contents
- `paper.tex` / `paper.pdf`: manuscript source and compiled A4 PDF.
- `verification/verify_szd_2612_39064.py` (+ `.py.out`) and `verify_szd_2612_39064.c` (+ `.c.out`): 60/60 exact checks (`FNV1A_64=29d32a4c6c6204ba`), identical across Python 3 (`-I -B` and `-I -B -O`) and ISO C99 (`gcc -std=c99 -O2 -Wall -Wextra`).
- `verification/check_independent_szd.py` (+ `.out`): independent 12/12 verifier covering symbolic BFS-layer identities, closed form `n >= 238`, exact integer box cover for `32 <= n <= 237` (206 orders), `n = 31` non-closure, `lambda_2 <= 1/100` constant optimization, and exact rational `LDL^T` checks for `n = 4, 5, 6`.
- `proof_files/szd_2612_39064_ng.lean` (+ `.out`): arithmetic identities only (at `n = 5`, checks 8 representatives, not all 216 pairs).
- `SHA256SUMS`: SHA-256 manifest.

## Reproducing
```bash
python3 -I -B verification/verify_szd_2612_39064.py
python3 -I -B verification/check_independent_szd.py
gcc -std=c99 -O2 -Wall -Wextra verification/verify_szd_2612_39064.c -o /tmp/szd_c && /tmp/szd_c
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620550
