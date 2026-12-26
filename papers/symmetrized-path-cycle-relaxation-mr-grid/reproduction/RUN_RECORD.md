# Verification Run Record

Date: 2026-12-25

## Environment
- Python: 3.11.2 (standard library only; no `import os` in any script)
- C compiler: `gcc -O2 -std=c99 -Wall -Wextra -Werror`
- TeX: `pdflatex` (3 passes)
- Lean 4 CLI: not installed in this build environment (file included unmodified with plain filename `code/kurz_2612_39280_km_barrier.lean`)

## Results
1. `code/check_independent_kmbarrier.py`: exit code `0`, `SUMMARY ALL PASS | failures 0 | 19.4 s`. Identical to `code/check_independent_kmbarrier.out` except elapsed runtime line.
2. `code/verify_kurz_2612_39280_km_barrier.py`: exit code `0`, `SUMMARY|PASS_ALL|60/60|FNV1A_64=cbda6a023fce0f41|MUT=NONE`.
3. `code/verify_kurz_2612_39280_km_barrier.c`: compiled with zero warnings, exit code `0`, stdout byte-identical (`0`-byte diff) to Python script output.
4. `paper/main.pdf`: 3-pass `pdflatex`, 6 A4 pages, 324,379 bytes, 0 errors, 0 warnings, 0 overfull hboxes, 0 underfull hboxes; all 6 pages visually inspected.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25626342
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
