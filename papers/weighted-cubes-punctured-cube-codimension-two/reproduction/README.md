# Weighted Cubes and a Punctured Cube in Codimension-Two Coordinate Projection Volumes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)  
**Version:** 1.0.4  
**Concept DOI:** `10.5281/zenodo.25357858` (previous v1.0.3 DOI: `10.5281/zenodo.25851329`, v1.0.2 DOI: `10.5281/zenodo.25438455`, v1.0.0 DOI: `10.5281/zenodo.25357859`)  
**License:** CC-BY-4.0

## Contents

- `weighted_cubes_punctured_cube_projection_volumes_1.0.4.pdf` — Compiled manuscript (PDF).
- `main.tex` — Standalone LaTeX source of the manuscript.
- `verify_cube_combinatorics.py` — Exact rational/integer combinatorial checks for full $m$-cubes ($m = 3, \dots, 7$, $n = 2^m$).
- `verify_punctured_cube_signs.py` — Finite sign-orbit and forced-direction checks for Case I (three active squares) of the seven-label punctured cube.
- `verify_punctured_cube_two_squares.py` — Finite support checks for Case II (two active squares).
- `verify_punctured_cube_one_square.py` — Finite support and conditional product support checks for Case III (one active square).
- `verify_punctured_cube_short_elimination.py` — Exact integer elimination certificate ($0 = 2$) and unequal-slope control for Case III.
- `verify_punctured_cube_zero_squares.py` — Finite support, determinant, signed-coefficient identity, and 6-orbit $S_3$ / 3-orbit $B_3$ five-label submatrix checks for Case IV (no active squares).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Summary of post-release review revisions from v1.0.3 to v1.0.4 (and prior version history).
- `RUN_RECORD.md` — Deterministic build and dual-mode verification record.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Reproducibility

All six verification scripts require only the Python 3.9+ standard library and use exact integer and `fractions.Fraction` arithmetic exclusively (zero floats, zero `assert` statements, live counters, fail-closed CLI). Each script accepts `--control-failure` (or its alias `--negative`) as a built-in negative control exiting with status 2. To reproduce all checks from the extracted top folder:

```bash
for s in verify_*.py; do
  python3 -I -S -B -W error "$s"
  python3 -I -S -B -O -W error "$s"
  python3 -I -S -B -W error "$s" --control-failure  # exits with code 2
  python3 -I -S -B -W error "$s" --negative         # exits with code 2
  python3 -I -S -B -W error "$s" --bogus            # exits with code 2
done
sha256sum -c SHA256SUMS
```

## Build Parity

Unzip the package into a clean directory and run the verification commands and `sha256sum -c SHA256SUMS` directly from the extracted top folder. The bundled PDF `weighted_cubes_punctured_cube_projection_volumes_1.0.4.pdf` is compiled deterministically from `main.tex` using 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, and `TZ=UTC`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858001
