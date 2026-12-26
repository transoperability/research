# Run Record

Date: December 26, 2026

## Build and Verification Environment

- Python: `python3 -I -B` and `-O`
- C compiler: `gcc -std=c99 -O3 -Wall -Wextra -Werror`
- TeX engine: `pdflatex` (3 passes, 0 errors, 0 warnings, 0 overfull hboxes, 6 pages A4, 305109 bytes, SHA-256 `370d4afdb0b1cb6904af0c906d39c8fbf56bfac702af5703ef23fc8b8bcc9611`)
- Lean 4: CLI not installed in this build environment; `lean/parity_four_copy.lean` bundled verbatim from the source archive.

## Executed Checks

1. `python3 -I -B code/verify_parity_partitions.py` (and `-O`):
   - Byte-identical stdout, exit 0, `VERIFICATION=PASS`, `DP_MAX_M=60`, `DP_MAX_N=120`, `DP_P_60=966467`, `DP_Q_OD_EU_A_120=61488`, `DP_Q_EU_OD_A_120=2016487`, `EXH_MAX_M=22`, `EXH_TOTAL_DOM=664`, `EXH_TOTAL_4COPY_ENCODINGS=2656`, `EXH_TOTAL_STAIRCASE=664`, `FNV1A_64=c146a0c7932d1231`.
   - Negative controls `--negative 1`, `2`, `3`, `4`: all exited with code 1.

2. `gcc -std=c99 -O3 -Wall -Wextra -Werror code/verify_parity_partitions_c99.c -o /tmp/lm137_c && /tmp/lm137_c`:
   - 0 compiler warnings, byte-identical stdout to Python, exit 0.
   - Negative controls `--negative 1`, `2`, `3`, `4`: all exited with code 1.

3. `paper/main.tex` -> `paper/parity-four-copy-injection-1.0.0.pdf`:
   - 3-pass `pdflatex`, 6 pages A4, 305109 bytes, SHA-256 `370d4afdb0b1cb6904af0c906d39c8fbf56bfac702af5703ef23fc8b8bcc9611`, 0 errors, 0 warnings, 0 overfull hboxes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25645726
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
