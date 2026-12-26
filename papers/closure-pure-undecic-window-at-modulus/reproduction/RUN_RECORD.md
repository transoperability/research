# Run Record

- **Status:** Archived
- **Modulus:** `3^36 = 150,094,635,296,999,121` (`delta = 3^33 = 5,559,060,566,555,523`)
- **Verifier:** `verification/verify_mod150094635296999121_undecic.py`
- **Dual-mode check:** `python3 -I -B` vs `python3 -I -B -O` -> `0`-byte diff, `SUMMARY: passed=55 failed=0`
- **Mutation checks:** `3/3` single mutations caught (`rc=1`, `passed=54 failed=1`)
- **Manuscript:** `paper/main.pdf` (3 pages A4, `0` Overfull/Underfull hbox warnings)
- **Hygiene scan:** Zero forbidden tags or draft markers

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25433043
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
