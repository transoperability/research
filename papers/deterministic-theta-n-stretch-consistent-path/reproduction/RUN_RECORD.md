# Verification Run Record (v1.0.0)

- **Manuscript**: `consistent-path-systems-sqrt-n-stretch-1.0.0.pdf` (6 pages, A4, 443012 bytes, SHA-256 `894d39941c60d94d7d189c6d8d62030ec3f84eea93605251628c04046f587379`)
- **LaTeX build**: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (Producer: `pdfTeX-1.40.24`, CreationDate: `Thu Dec 24 08:47:47 2026 UTC`) — 0 warnings, 0 overfull/underfull hboxes.
- **Pure-integer Python 3 verifier** (`verify_cizma_linial_2601_21982.py`, SHA-256 `b0618f0c0b4b50ac185456bfc5e44f727ac393ee87f9c6fbb66cc266b79221ef`):
  - AST audit: 0 float literals, 0 `float()` calls, 0 `assert` statements.
  - `python3 -I -S -B -W error verify_cizma_linial_2601_21982.py`: exit 0, `PASSED=60 FAILED=0 TOTAL=60`, `FNV1A_64=e2fc973dd8ac5ef1`.
  - `python3 -O -I -S -B -W error verify_cizma_linial_2601_21982.py`: exit 0, byte-identical stdout, empty stderr.
  - Negative controls: `--negative 1` (exit 1, `FNV1A_64=1c027f249f2fa55c`), `--negative 2` (exit 1, `FNV1A_64=464e4e23a4b41807`), `--negative 3` (exit 1, `FNV1A_64=e409021cf0e3e178`).
- **Independent C verifier** (`verify_cizma_linial_2601_21982.c`, SHA-256 `f44a8e10bb4ff5df123f2f8a0a33ccf16649031561bbb7ff3ba122b7af3cafe2`):
  - `gcc -O2 -Wall -Wextra verify_cizma_linial_2601_21982.c`: 0 warnings, exit 0, byte-identical stdout to Python (`PASSED=60 FAILED=0 TOTAL=60`, `FNV1A_64=e2fc973dd8ac5ef1`).
- **Independent exact checker** (`check_independent_path_systems.py`, SHA-256 `da5d876cf44925ac39071f1e007dd636ed9645fb05012ece88f554b1184ea04f`):
  - `python3 -I -B check_independent_path_systems.py`: exit 0, `SUMMARY total=78 fail=0` (including 3,045 lifts across 561 consistent path systems on K_4, C_5, K_{2,3}, W_4); all 6 mutation controls `--mutate 1..6` exit 1.
- **Lean 4 supporting integer lemmas** (`cizma_linial_2601_21982_metric_path_systems.lean`, SHA-256 `763ee2abddd966886b069fc2201a211fe02b45ec37faa1066fd21318e39ec439`):
  - 16 public theorems (`thm01`–`thm16`) plus 5 private helper lemmas, zero `sorry`, supporting integer and modular arithmetic only.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25595230
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
