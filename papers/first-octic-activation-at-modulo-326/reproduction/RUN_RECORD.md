# Run Record

- **Status:** Release candidate (`1.0.2`, awaiting peer review)
- **Date:** 2026-12-26
- **Version:** 1.0.2 (revising v1.0.1 `doi:10.5281/zenodo.25510715`, concept `doi:10.5281/zenodo.25424870`)
- **Modulus:** `3^26 = 2541865828329` (delta modulus `3^23 = 94143178827`)
- **Verifier:** `verification/verify_mod2541865828329_octic.py`
- **Verifier SHA-256:** `1f4640e14eada7265d111314f0c16ac7c01df29472375159f9984d49c2d2ef3b`
- **Stdout SHA-256 (`-I -B` and `-I -B -O`):** `c1c87998f1c1346c2b3631ac7f8615d07edc74d782f15c298b10a98d1ae3c79c`
- **Dual-mode diff:** 0 bytes (`RC1=0 RC2=0 DIFF=0 EDIFF=0 ERR1=0 ERR2=0`)
- **Checks passed:** `53/53`
- **Negative control (`--negative`):** exit `1` (`FAIL: c_8 == 2 * 3^22 (mod 3^23)`)
- **Invalid flag (`--bogus`):** exit `2` (`usage: verify_mod2541865828329_octic.py [--negative]`)
- **PDF build:** 3-pass deterministic `pdflatex` (`SOURCE_DATE_EPOCH=1797312000`), 4 pages A4, `473623` bytes, SHA-256 `d0a0ce7e11366e9b84a2b60cfe451e39996b3c0958123f9adf161533da2a4834`, 0 Overfull/Underfull warnings, 0 undefined references

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25641604
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
