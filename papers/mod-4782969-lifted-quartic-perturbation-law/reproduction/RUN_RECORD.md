# Run Record

- Date: 2026-12-19 (18:20 KST / 09:20 UTC)
- Version: 1.0.0
- Status: EXTERNAL_RELEASE: candidate at submission (released as 1.0.0)
- Verifier: `verification/verify_mod4782969_quartic.py`
  - Imports: `fractions`, `sys` (standard library only; zero float, zero assert, zero file writes)
  - Execution: `66/66 PASS` in `0.611 s`
  - Dual-mode (`python3 -I -B` vs `python3 -I -B -O`): `DIFF=0`
  - Stdout SHA-256: `999f8eba369b633c8c8108ffceaedf49d71429ca0c7eacea089f5cc6dc4bee63`
  - Adversarial mutations: 3/3 cleanly aborted with exit code 1
    1. Zeroing `T_13` -> `FAIL: T_13 mod 4782969`
    2. Reverting quartic coeff `5 -> 2` -> `FAIL: lifted quartic law vs direct Hensel 0<=k<120`
    3. Doubling `d_3=1` prefactor -> `FAIL: d3=1 block t=1 q'=127 k=278116`
- PDF: `paper/main.pdf` (3 pages, A4, 0 warnings, 0 errors, 0 Overfull boxes; visually inspected all 3 pages)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25413683
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
