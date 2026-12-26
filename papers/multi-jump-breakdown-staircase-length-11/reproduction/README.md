# The Multi-Jump Breakdown Staircase, Length-11 Trigger, and Full Half-Slope Verification for Blow-Up Defect Ratios

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: https://orcid.org/0009-0007-6512-3326)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.1
- **Concept DOI:** https://doi.org/10.5281/zenodo.24763403
- **License:** CC-BY-4.0

## Contents

- `main.pdf` — Compiled 3-page A4 manuscript PDF.
- `main.tex` — LaTeX source file.
- `fig1_h134.png` — Two-panel 300 DPI figure (length-11 sawtooth trigger and four-plateau offset staircase).
- `verify_h134.py` — Pure standard-library exact-rational verifier (`fractions.Fraction`, `math`; zero floats, zero asserts, read-and-print only).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksum manifest for all package files.

## Verification

Run the standalone exact-rational verifier in both standard and optimized isolated modes:

```bash
python3 -I -S -B verify_h134.py
python3 -I -B -O verify_h134.py
```

Both invocations produce byte-identical output ending with `SUMMARY: 6/6 checks PASSED`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25484432
