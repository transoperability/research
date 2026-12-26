# Run Record

- Target modulus: `3^45 = 2,954,312,706,550,833,698,643`
- Difference modulus: `3^42 = 109,418,989,131,512,359,209`
- Verifier: `verification/verify_mod2954312706550833698643_tetradecic.py`
- Result: `passed=77 failed=0` (`python3 -I -B` and `python3 -I -B -O`, 0-byte diff)
- Negative controls: `c14_u27`, `mm_tri`, `y_366` each exit `rc=1` (`passed=76 failed=1`)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25444219
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
