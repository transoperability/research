# Run Record — First Tetracosic Congruence Modulo $3^{75}$

- **Modulus ($M_Y$):** `3^75 = 608266787713357709119683992618861307`
- **Reduced difference modulus ($M_D$):** `3^72 = 22528399544939174411840147874772641`
- **Version:** `1.0.1` (24 December 2026)
- **Concept DOI:** `10.5281/zenodo.25542819` (previous version 1.0.0: `10.5281/zenodo.25542820`)
- **Engine:** `B_16 = 3^16 = 43046721` (`v_3(BS_1 - B^2 e_2) = 79`, leading digit `2`; defect law `5r - 1` checked for `r = 14, 15, 16`)
- **Tower:** `57 <= m <= 63` (`h = 70..75` alternating `u_h = 1, 2, 1, 2, 1, 2`, `m = 62` exact coincidence `2 * 3^74`, `m = 63` zero mod `3^75`)
- **Verifier:** `verification/verify_mod608266787713357709119683992618861307_tetracosic.py`
  - Checks: `passed=95 failed=0`
  - Dual-mode (`-I -B` vs `-I -B -O`): `0-byte diff`, empty stderr
  - Stdout SHA-256: `a1f3a9ace8098707ddcdc256664ef70fd6a9ba4979e1f88e70bc2748e3ed2300`
  - Mutation tests (`--mutate 1, 2, 3`): exit code `1` each (`passed=94 failed=1`); unknown CLI arguments: exit code `2`
- **Scope:** Exact arithmetic over tested range `0 <= k < 120` modulo `3^75` / `3^72`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612791
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
