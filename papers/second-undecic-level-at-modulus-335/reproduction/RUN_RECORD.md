# Run Record

- **Version:** `1.0.1` (2026-12-22, post-release review revision)
- **Status:** Archived
- **Modulus:** `3^35 = 50,031,545,098,999,707` (`delta = 3^32 = 1,853,020,188,851,841`)
- **Verifier:** `verification/verify_mod50031545098999707_undecic.py`
- **Dual-mode check:** `python3 -I -B` vs `python3 -I -B -O` -> `0`-byte diff, `SUMMARY: passed=58 failed=0`
- **Stdout SHA-256:** `a2ff1a282903f5f25c0366e63438e6ce7c0c853b5b877e934255ff1feb2a0c60`
- **Mutation check:** Changing `c_11_unit_mod_27_eq_26` back to `== 8` is caught (`rc=1`, `SUMMARY: passed=57 failed=1`).
- **Manuscript:** `paper/main.pdf` (3 pages A4, `0` Overfull/Underfull hbox warnings)
- **Hygiene scan:** Zero forbidden tags or draft markers

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25510072
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
