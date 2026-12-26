# Run Record

- **Status:** Candidate revision
- **Date:** 2026-12-26
- **Version:** 1.0.2
- **Modulus:** `3^28 = 22876792454961` (delta modulus `3^25 = 847288609443`)
- **Verifier:** `verification/verify_mod22876792454961_nonic.py`
- **Verifier SHA-256:** `c0e76c42893fccab7fdcfa346f8a3606cc35820181b1ba68bbfe1d6b3198a113`
- **Stdout SHA-256 (`-I -B` and `-I -B -O`):** `10c4ef1d88bdb1105d4a97fd044aacbcf0b019aeac5c93338d84e651e5f8ccd7`
- **Dual-mode diff:** 0 bytes
- **Checks passed:** `58/58`
- **Negative mutation tests (`--negative`):** `3/3` detected, exit code `1` (`M1_T28_flip`, `M2_Q3_9_flip`, `M3_m15_flip`)
- **Invalid CLI (`--bogus`):** exit code `2`
- **PDF build:** `pdflatex` (3 passes), `453,674` bytes, `0` Overfull warnings, `0` Undefined references
- **Baseline Zenodo records:** v1.0.1 (`10.5281/zenodo.25510673`), v1.0.0 (`10.5281/zenodo.25426978`), Concept DOI (`10.5281/zenodo.25426977`)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25640577
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
