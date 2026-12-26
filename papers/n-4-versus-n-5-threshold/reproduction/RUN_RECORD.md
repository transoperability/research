# Run Record

Date: December 26, 2026
Version: 1.0.2 (candidate delta revision of released v1.0.1 `10.5281/zenodo.25629272`; Concept DOI `10.5281/zenodo.25615843`)

## Build
- Compiler: `pdflatex -interaction=nonstopmode sample-ocrs-threshold.tex` (3 passes, `lmodern`)
- Output (v1.0.2 candidate): `sample-ocrs-threshold.pdf` (A4, 6 pages, 324,655 bytes, SHA-256 `494a311a9ab0bbf92db14d50fc7efcf177916ba9172306d70f2a8afe8f630cc3`)
- Author header on p. 1: `Henry Chan Jung`, `B2AGI · TRANSOPERABILITY`, both `www.transoperability.com` and `www.transoperability.org`, single `ORCID 0009-0007-6512-3326`, `December 26, 2026 · Version 1.0.2`
- PDF metadata: `Author: Henry Chan Jung`, topical `Keywords` only (no brand/organization terms)
- Right-margin check (`pdftotext -bbox`): worst token `p2 'exact-rational' xMax=539.07/595.28` (`56.21 pt` right margin)

## Reference vs. Candidate PDFs
- Deposited Zenodo v1.0.1 PDF (`10.5281/zenodo.25629272`): SHA-256 `728d8d2ff2533919b8ee45b46d51dc9a342ab9c579a77bbbd887dbb21e57be54` (re-typeset from v1.0.1 source with Tectonic/XeTeX at deposit time).
- Current v1.0.2 candidate PDF (this package): SHA-256 `494a311a9ab0bbf92db14d50fc7efcf177916ba9172306d70f2a8afe8f630cc3` (compiled with `pdflatex`, Concept DOI + previous v1.0.1 DOI only on p. 1).

## Verification
- `scripts/verify_sample_ocrs.py` (`-I -B` vs `-I -B -O`) and `scripts/verify_sample_ocrs.c` (`gcc -std=c99 -O3 -Wall -Wextra -Werror -lm`): byte-identical `SUMMARY passed=60 total=60 status=PASS_ALL FNV1A_64=f8d3dd1304c9855f`; `--negative 1..3`: 3/3 exit `1`.
- `scripts/check_independent_ocrs.py`: strict CLI parsing added in v1.0.2 (`--bogus`, `--mutate 10`, `--mutate abc` all print usage text and exit `2`); syntax-checked (`py_compile`); Parts E1–E4 and F6 (`Phi(1)`) re-evaluated directly in Python `Fraction` matching reported values to 10 decimal places. Full bundled log `logs/check_independent_ocrs.out` (23/23 checks, `RESULT PASS`) is preserved without re-running the ~9 min Part G interval subdivision.
- Lean 4 (`scripts/sample_ocrs.lean`, `logs/sample_ocrs.lean.out`): 16 theorems covering `n <= 4` algebra and elimination identities only; not re-compiled in this environment (no Lean 4 CLI installed).

## Disclosures
- Older 38-weight dual in `scripts/verify_sample_ocrs.py` covers fixed acceptance sets only (0.50110 against all online policies).
- Theorem 2 (`c*(5) <= 272/545`) relies strictly on `dual_general` (Part D) of `scripts/check_independent_ocrs.py` and the `p_i = 0` polynomial-extension convention.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25643059
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
