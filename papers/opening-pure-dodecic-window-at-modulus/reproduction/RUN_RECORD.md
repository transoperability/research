# Run Record

- **Version:** 1.0.1 (post-release review patch over 1.0.0, DOI 10.5281/zenodo.25436302)
- **Modulus:** $3^{37} = 450{,}283{,}905{,}890{,}997{,}363$ (delta $3^{34} = 16{,}677{,}181{,}699{,}666{,}569$)
- **Verifier:** `verification/verify_mod450283905890997363_dodecic.py` (unchanged from 1.0.0)
- **Stdlib imports:** `fractions`, `math`, `sys` (read-only, zero floats/asserts/eval/exec)
- **Dual-mode check:** `python3 -I -B` vs `python3 -I -B -O` -> `0`-byte diff, `SUMMARY: passed=57 failed=0`
- **Exact unit check:** `C_11 = 58786`, `-C_11 / 2^11 mod {3, 9, 27, 81} = {1, 4, 22, 22}`
- **Date:** 2026-12-22

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25510056
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
