# Third-Order Occupancy Curvature Resolves Cooperative Mimics in Four-State Birth--Death Chains

Reproduction archive for exact rational and integer verification of the occupancy curvature hierarchy $K(u) = J_2(u)$, $J_3(u)$, and $J_4(u)$ in reversible three-state ($M=2$) and four-state ($M=3$) birth--death chains.

## Contents

- `main.tex`, `main.pdf`: Manuscript and compiled PDF.
- `verify_occupancy_curvature_m3.py`: Pure Python 3 exact-rational verification script (0 floats, 0 `assert`, 0 true-division nodes).
- `verify_occupancy_curvature_m3.c`: Standalone ISO C99 exact-integer verification program (0 floating-point literals).
- `OccupancyCurvatureM3Hierarchy.lean`: Pure `Init` Lean 4 formalization source (not executed in the Python/C99 verification run).
- `SHA256SUMS`: SHA-256 checksums for all files in this archive.

## Replay Commands

1. Verify checksums:
   ```sh
   shasum -a 256 -c SHA256SUMS
   ```
2. Run the Python exact-rational verifier:
   ```sh
   python3 -I -B -O verify_occupancy_curvature_m3.py
   ```
   Expected final line: `ALL_PASS: valid=3/3 invalid=4/4 audit=OK`.
3. Compile and run the ISO C99 UBSan verifier:
   ```sh
   gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined verify_occupancy_curvature_m3.c -o verify_c && ./verify_c
   ```
   Expected final line: `C99_ALL_PASS`.

## Links

- https://www.transoperability.com/
- https://www.transoperability.org/

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141071
