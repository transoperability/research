# Run Record — Version 1.0.4 (post-release review revision)

- **Manuscript:** *Weighted Cubes and a Punctured Cube in Codimension-Two Coordinate Projection Volumes*
- **Author:** Henry Chan Jung (ORCID 0009-0007-6512-3326)
- **Concept DOI:** `10.5281/zenodo.25357858` (previous v1.0.3 DOI: `10.5281/zenodo.25851329`, v1.0.2 DOI: `10.5281/zenodo.25438455`, v1.0.0 DOI: `10.5281/zenodo.25357859`)
- **Build tool:** `pdflatex` (3-pass deterministic build, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`, verified bit-identical across two independent clean builds)
- **PDF Output:** `weighted_cubes_punctured_cube_projection_volumes_1.0.4.pdf` (19 pages, A4 `595.276 x 841.89 pts`)
- **PDF SHA-256:** `aa8c09e996073c527d9713112a0ce7a13b4ccb9b91ad3c09d0c9e56f8858b0d7`
- **LaTeX Diagnostics:** 0 errors, 0 warnings, 0 overfull hboxes, 0 undefined references
- **Dual-Mode Verifier Audit (`python3 -I -S -B -W error` vs `python3 -I -S -B -O -W error`):**
  All six standard-library Python scripts passed with exit `0`, identical stdout across standard and `-O` modes, zero floats, zero `assert` statements, zero true-division operators, exit `2` on `--control-failure` and `--negative`, and exit `2` on `--bogus`:
  1. `verify_cube_combinatorics.py` -> `m 7 n 128 edges 448 squares 672 kernel 120 PASS`
  2. `verify_punctured_cube_signs.py` -> `4096 assignments, 32 flip orbits, 4 pass overlaps` + 26 patterns + 9 forced directions
  3. `verify_punctured_cube_two_squares.py` -> `5 finite support checks passed`
  4. `verify_punctured_cube_one_square.py` -> `7 table checks; conditional product support passed`
  5. `verify_punctured_cube_short_elimination.py` -> `Same-slope elimination: 0 = 2. Unequal-slope control rejected (residual -1).`
  6. `verify_punctured_cube_zero_squares.py` -> `23 supports, 16 partner pairs, 6000 determinant tests, 768 signed coefficient tests, 6 S3 orbits / 3 B3 orbits (21 pairs) passed`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25858001
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file weighted_cubes_punctured_cube_projection_volumes_1.0.4.pdf was typeset again with its DOI: 210339 bytes, SHA-256 aa8c09e996073c527d9713112a0ce7a13b4ccb9b91ad3c09d0c9e56f8858b0d7. SHA256SUMS lists the deposited bytes.
