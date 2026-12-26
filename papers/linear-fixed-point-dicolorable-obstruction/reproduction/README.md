# The Universal Half-Rate Obstruction for All 2-Dicolorable and 2-Regular Hall Matching Digraphs, Exact Parity Sharpness, and the [8,4,>=3] Dual-Triple Barrier

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)
- **Version**: `1.0.0` (16 December 2026, Preprint — Zenodo DOI pending)
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source of the manuscript (Paper Style v1.7.1).
- `paper/main.pdf` — Compiled 6-page PDF manuscript (0 warnings, 0 overfulls).
- `verification/verify_dicolorable_obstruction.py` — Pure-integer, argument-free, read-only verification script (`floats=0`, `asserts=0`, `divs=0`).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Verification environment and replay record.
- `SHA256SUMS` — Root SHA-256 manifest covering all package files.

## Reproducibility
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_dicolorable_obstruction.py
python3 -I -B -O verification/verify_dicolorable_obstruction.py
```
Both runs produce byte-identical output ending in `ALL_CHECKS_PASSED`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25313033
