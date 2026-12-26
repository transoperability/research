# Run Record

- Verifier: `verification/verify_laurent_q6.py`
- Verifier SHA-256: `8f9350d97070054ed9bc28f33b11c2056e41ff13a02081f08037a68036912735`
- Dual-mode execution:
  - `python3 -I -B verification/verify_laurent_q6.py` → `rc=0`, `stderr=0B`
  - `python3 -I -B -O verification/verify_laurent_q6.py` → `rc=0`, `stderr=0B`
  - `diff` → `0` bytes (byte-identical)
  - `stdout` SHA-256: `264509ef955b1bbeb506f78fd66fa2700ea71742768c12aa357407143885a9eb`
  - Checks: `TOTAL_EXACT_CHECKS=29`, `VERIFY_STATUS=PASS`
- Negative controls:
  - `neg1` (corrupted `c_1`): `rc=1`
  - `neg2` (false lower bound at `v=100`): `rc=1`
  - `neg3` (flipped bracket sign at `v=100`): `rc=1`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25405013
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
