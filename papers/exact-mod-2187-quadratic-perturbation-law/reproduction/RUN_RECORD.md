# Run Record

- **Date:** 2026-12-19
- **Verifier:** `verification/verify_mod2187_exc5.py`
- **Imports:** `fractions`, `math`, `sys` (stdlib only, read-only, zero floats/asserts/eval/exec)
- **Checks:** `73/73` exact checks (`7 + 2 + 51 + 13 = 73`)
- **Exit Code:** `0` (4-way isolated `/tmp` reproducibility verified, 3.70–3.81 s)
- **Stdout SHA-256:** `510d265fdf14d34c065283338e2ca7226b130fff2950d76fe18600283b6e95f4`
- **Negative Mutation Tests:** `neg1_S7_perturb`, `neg2_Q81_shift`, `neg3_quad_wrong` — all exit code `1`
- **Key Outputs:**
  - `Q81_COEFFS: [0, 0, 10, 47, 47, 51, 54]`
  - `S7_EXACT: 566193/32`
  - `M122_Y2187: [1188, 1458, 702]` (`v3 = [3, 6, 3]`)
  - `SPLITTING_SAMPLES: [(0, 1458), (1, 1458), (3, 0), (4, 0), (9, 0), (10, 0), (12, 1458), (13, 1458), (27, 0), (28, 0), (30, 1458), (31, 1458)]`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25406211
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
