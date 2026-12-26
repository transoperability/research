# Verification Run Record (Version 1.0.0)

- **Date**: 2026-12-25
- **Python**: Python 3 (isolated dual-mode `-I -B` and `-I -B -O`)
- **LaTeX**: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (7 pages A4, 0 warnings, 0 overfull/underfull boxes).

## Verifier Results
1. `verify_abp_rational.py`:
   - `python3 -I -B verify_abp_rational.py`: PASS (`16/16 PASS`, exit 0)
   - `python3 -I -B -O verify_abp_rational.py`: PASS (`16/16 PASS`, exit 0)
   - Negative & mutation controls (`--negative`, `--mutate 1`, `--mutate 2`, `--mutate 3`, `--mutate 4`, `--mutate 99`): all exit 1 as expected.
2. `check_independent_abp.py`:
   - `python3 -I -B check_independent_abp.py`: PASS (`0 failed; mutate=0`, exit 0)
   - `python3 -I -B -O check_independent_abp.py`: PASS (`0 failed; mutate=0`, exit 0)
   - Mutation controls (`--mutate 1` through `--mutate 8`): all exit 1 as expected.
3. Lean 4 archival files (`AbpRational.lean`, `CondMatSoftABP.lean`):
   - Included unmodified with pre-recorded Lean 4.35 `.out` logs; not re-compiled locally because `lean` is not installed in the build environment.
   - Scope note: Theorem 1 for general real `beta > 1` is proved analytically in Section 2 and is not formalized in Lean 4.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25621200
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
