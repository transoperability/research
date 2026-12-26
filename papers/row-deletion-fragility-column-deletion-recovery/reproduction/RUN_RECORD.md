# Run Record

- **Version:** 1.0.2
- **Date:** 2026-12-25
- **Concept DOI:** `10.5281/zenodo.25313491` (previous version v1.0.1: `10.5281/zenodo.25548813`)
- **Verifier Command (Standard):** `python3 -I -S -B -W error verification/verify.py`
- **Verifier Command (Optimized):** `python3 -I -S -B -O -W error verification/verify.py`
- **Verifier Result:** `ROUX_ROW_DELETION_PASS checks=86 fails=0 ast_zero=(0, 0, 0, 0, 0, 0, 0)`
- **Stdout SHA-256:** `abd14df9afa491a0aff539ba698447dbc681aeabe342703b56efcb3bd80440a0`
- **Dual-Mode Diff:** 0 bytes
- **Negative Control Command:** `python3 -I -S -B -W error verification/verify.py --negative`
- **Negative Control Result:** `NEGATIVE_CHECK_CAUGHT checks=86 fails=21 match=False` (exit code 1)
- **Unknown Flag Result:** exit code 2
- **LaTeX Build:** 3-pass deterministic `pdflatex` with `SOURCE_DATE_EPOCH=1798156800`, `FORCE_SOURCE_DATE=1`, `WARN_COUNT=0`
- **Pages:** 6

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617876
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
