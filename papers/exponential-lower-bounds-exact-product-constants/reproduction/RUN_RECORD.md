# Verification Run Record (v1.0.1)

- **Manuscript**: `entropic-pfr-exponential-lower-bounds-1.0.1.pdf` (8 pages, A4, 475953 bytes, SHA-256 `180441e7b5f0bafd5519d9dc69311e9a57e6fa8316e9ff334749a5cc108122b6`)
- **LaTeX build**: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (Producer: `pdfTeX-1.40.24`, CreationDate: `Thu Dec 24 08:02:24 2026 UTC`) — 0 warnings, 0 overfull/underfull hboxes.
- **Pure-integer Python 3 verifier** (`verify_abbe_viazovska_2411_13493.py`, unchanged from v1.0.0, SHA-256 `cfcbfb37b4dec467b0527afb20cdb02d5c4dd3c0aec2d30dacbf75c05573bbe3`):
  - `python3 -I -S -B -W error verify_abbe_viazovska_2411_13493.py`: exit 0, `PASSED=60 FAILED=0 TOTAL=60`, `FNV1A_64=e54d0e799ed1ca6d`.
  - `python3 -O -I -S -B -W error verify_abbe_viazovska_2411_13493.py`: exit 0, byte-identical stdout, empty stderr.
  - Negative controls: `--negative 1` (exit 1, `FNV1A_64=fc6f1c6192898be8`), `--negative 2` (exit 1, `FNV1A_64=ea225eddf3f4aa74`), `--negative 3` (exit 1, `FNV1A_64=d9e2efdc69c5461c`).
- **Independent C verifier** (`verify_abbe_viazovska_2411_13493.c`, unchanged from v1.0.0, SHA-256 `bda33c6e1acb68ee80d136cd6d420ff4aece39fac0135013eb775d24b4874bb9`):
  - `gcc -O2 -Wall -Wextra verify_abbe_viazovska_2411_13493.c`: 0 warnings, exit 0, `PASSED=60 FAILED=0 TOTAL=60`, `FNV1A_64=e54d0e799ed1ca6d`.
- **Independent floating-point grid checker** (`check_independent_pfr_rm.py`, unchanged from v1.0.0, SHA-256 `3632ebefa048033ee01b765e64c3297e2e3b5d863087cfab79c7a46a31967a9d`):
  - `python3 check_independent_pfr_rm.py`: exit 0, `CHECKS=31 FAILED=0`.
- **Lean 4 supporting integer algebra** (`abbe_viazovska_2411_13493_entropic_pfr.lean`, unchanged from v1.0.0, SHA-256 `96bc5e4be99cc030dc8badc1696477b71fa42df035d536394f26aa2af63efff6`):
  - 16 theorems (`thm01`–`thm16`) plus one auxiliary lemma (`int_sq_nonneg`), zero `sorry`, supporting integer algebra only.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25593691
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
