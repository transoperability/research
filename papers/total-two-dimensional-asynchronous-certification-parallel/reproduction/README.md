# Total Two-Dimensional Asynchronous Certification and Parallel Diameter Compression in the Magic Photo Cube

- **Author:** Henry Chan Jung (ORCID `0009-0007-6512-3326`)
- **Version:** `1.0.1` (17 December 2026)
- **Concept DOI:** `10.5281/zenodo.25289219` (`https://doi.org/10.5281/zenodo.25289219`)

## Contents

- `async-2d-magic-cube-1.0.1.pdf` — Compiled manuscript (3 pages, US Letter)
- `async-2d-magic-cube-1.0.1.tex` — LaTeX source
- `evidence/verify.py` — Pure standard-library, exact integer/rational (`fractions.Fraction`) verifier
- `CITATION.cff` — Machine-readable citation metadata (Concept DOI `10.5281/zenodo.25289219`)
- `RUN_RECORD.md` — Dual-mode verification record
- `SHA256SUMS` — SHA-256 checksums for all archive files

## Verification

From the unpacked archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

All 10 positive, negative, and sharpness gates pass with zero AST violations (`AST_SELF_AUDIT`: 0 violations; zero floats, zero `/` or `//` divisions, zero assertions, zero dynamic `eval`/`exec`) and 0-byte dual-mode output difference.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25400448
