# Run Record — Version 1.0.5 (post-release review revision)

- **Manuscript:** *Multi-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary*
- **Concept DOI:** `10.5281/zenodo.25445507` (previous v1.0.4 DOI: `10.5281/zenodo.25871626`)
- **Build engine:** `pdflatex` (pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian), 3-pass deterministic build with `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`, verified bit-identical across two independent clean builds)
- **Log cleanliness:** `CLEAN_LOG_HITS=0` (zero Overfull/Underfull/Warning/Undefined/Missing/Error lines)
- **Bundled PDF artifact:** `multioutlier-knapsack-phase-diagrams_1.0.5.pdf` (9 pages A4, 195929 bytes, SHA-256 `c79ed286f655626705f7399702187394e5f8a42f71f14baa7e192365153d4d69`; identical to the standalone PDF and listed in `SHA256SUMS`)
- **Python runtime:** Python 3.11.2
- **Verifier checks:**
  - `python3 -I -S -B -W error verify_multioutlier_phase.py` -> exit `0` (`ALL_CHECKS_PASSED: total_checks=47, full_rank_dets=14, phase_chambers=15, negative_controls=74`, zero warnings, zero floats, zero `assert` statements)
  - `python3 -I -S -B -O -W error verify_multioutlier_phase.py` -> exit `0` (byte-identical stdout under `-O`, empty stderr)
  - `python3 -I -S -B -W error verify_multioutlier_phase.py --negative` -> exit `2` (infeasible modular knapsack negative control caught)
  - `python3 -I -S -B -W error verify_multioutlier_phase.py --bogus` -> exit `2` (fail-closed CLI)

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25877294
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file multioutlier-knapsack-phase-diagrams_1.0.5.pdf was typeset again with its DOI: 195929 bytes, SHA-256 c79ed286f655626705f7399702187394e5f8a42f71f14baa7e192365153d4d69. SHA256SUMS lists the deposited bytes.
