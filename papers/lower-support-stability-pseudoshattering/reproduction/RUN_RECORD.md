# Verification Run Record (Version 1.0.0, 2026-12-25)

1. `verify_alon_sivashankar_2606_25055_all_b.py` (`python3 -I -S -B -W error` vs `-O`):
   - `RC1=0 ERR1=0 RC2=0 ERR2=0 DIFF=0`
   - `TOTAL_FNV1A_64=8c2989710202158c`, `ALL_5_CHECKS_PASS`
   - `--negative 1,2,3`: exit codes `1, 1, 1`
2. `verify_alon_sivashankar_2606_25055_all_b.c` (`gcc -std=c99 -O3 -Wall -Wextra -Werror`):
   - 0-byte diff vs Python output
3. `verify_alon_sivashankar_2606_25055.py` (`python3 -I -S -B -W error` vs `-O`):
   - `RC1=0 ERR1=0 RC2=0 ERR2=0 DIFF=0`
   - `PASSED=60 FAILED=0 TOTAL=60`, `FNV1A_64=ea70fc9a3312745b`
   - `--negative 1,2,3`: exit codes `1, 1, 1`
4. `check_independent_pseudoshattering_top_residue.py`:
   - `ALL INDEPENDENT CHECKS PASS` (4/4 mutations rejected)
5. `check_independent_pseudoshattering.py`:
   - `RESULT PASS failed=0` (small blocks q<=12, C3 rotation q<=20, C2 subcases q<=16, polynomial decrease certificate for q>=6)
6. `paper/main.tex` (`pdflatex` 2-pass):
   - Exit 0, 0 overfull hbox, 10 pages A4.
7. Lean 4 files formalize arithmetic lemmas only (not Theorems 1–4).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25617438
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
