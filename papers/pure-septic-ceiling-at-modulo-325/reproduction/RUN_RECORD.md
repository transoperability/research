# Run Record

- Version: 1.0.0
- Date: 2026-12-20
- Status: Archived
- Modulus: `3^25 = 847,288,609,443` (delta modulus `3^22 = 31,381,059,609`)
- Verifier: `verification/verify_mod847288609443_septic.py`
- Verifier SHA-256: `a4eb2a472c602dd974fae2935ea717407ed85eb97d9210e5d47b2d05e3d6c10d`
- Verifier stdout SHA-256: `21a94c0672a6b7836524039bf6bfbbe6f22c392e61c647359c397b0bebcfc7ac`
- Dual-mode replay (`-I -B` vs `-I -B -O`): 0-byte diff, `ALL CHECKS PASSED: 50/50` (exit code `0`)
- Mutation tests: 3/3 rejected with exit code `1` (`M1_T24_flip`, `M2_c7_flip`, `M3_m12_flip`)
- PDF build: 3 pages, A4, 403,516 bytes, 0 Overfull boxes, 0 Underfull boxes
- All 3 rendered pages visually inspected.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25424895
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
