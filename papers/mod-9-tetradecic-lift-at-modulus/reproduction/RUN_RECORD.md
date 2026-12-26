# Run Record

- Target modulus: `3^44 = 984,770,902,183,611,232,881`
- Difference modulus: `3^41 = 36,472,996,377,170,786,403`
- Verifier: `verification/verify_mod984770902183611232881_tetradecic.py`
- Result: `passed=80 failed=0` (`python3 -I -B` and `python3 -I -B -O`, 0-byte diff)
- Negative controls: `c14_u9`, `mm_tri`, `y_366` each exit `rc=1` (`passed=79 failed=1`)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25445238
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
