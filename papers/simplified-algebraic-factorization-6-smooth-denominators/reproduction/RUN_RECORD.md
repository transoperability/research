# Run Record

- **Date:** 2026-12-19
- **Script:** `verification/verify_laurent_denom.py`
- **AST Imports:** `['fractions', 'math', 'sys']` (strictly read-only, zero filesystem writes, zero floating-point operations)
- **4-Way Execution (from `/tmp`):**
  - `python3 -I -B verification/verify_laurent_denom.py` (`PYTHONHASHSEED=1`): `rc=0`, `stderr=0 B`, `stdout` SHA-256 `243014d08a4c742da64adba013684fb5cd7d79f0782b8d79c89e690aa74dafc3`
  - `python3 -I -B -O verification/verify_laurent_denom.py` (`PYTHONHASHSEED=1`): `rc=0`, `stderr=0 B`, identical `stdout` SHA-256
  - `python3 -I -B verification/verify_laurent_denom.py` (`PYTHONHASHSEED=2`): `rc=0`, `stderr=0 B`, identical `stdout` SHA-256
- **Checks:** `TOTAL_EXACT_CHECKS=474`, `N_TERMS=30`, `VERIFY_STATUS=PASS`
- **Key Outputs:**
  - `DP_DR=(-144/5 - 64/5*sqrt(6))`
  - `INV_DP_DR=(3/16 - 1/12*sqrt(6))`
  - `DF_DR=(61440 + 25088*sqrt(6))`
  - `INV_DF_DR=(-5/128 + 49/3072*sqrt(6))`
  - `V2_R29_A=-111`, `V2_R29_B=-83`, `V2_C29_A=-25`, `V2_C29_B=-110`
  - `EXTRA_V3_R_COUNT=15`, `EXTRA_V3_C_COUNT=15`
- **Negative Controls:**
  - `neg1`: `rc=1` (`CHECK_FAILED: deliberate negative test: prime 5 claimed 6-smooth`)
  - `neg2`: `rc=1` (`CHECK_FAILED: v_2(r_10.a) == -(4k - s2(k) - 1)`)
  - `neg3`: `rc=1` (`CHECK_FAILED: v_2(c_12.a) == -v_2(k!)`)
- **PDF Build:** 3-pass `pdflatex` (4 pages A4, zero warnings, zero errors, zero overfull hboxes); all 4 rendered pages visually inspected via `pdftoppm`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25404877
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
