# Verification Run Record

- **Manuscript:** Free-Exterior Analytic Deprojection for Spherical Mass-Sheet and Force Identifiability
- **Version:** 1.0.0
- **Date:** December 2026
- **Verifier:** `verification/verify_free_exterior_analytic_deprojection.py`
- **Dependencies:** Python 3 standard library only (`fractions`, `hashlib`, `json`, `math`, `sys`); zero `cmath`, zero `float()`, zero `assert`.

## Post-Release Review Summary

- Replaced `cmath` with pure real-arithmetic `_csqrt` and `_cexp` helpers (`math.hypot`, `math.sqrt`, `math.exp`, `math.cos`, `math.sin`) preserving bit-identical `JSON_SHA256` and stdout.
- Added `--negative` CLI failure-trap mode exiting with status code `2` without altering default-mode output.
- Updated page 1 author, URL, version, and placeholder DOI metadata line and added `CITATION.cff`.
- Aligned standalone and archived PDF filenames under single top-level directory `free-exterior-analytic-deprojection-1.0.0/`.

## Execution Matrix

| Command | Exit | Stderr | Result | Stdout SHA-256 |
| --- | --- | --- | --- | --- |
| `python3 -I -S -B -W error verification/verify_free_exterior_analytic_deprojection.py` | 0 | empty | `PASSED=53/53 FAIL=0` | `62303a978ce259de77df9a8bef75502f0d80bb5b0c111fb88f4ad5425b077230` |
| `python3 -O -I -S -B -W error verification/verify_free_exterior_analytic_deprojection.py` | 0 | empty | `PASSED=53/53 FAIL=0` | `62303a978ce259de77df9a8bef75502f0d80bb5b0c111fb88f4ad5425b077230` |
| `python3 -I -S -B -W error verification/verify_free_exterior_analytic_deprojection.py --negative` | 2 | empty | `NEGATIVE_CONTROL_TRIGGERED` | n/a |

- **JSON Payload SHA-256:** `d141fcfbc52970ec58373b3a0182c84e6fd45e171b83f81d0ad0dbcd620e0ef5`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25546366
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
