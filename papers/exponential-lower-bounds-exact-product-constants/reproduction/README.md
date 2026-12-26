# Exponential Lower Bounds and Exact Product Constants for the Abbe–Sandon–Shashkov–Viazovska Entropic PFR Conjecture (v1.0.1)

Concept DOI: `10.5281/zenodo.25590796` · Previous version: `doi:10.5281/zenodo.25590797`

## Contents
- `entropic-pfr-exponential-lower-bounds-1.0.1.pdf` — 8-page A4 short note (compiled from `main.tex`, 475953 bytes, SHA-256 `180441e7b5f0bafd5519d9dc69311e9a57e6fa8316e9ff334749a5cc108122b6`).
- `main.tex` — LaTeX source (3-pass `pdflatex`, 0 warnings, 0 overfull/underfull hboxes).
- `verify_abbe_viazovska_2411_13493.py` — Pure-integer Python 3 verifier (unchanged from v1.0.0; 60 integer-bracketed point checks, 0 floats, dual-mode `-I -S -B -W error` and `-O -I -S -B -W error`, plus planted negative controls `--negative 1/2/3`).
- `verify_abbe_viazovska_2411_13493.c` — Independent C implementation using the GCC/Clang `__int128` extension (unchanged from v1.0.0; `gcc -O2 -Wall -Wextra`), producing the identical 60-check digest `FNV1A_64=e54d0e799ed1ca6d`.
- `check_independent_pfr_rm.py` — Independent floating-point grid checker (unchanged from v1.0.0; 31 grid checks).
- `abbe_viazovska_2411_13493_entropic_pfr.lean` — Lean 4 file formalizing 16 supporting integer-algebra theorems (`thm01`–`thm16`) plus one auxiliary lemma (`int_sq_nonneg`) (unchanged from v1.0.0; zero `sorry`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Verification Commands
```bash
python3 -I -S -B -W error verify_abbe_viazovska_2411_13493.py
python3 -O -I -S -B -W error verify_abbe_viazovska_2411_13493.py
python3 -I -S -B -W error verify_abbe_viazovska_2411_13493.py --negative 1
python3 -I -S -B -W error verify_abbe_viazovska_2411_13493.py --negative 2
python3 -I -S -B -W error verify_abbe_viazovska_2411_13493.py --negative 3
gcc -O2 -Wall -Wextra verify_abbe_viazovska_2411_13493.c -o verify_c && ./verify_c
python3 check_independent_pfr_rm.py
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25593691
