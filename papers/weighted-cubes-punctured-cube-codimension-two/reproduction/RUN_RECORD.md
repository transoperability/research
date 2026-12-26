# Run Record — Weighted Cubes and a Punctured Cube in Codimension-Two Coordinate Projection Volumes

- **Date (UTC):** 2026-12-18
- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Concept DOI:** 10.5281/zenodo.25357858
- **Previous Version DOI:** 10.5281/zenodo.25357859 (v1.0.0)

## PDF Build Record
- **Source:** `main.tex` (532 lines)
- **PDF Output:** `weighted_cubes_punctured_cube_projection_volumes.pdf`
- **Compiler / Producer:** `pdflatex` (`pdfTeX-1.40.24`, PDF 1.5)
- **CreationDate:** `Fri Dec 18 09:31:04 2026 UTC`
- **Page Count & Geometry:** 18 pages, US Letter (`612 x 792 pts`)
- **File Size:** 351,024 bytes
- **PDF SHA-256:** `34c1f7c9871065a5bbaa4e229723c6fdd3a6f5f30dda6f8c63fdb6fa3159a94f`
- **LaTeX Diagnostics:** 0 warnings, 0 overfull/underfull boxes, 0 undefined references

## Dual-Mode Verification of Accompanying Scripts (`python3 -I -B` vs `python3 -I -B -O`)
All six standard-library Python 3 scripts executed cleanly in both standard and `-O` modes with exit code 0, empty stderr, and byte-identical stdout:
1. `verify_cube_combinatorics.py` — PASS (dual-mode identical; `--control-failure` exits with code 2)
2. `verify_punctured_cube_one_square.py` — PASS (dual-mode identical)
3. `verify_punctured_cube_short_elimination.py` — PASS (dual-mode identical)
4. `verify_punctured_cube_signs.py` — PASS (dual-mode identical)
5. `verify_punctured_cube_two_squares.py` — PASS (dual-mode identical)
6. `verify_punctured_cube_zero_squares.py` — PASS (dual-mode identical)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25438455
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
