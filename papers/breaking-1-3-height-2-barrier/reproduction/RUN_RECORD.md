# RUN RECORD — Version 1.0.5 (post-release review revision)

- **Version:** `1.0.5`
- **Previous version:** `doi:10.5281/zenodo.25570923` (v1.0.4; concept: `doi:10.5281/zenodo.25472165`)
- **Environment:** Python 3.11.2; pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)

## 1. Verifier Checks (`verify_exacthalf.py`, 5 suites, unchanged from v1.0.4)
- `python3 -I -S -B -W error verify_exacthalf.py` -> exit `0`, empty stderr, `TOTAL_DEFECTS=0` (169 algebraic checks, 15 concrete instances, uniqueness bounds, scale-3 positive control)
- `python3 -I -S -B -O -W error verify_exacthalf.py` -> exit `0`, empty stderr, byte-identical stdout (SHA-256 `c05c449d01db26776703f08d8594d33e4076289b69ba552e79a76038a5b98bc2`)
- `python3 -I -S -B -W error verify_exacthalf.py --full` -> exit `0`, empty stderr, `TOTAL_DEFECTS=0` (969 algebraic checks, 25 concrete instances)
- `python3 -I -S -B -W error verify_exacthalf.py --negative` -> exit `2`, `NEGATIVE_TRAPS_CAUGHT=4/4`
- AST audit: `floats=0`, `float_calls=0`, `asserts=0`, stdlib only (`fractions`, `sys`)

## 2. Typesetting
- 3-pass `pdflatex` on `main.tex` -> `exacthalf_1.0.5.pdf` (16 pages, A4, 535226 bytes, 0 warnings, 0 errors, 0 overfull/underfull boxes)

## 3. Integrity
- `sha256sum -c SHA256SUMS.txt` -> all 9 tracked files `OK` (excluding `SHA256SUMS.txt` itself)

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25649198
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
