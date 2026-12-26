# Weighted Cubes and a Punctured Cube in Codimension-Two Coordinate Projection Volumes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Date:** 18 December 2026

## Contents

- `weighted_cubes_punctured_cube_projection_volumes.pdf`: Compiled 17-page manuscript.
- `main.tex`: Standalone LaTeX source of the manuscript.
- `verify_cube_combinatorics.py`: Exact rational/integer combinatorial checks for full $m$-cubes ($m = 3, \dots, 7$, $n = 2^m$), including `--control-failure` negative control.
- `verify_punctured_cube_signs.py`: Finite sign-orbit and forced-direction checks for Case I (three active squares) of the seven-label punctured cube.
- `verify_punctured_cube_two_squares.py`: Finite support checks for Case II (two active squares).
- `verify_punctured_cube_one_square.py`: Finite support and conditional product support checks for Case III (one active square).
- `verify_punctured_cube_short_elimination.py`: Exact integer elimination certificate ($0 = 2$) and unequal-slope control for Case III.
- `verify_punctured_cube_zero_squares.py`: Finite support, determinant, and signed-coefficient identity checks for Case IV (no active squares).
- `RUN_RECORD.md`: Complete execution log, dual-mode verification summary, and AST audit results.
- `SHA256SUMS`: SHA-256 checksums for all bundled files.

## Reproducibility

All six verification scripts require only the Python 3.9+ standard library and use exact integer and `fractions.Fraction` arithmetic exclusively (no floating-point literals, no floating-point division, and no `assert` statements). To reproduce all checks:

```bash
for s in verify_*.py; do
  python3 -I -B "$s"
done
python3 -I -B verify_cube_combinatorics.py --control-failure  # expected exit code 2
```

To verify archive integrity:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25438455
