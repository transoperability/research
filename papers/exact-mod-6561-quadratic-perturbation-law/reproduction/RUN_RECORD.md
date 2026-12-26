# Run Record

- Date: 2026-12-19
- Version: 1.0.0
- Verifier: `verification/verify_mod6561_exc5.py`
- Result: `CHECKS_PASSED: 23/23` (exit code `0`, deterministic across repeated runs)
- Stdout SHA-256: `0a6ef779a4e932792040ef7cc0465c2f210d2b52aaf82340b6816738cc23b9c3`
- Negative Mutation Checks:
  - `perturb_S9`: exit code `1` (`FAIL: exact_S_mod6561_9`)
  - `wrong_Q9_sq`: exit code `1` (`FAIL: Q9_sq_mod9`)
  - `assume_v7_uniform`: exit code `1` (`FAIL: exc5_mod6561_q1`)
- PDF Compile: `pdflatex` (2 passes), 3 pages A4, visually inspected via `pdftoppm`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25407260
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
