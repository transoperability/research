# Run Record

- **Archive status:** Archived
- **Modulus:** $3^{39} = 4{,}052{,}555{,}153{,}018{,}976{,}267$ (delta $3^{36} = 150{,}094{,}635{,}296{,}999{,}121$)
- **Verifier:** `verification/verify_mod4052555153018976267_dodecic.py`
- **Stdlib imports:** `fractions`, `math`, `sys` (read-only, zero floats/asserts/eval/exec)
- **Dual-mode check:** `python3 -I -B` vs `python3 -I -B -O` -> `0`-byte diff, `SUMMARY: passed=66 failed=0`
- **Mutation tests:** `3/3` single-mutation tests failed cleanly (`rc=1`)
- **Date:** 2026-12-20

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25436613
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
