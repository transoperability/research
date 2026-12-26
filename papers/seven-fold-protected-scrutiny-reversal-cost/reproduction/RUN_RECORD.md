# Verification Run Record (Version 1.0.2)

- Date: 2026-12-21
- Version: 1.0.2 (`doi:10.5281/zenodo.25487897`)
- Previous version (v1.0.1): `doi:10.5281/zenodo.25338420`
- PDF build: `pdflatex` (2 passes, 10 pages, 495168 bytes, SHA-256 `728443167c1f37687ae389785eb01af017f492c1474af29b066204a55750e765`, 0 warnings, 0 overfull/underfull boxes)
- Dual-mode replay across all 3 standard-library scripts: `python3 -I -S -B` vs `python3 -O -I -S -B` -> exit 0, 0 stderr bytes, `DIFF=0`

## Unchanged Verification Scripts (Byte-Identical to v1.0.1)

1. `verification/verify_protected_scrutiny_reversal.py`
   - Script SHA-256: `eecb5411a5fe847361cd7b37cd1f116a779fb7efd0deb6c41ff4bb84bf219878`
   - Stdout SHA-256: `e196c27eb2bafc6efc97bd9176abe31ddf5dc2ecd3679b334dcbe9cdddbe3fca`
2. `verification/verify_critical_crossing_index.py`
   - Script SHA-256: `25975008290683409922fea7a704736f74596702ce0e42a343780b5cf1443d21`
   - Stdout SHA-256: `e1a4645ae1ad124f92cd6674dbd7eddfd17ebcf88bb41eaf812b1c549d1549aa`
3. `verification/verify_crossing_staircase.py`
   - Script SHA-256: `2186f73c1dac06fba7269435ff3c8c8eef5fbeddad12a77680ac37d97525fb1c`
   - Stdout SHA-256: `31ec2970a445305f7ab1ff827571acfcfa29925f9e61c172f0e5361d151b9238`

## Summary of Version 1.0.2 Revisions (Post-Release Review)

1. Corrected the printed decimal approximation of `233^17 * 82500` in Stage 1 of the proof of Theorem 3 from `1.4666 x 10^45` to `1.4505 x 10^45` (exact integer inequality `233^17 * 82500 > 5459 * 200^18` and all downstream bounds remain unchanged).
2. Upgraded the proof of Theorem 7(2) from a local derivative check at `s = 3-` to a global monotonicity proof on `(1, 3)` via the concave quadratic numerator `N_m(s) = -(m-2)s^2 + (2m+1)s - (m-1)`.
3. Clarified in the Abstract that the universal AM-GM envelope `C_m < 1089/320000` applies for `m >= 18`, while `m = 16, 17` are certified by exact rational brackets, and standardized the Acknowledgments and AI Disclosure statements.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25487897
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
