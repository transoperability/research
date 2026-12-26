# Run Record

- Manuscript: `MOD10301051460877537453973547267843-HENICOSIC`
- Modulus: `M_Y = 3^65 = 10301051460877537453973547267843`
- Difference modulus: `M_D = 3^62 = 381520424476945831628649898809`
- Check modulus: `M_CHK = 3^68 = 278128389443693511257285776231761`
- Ceiling modulus: `M_CEIL = 3^72`
- Block size: `B = 3^14 = 4782969` (exact through `3^69`, breaks at `2 * 3^70 mod 3^72`)
- Verifier: `verification/verify_mod10301051460877537453973547267843_henicosic.py`
- Result: `passed=59 failed=0` (dual-mode deterministic: `-I -B` vs `-I -B -O`)
- Mutation tests: `3/3` single-mutation tests failed with exit code `1`
- Date: `2026-12-21`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25538877
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
