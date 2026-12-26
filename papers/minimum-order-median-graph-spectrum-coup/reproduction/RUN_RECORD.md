# Build and Verification Record — Version 1.0.0

## PDF Build Metadata

- File: `coup-unstable-networks-minimum-order-median-spectrum-1.0.0.pdf`
- Tool: `pdflatex` (3 passes, zero warnings, zero overfull/underfull hboxes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Thu Dec 24 09:31:06 2026 UTC`
- Pages: `7` (A4, `595.276 x 841.89 pts`)
- Size: `358463` bytes
- SHA-256: `12c7513e032c3d73497f4ebfb4f7397fa3603ed478eddb02d1126d7fb4e337a9`

## Local Verification Results

1. `verify_jackson_median_coup.py`:
   - AST check: `floats=0`, `float_calls=0`, `asserts=0`
   - `python3 -I -S -B -W error verify_jackson_median_coup.py`: exit `0`, empty stderr, `CHECKS_PASSED=60/60`, `FNV1A_64=a903d1ee6556d316`, `STATUS=PASS_ALL`
   - `python3 -I -S -B -O -W error verify_jackson_median_coup.py`: exit `0`, empty stderr, byte-identical stdout
2. `verify_jackson_median_coup_c99.c`:
   - `gcc -O2 -std=c99 -Wall -Wextra`: exit `0`, zero warnings
   - Execution: exit `0`, byte-identical stdout to Python (`60/60`, `FNV1A_64=a903d1ee6556d316`)
3. `check_independent_coup.py`:
   - Default run: exit `0`, `CHECKS_PASSED=18/18`, `STATUS=PASS_ALL`
   - Negative controls `--mutate 1..5`: all 5 exit `1` (`STATUS=FAIL`)
4. `exhaustive_all_labelled_c99.c`:
   - `gcc -O3 -std=c99 -Wall -Wextra`: exit `0`, zero warnings
   - Local spot run `n=2..7` (`useprop1=0`): matches OEIS A001187 (`1, 4, 38, 728, 26704, 1866256`), `CS_empty=0` for all `n <= 7`; full `n=8` run (`251,548,592` connected labelled graphs, `CS_empty=0`) archived in source bundle.
5. `median_spectrum_from_q3.py`:
   - Local run `n=8..14` (`CHECK_MEDIAN_UPTO=11`): `1, 1, 6, 18, 89, 341, 1570`, `CS_empty=0, 0, 0, 0, 0, 2, 0`; full `n=8..16` counts (`6770` with `32` CS-empty at `n=15`; `30706` with `0` at `n=16`) archived in source bundle.
6. `JacksonPoliticalNetworksMedianCoup.lean`:
   - 16 theorems, zero `sorry`; scope strictly arithmetic inequalities on hard-coded tables and infinite-family algebraic identities.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25596598
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
