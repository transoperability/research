# Verification Run Record

- Script: `verification/verify_global_negativity.py`
- Environment: Python 3 standard library only (`fractions`, `math`, `sys`); zero floating-point operations, zero assertions, zero file writes.
- Isolated `/tmp` 4-way runs:
  - `-I -B`: rc=0, 23.24s, stderr=0B
  - `-I -B -O`: rc=0, 25.41s, stderr=0B
  - `-I -B` (`PYTHONHASHSEED=1`): rc=0, 24.71s, stderr=0B
  - `-I -B` (`PYTHONHASHSEED=2`): rc=0, 21.84s, stderr=0B
- All 4 stdout SHA-256 digests identical: `fb17628b0cf78bb862af8d528b48dbf2924e1c236859672a8dd596932b335944`
- Key stdout metrics:
  - `GLOBAL_NEGATIVITY_STATUS=PASS`
  - `TOTAL_EXACT_CHECKS=20`
  - `ASYMPTOTIC_T0=1/128`
  - `ALPHA2_HI=-0.0014597800`
  - `M_CUBIC_BOUND=0.11241387`
  - `ASYMPTOTIC_MARGIN=0.0005815467`
  - `TAIL_RATIO_SUM_AT_HALF=0.53121201`
  - `TOTAL_INTERVALS=30871` (`20332` S_4 + `8152 + 1950 + 437` H)
  - `UB_AT_T1=-1.07522169`
- Negative controls: `neg1` (rc=1), `neg2` (rc=1), `neg3` (rc=1).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25404923
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
