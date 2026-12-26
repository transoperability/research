# Verification Run Record

- **Date**: 2026-12-26
- **Dual-Mode Execution**: `python3 -I -B verification/verify.py` vs `python3 -I -B -O verification/verify.py` (`DIFF=0`)
- **Result**: `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 exact=5 large=3 neg=2 total=15`
- **Notes**: Read-only pure-integer verifier (no `os` import, no `json` import, no file writes).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25642733
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
