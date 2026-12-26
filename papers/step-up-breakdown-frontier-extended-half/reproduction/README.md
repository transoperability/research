# Step-Up Breakdown Frontier and Extended Half-Slope Law for Blow-Up Defect Ratios

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: https://orcid.org/0009-0007-6512-3326)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.1
- **Concept DOI:** https://doi.org/10.5281/zenodo.25463835
- **License:** CC-BY-4.0

## Contents

- `main.pdf` — Compiled A4 manuscript PDF.
- `main.tex` — LaTeX source file.
- `fig1_h133.png` — Two-panel 300 DPI figure (step-up breakdown frontier and extended half-slope law).
- `verify_h133.py` — Pure standard-library exact-rational verifier (`fractions.Fraction`, `math`; zero floats, zero asserts, read-and-print only).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Revision notes for v1.0.1.
- `SHA256SUMS` — SHA-256 checksum manifest for all package files.

## Verification

Run the standalone exact-rational verifier in both standard and optimized isolated modes:

```bash
python3 -I -S -B verify_h133.py
python3 -I -B -O verify_h133.py
```

Both invocations produce byte-identical output ending with `SUMMARY: 8/8 checks PASSED`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25463836

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509107
