# Run Record

- Identifier: MOD278128389443693511257285776231761-DOCOSIC 1.0.1
- Date: 2026-12-24
- Modulus: 3^68 = 278128389443693511257285776231761 (M_D = 3^65 = 10301051460877537453973547267843)
- Block size: B = 3^14 = 4782969 (exact through h = 69 for v_3(2k-1) = 0; PB_direct - PB_quad = 2*3^70 mod 3^72)
- Verifier: verification/verify_mod278128389443693511257285776231761_docosic.py (fractions, sys only)
- Expected output: passed=72 failed=0 (exit code 0)
- Dual-mode determinism: python3 -I -B vs python3 -I -B -O -> 0-byte diff
- Skip-B check: --skip-b -> passed=52 failed=0 SKIPPED_B=1 (exit code 0)
- Mutation checks: --negative, --mutate 1/2/3 -> exit code 1; --bogus -> exit code 2
- LaTeX build: pdflatex (2 passes), A4, 0 errors

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25615758
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
