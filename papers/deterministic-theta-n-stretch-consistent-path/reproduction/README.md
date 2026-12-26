# Deterministic Theta(sqrt(n)) Stretch for Consistent Path Systems and Connected Topological-Minor Closure (v1.0.0)

## Contents
- `consistent-path-systems-sqrt-n-stretch-1.0.0.pdf` — 6-page A4 note (compiled from `main.tex`, 443012 bytes, SHA-256 `894d39941c60d94d7d189c6d8d62030ec3f84eea93605251628c04046f587379`).
- `main.tex` — LaTeX source (3-pass `pdflatex`, 0 warnings, 0 overfull/underfull hboxes).
- `verify_cizma_linial_2601_21982.py` — Pure-integer Python 3 verifier (60 checks, 0 floats, 0 asserts, dual-mode `-I -S -B -W error` vs `-O -I -S -B -W error`, plus planted negative controls `--negative 1/2/3`).
- `verify_cizma_linial_2601_21982.c` — Independent C implementation (`gcc -O2 -Wall -Wextra`), producing the identical 60-check digest `FNV1A_64=e2fc973dd8ac5ef1`.
- `check_independent_path_systems.py` — Independent exact integer and `Fraction` checker (78 checks, including 3,045 subdivision-and-leaf lifts across all consistent path systems on $K_4, C_5, K_{2,3}, W_4$, plus 6 mutation controls `--mutate 1..6`).
- `cizma_linial_2601_21982_metric_path_systems.lean` — Lean 4 file formalizing 16 supporting integer/modular theorems (`thm01`–`thm16`) plus 5 private helper lemmas (zero `sorry`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Verification Commands
```bash
python3 -I -S -B -W error verify_cizma_linial_2601_21982.py
python3 -O -I -S -B -W error verify_cizma_linial_2601_21982.py
python3 -I -S -B -W error verify_cizma_linial_2601_21982.py --negative 1
python3 -I -S -B -W error verify_cizma_linial_2601_21982.py --negative 2
python3 -I -S -B -W error verify_cizma_linial_2601_21982.py --negative 3
gcc -O2 -Wall -Wextra verify_cizma_linial_2601_21982.c -o verify_c && ./verify_c
python3 -I -B check_independent_path_systems.py
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25595230
