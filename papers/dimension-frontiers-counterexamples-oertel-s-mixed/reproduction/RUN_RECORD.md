# Run Record — oertel-mixed-integer-centerpoint-dimensions 1.0.4

- **Date:** 2026-12-25
- **Manuscript:** `paper/main.pdf` (11 pp. A4, `386,478` bytes, `pdflatex` build, 0 errors, 0 warnings, 0 overfull hboxes)
- **PDF SHA-256:** `beb923de40e7ced97cb38ed2d019aa2d561dab07ea311383955aca428c840a94`

## Verifier Runs

1. `scripts/verify_oertel_sharp_dimensions.py` (`python3 -I -B` and `python3 -I -B -O`): exit `0`, byte-identical stdout, `TOTAL_FNV1A_64=1e77374980bd1c79`, `STATUS=PASS_ALL`.
2. `scripts/verify_oertel_sharp_dimensions_c99.c` (`cc -std=c99 -O2 -Wall -Wextra -Werror`): 0 warnings, exit `0`, byte-identical stdout to Python (`TOTAL_FNV1A_64=1e77374980bd1c79`, `STATUS=PASS_ALL`).
3. `scripts/check_geometry_independent.py`: exit `0`, all 8 rows and polygon-clipping identities pass.
4. Negative controls: `--negative 1`, `--negative 2`, `--negative 3` all exit `1` in both Python and C99.
5. `lean/oertel_sharp_dimensions_proof.lean`: header updated to match covered region; **not recompiled** in this environment (Lean 4 CLI is not installed).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25617210
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
