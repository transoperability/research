# Run Record — Version 1.0.0

- Date (UTC): 2026-12-24
- Manuscript: `paper/main.tex` -> `paper/main.pdf` (8 pp., A4, 3-pass `pdflatex`, 0 errors, 0 warnings, 0 overfull boxes).
- Primary independent checker: `python3 verification/check_independent_sparseeq.py`
  - Result: `checks 8 passed 8` (exact integer/rational arithmetic; zero floats, zero asserts; imports: `fractions`, `itertools`, `math`, `sys`).
- Companion verifier: `python3 verification/verify_sparseeq.py`
  - Result: `SUMMARY passed=60 failed=0 total=60`, `FNV1A_64=feade2df061d5ce7`, `STATUS=PASS_ALL` (imports: `sys`; zero floats, zero asserts).
  - Note: prints older, weaker tower heights and the rounded `C = 60` comparison; paper tables use `check_independent_sparseeq.py` exclusively.
- Lean 4 archive: `lean/SparseEqLemmas.lean` and `lean/SparseEqLemmas.out` archived verbatim (16 declarations, core Lean 4 only, arithmetic only; Lean 4 compiler not installed in the packaging environment).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25615879
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25627569
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
