# Run Record

- **Date:** 2026-12-19
- **Verifier:** `verification/verify_mod729_tower.py`
- **Imports:** `fractions`, `math`, `sys` (stdlib only, read-only, zero floats/asserts/eval/exec)
- **Checks:** `97/97` exact checks (`5 + 31 + 41 + 20 = 97`)
- **Exit Code:** `0` (4-way isolated `/tmp` reproducibility verified)
- **Stdout SHA-256:** `d9c2ee9e8e7899df267586ed95a3dbf309d711692a49aed8c5d80e8723299b6f`
- **Negative Mutation Tests:** `neg1_S6_perturb`, `neg2_P27_shift`, `neg3_m365_val` — all exit code `1`
- **Key Outputs:**
  - `S6_EXACT: -45291/16`
  - `P27_COEFFS: [0, 0, 10, 20, 20, 24]`
  - `M41_Y729: [351, 567, 594]` (`v3 = [3, 4, 3]`)
  - `M122_Y729: [459, 0, 702]` (`v3 = [3, >=6, 3]`)
  - `M284_Y729: [459, 648, 216]` (`v3 = [3, 4, 3]`)
  - `M365_Y729: [27, 486, 513]` (`v3 = [3, 5, 3]`)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25497096
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
