# Run Record

- **Work item:** Refutation of the `v_3 <= 15` Barrier at Precision `3^16 = 43,046,721`
- **Version:** `1.0.0`
- **Date:** `2026-12-19`
- **Archive status:** Archived
- **Verifier command:** `python3 verification/verify_mod43046721_break16.py`
- **Verifier result:** `TOTAL: 20/20 PASS` (`DIFF=0`)
- **Verifier file SHA-256:** `d2e319d634a32f6cf463685c1b29d68e43e2e23f1e38a280667084e645950098`
- **Verifier stdout SHA-256:** `159b3556b983485f26f193531a4a936b211db943911a9d16afa9500f26288aee`
- **Adversarial mutations:** 3/3 failed with exit code 1 (`flip_d1_t40`, `flip_d2_t40`, `corrupt_Q3_p5_omitted`).
- **PDF build:** `pdflatex` (2 passes), 2 pages A4, 0 warnings, 0 errors, 0 Overfull boxes; both rendered PNG pages visually inspected.
- **Dependencies:** Pure Python 3.9+/3.12+ standard library (`fractions`, `sys`); zero floating-point operations, zero assertions, zero dynamic evaluation, zero file writes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25416528
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
