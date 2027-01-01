# Run Record — Version 1.0.0

- **Manuscript:** *Sharp Finite-N Infidelity Bounds and Qubit Asymptotics for Port-Based State Exclusion*
- **Build tool:** `pdflatex` (3-pass deterministic build, `SOURCE_DATE_EPOCH=1798761600`, `TZ=UTC`, verified bit-identical across two independent clean builds)
- **PDF SHA-256:** `307922e4e7ec7867e8818356aafd4389459d5c1375fa5a8ace05dda1fa30d97a` (7 pages, 130557 bytes)
- **Verifier checks:**
  - `python3 -I -S -B -W error verify_pbt_exclusion_sharp_bounds.py` -> exit `0` (`ALL_CHECKS_PASSED_PBT_EXCLUSION_SHARP_BOUNDS`, zero warnings, zero floats, zero `assert` statements)
  - `python3 -I -S -B -O -W error verify_pbt_exclusion_sharp_bounds.py` -> exit `0` (identical output under `-O`)
  - `python3 -I -S -B -W error verify_pbt_exclusion_sharp_bounds.py --negative 1..4` -> exit `1` (all 4 negative controls rejected)
  - `python3 -I -S -B -W error verify_pbt_exclusion_sharp_bounds.py --bogus` -> exit `2` (fail-closed CLI)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25852546
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file pbt-state-exclusion-sharp-bounds_1.0.0.pdf was typeset again with its DOI: 130557 bytes, SHA-256 307922e4e7ec7867e8818356aafd4389459d5c1375fa5a8ace05dda1fa30d97a. SHA256SUMS lists the deposited bytes.
