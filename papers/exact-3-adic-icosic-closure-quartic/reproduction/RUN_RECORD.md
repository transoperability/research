# Run Record

- Manuscript: `MOD3433683820292512484657849089281-ICOSIC`
- Version: `1.0.1` (`2026-12-24`)
- Modulus: `M_Y = 3^64 = 3433683820292512484657849089281`
- Difference modulus: `M_D = 3^61 = 127173474825648610542883299603`
- Check modulus: `M_CHK = 3^67 = 92709463147897837085761925410587`
- Block size: `B = 3^13 = 1594323` (single-block product exact mod `3^65`; full evaluator exact through target modulus `h = 64` for `v_3(2k-1) <= 1`; upgrade to `B = 3^14` required at `h = 65`)
- Verifier: `verification/verify_mod3433683820292512484657849089281_icosic.py`
- Sub-block optimization: exact degree-9 polynomial at `b = 3^7 = 2187` modulo `3^67` (`(3^7)^10 = 3^70 ≡ 0 mod 3^67`)
- Full replay (`-I -B` and `-I -B -O`): `passed=80 failed=0` (~2.1 s, byte-identical stdout, stderr empty)
- Full stdout SHA-256: `a682261c9f7edd7effe868b25f28e1d7a861a942f9831e4d224514d23bc34c80`
- Fast prefix replay (`--skip-b`, dual-mode): `passed=60 failed=0 SKIPPED_B=1`, stdout SHA-256 `0f20a0c723b58410d91b0a3265339202d6238565f8962e6d3358a7e6f5b4d2e5`
- Mutation tests: `--negative` / `--mutate 1` exit `1`, `--mutate 2` exit `1`, `--mutate 3` exit `1`; `--bogus` exit `2`
- Prior released version: `1.0.0`, https://doi.org/10.5281/zenodo.25541205
- Concept DOI: https://doi.org/10.5281/zenodo.25541204

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25615578
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
