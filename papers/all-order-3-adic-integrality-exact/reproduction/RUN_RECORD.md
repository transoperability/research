# Verification Run Record

- Script: `verification/verify_adic_laws.py`
- Environment: Python 3 standard library only (`fractions`, `math`, `sys`); zero floating-point operations, zero assertions, zero file writes.
- Isolated `/tmp` 4-way runs:
  - `-I -B`: rc=0, 25.28s, stderr=0B
  - `-I -B -O`: rc=0, 26.75s, stderr=0B
  - `-I -B` (`PYTHONHASHSEED=1`): rc=0, 26.05s, stderr=0B
  - `-I -B` (`PYTHONHASHSEED=2`): rc=0, 25.62s, stderr=0B
- Byte-identical stdout SHA-256: `ac3f0badc80c96b1e51681ed54aa2a20a7e6d54ee1c701a86f816bea3b7a0121`
- Key stdout metrics:
  - `ADIC_LAWS_STATUS=PASS`
  - `ORDER_N=40`
  - `TOTAL_EXACT_CHECKS=591`
  - `TWO_ADIC_LAWS_VERIFIED=8/8`
  - `MOD8_LAWS_VERIFIED=2/2`
  - `KUMMER_3ADIC_RB=39/39`
  - `EXTRA_CB_VS_RB_DIFF=[(16, -13, -14)]`
- Negative controls: `neg1` (rc=1), `neg2` (rc=1), `neg3` (rc=1).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25404820
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
