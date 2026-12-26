# RUN_RECORD — 25541697 v1.0.1

- Date: 2026-12-25 (KST)
- Concept DOI: 10.5281/zenodo.25541696
- Prior v1.0.0 DOI: 10.5281/zenodo.25541697
- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- Release edition: Version 1.0.1 (reproduction archive)

## Verifier Execution Summary
- Script: `verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py`
- AST imports: `['fractions:Fraction', 'sys']` (0 `math`, 0 floats, 0 `assert`, 0 unsafe calls)
- `python3 -I -B`: `PASSED=102 FAILED=0`, `VERIFY_STATUS=PASS`, `rc=0`
- `python3 -I -B -O`: `PASSED=102 FAILED=0`, `VERIFY_STATUS=PASS`, `rc=0` (byte-for-byte identical)
- `--skip-b`: `B21_STATUS=SKIPPED`, `PASSED=98 FAILED=0`, `rc=0`
- `--negative`: `FAIL: c_34_unit_mod3`, `PASSED=101 FAILED=1`, `rc=1`
- `--mutate 1`: `FAIL: T_103`, `PASSED=101 FAILED=1`, `rc=1`
- `--mutate 2`: `FAIL: Q3_34_exact_30`, `PASSED=101 FAILED=1`, `rc=1`
- `--mutate 3`: `FAIL: B21_defect_v3_104`, `PASSED=101 FAILED=1`, `rc=1`
- `--bogus`: `ERROR: unknown argument: '--bogus'`, `rc=2`

## PDF Build
- Two-pass `pdflatex` on `paper/main.tex`: 6 pages A4, zero errors, zero overfull boxes, zero undefined references.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25616599
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
