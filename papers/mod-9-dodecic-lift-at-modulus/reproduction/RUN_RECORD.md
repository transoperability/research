# Run Record

- **Archive status:** Archived
- **Modulus:** $3^{38} = 1{,}350{,}851{,}717{,}672{,}992{,}089$ (delta $3^{35} = 50{,}031{,}545{,}098{,}999{,}707$)
- **Verifier:** `verification/verify_mod1350851717672992089_dodecic.py`
- **Stdlib imports:** `fractions`, `math`, `sys` (read-only, zero floats/asserts/eval/exec)
- **Dual-mode check:** `python3 -I -B` vs `python3 -I -B -O` -> `0`-byte diff, `SUMMARY: passed=65 failed=0`
- **Mutation tests:** `3/3` single-mutation tests failed cleanly (`rc=1`, `passed=64 failed=1`)
- **Date:** 2026-12-20

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25482325
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
