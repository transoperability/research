# Run Record

- Date: 2026-12-21
- Target: M_Y = 3^88 = 969773729787523602876821942164080815560161 (M_D = 3^85 = 35917545547686059365808220080151141317043)
- Verifier: `verification/verify_mod969773729787523602876821942164080815560161_enneacosic.py`
  - Standard mode (`python3 -I -B`): exit 0, `PASSED=195 FAILED=0 VERIFY_STATUS=PASS`
  - Optimized mode (`python3 -I -B -O`): exit 0, `PASSED=195 FAILED=0 VERIFY_STATUS=PASS`
  - Mode diff: 0 bytes
  - Stdout SHA-256: `3aeb263ec9447898bc1499546db472b69e4b4bea90252aea0bd8c70e2b81730a`
  - Mutation checks (`--mutate 1,2,3`): 3/3 rejected with exit 1
- Build: 2-pass `pdflatex` (3 pages, A4)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25491103
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
