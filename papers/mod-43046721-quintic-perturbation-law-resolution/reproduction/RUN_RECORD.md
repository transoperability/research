# Run Record

- **Work item:** Mod-43,046,721 (`3^16`) Quintic Perturbation Law and Resolution of `v_3(y_100969) = 15`
- **Version:** `1.0.0`
- **Date:** `2026-12-19`
- **Archive status:** Archived
- **Verifier command:** `python3 verification/verify_mod43046721_quintic.py`
- **Verifier result:** `TOTAL: 50/50 PASS` (`DIFF=0`, runtime `2.804s`)
- **Verifier file SHA-256:** `25308a855f1e918d747e1456a363cfde0f30eaf6c32ae8539bd78777822fecc0`
- **Verifier stdout SHA-256:** `a689adb457bba68d04bf944210fa8f99132c2b78ddb5c91c36356ecc3388c432`
- **Adversarial mutations:** 3/3 failed with exit code 1 (zero quintic coeff, wrong `v_3(T_19)`, flipped `q' = 46` multiplicity).
- **PDF build:** `pdflatex` (2 passes), 3 pages A4, 0 warnings, 0 errors, 0 Overfull boxes; visually inspected all 3 rendered pages.
- **Dependencies:** Pure Python 3.9+/3.12+ standard library (`fractions`, `sys`); zero floating-point operations, zero assertions, zero dynamic evaluation, zero file writes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25416611
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
