# RUN_RECORD (v1.0.0)

- **Concept DOI:** `10.5281/zenodo.24942156` (Prior Version `10.5281/zenodo.24942157` v1.0.0)
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Timestamp (UTC):** `2026-12-16T02:29:00Z`

## Verification Summary
- **Static AST Audit (`verify.py`):** `floats=0 asserts=0 divs=0 aug_fdiv=0 evals=0`
- **Dual-Mode Replay (`python3 -I -B verify.py` vs `python3 -I -B -O verify.py`):** 0-byte diff, exit code 0
- **Replay Output:**
  `CONFLUENT_RING_HERMITE_PASS vandermonde_cases=6 kernel_crt_cases=9 z15_bad_all=5/15 z15_bad_units=4/8 positive_controls=2 negative_controls=2`
- **LaTeX Build (`pdflatex` 3-pass):** 4 pages, 0 errors, `pdfinfo` verified.
- **Full-Archive Zero-Leak Scan:** 0 hits across all archive files and `pdftotext paper/main.pdf -`.
