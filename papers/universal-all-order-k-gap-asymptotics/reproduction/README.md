# Universal All-Order k-Gap Asymptotics and the Sixth-Order Finite-Parameter Breakdown for Blow-Up Defect Ratios

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Concept DOI:** `10.5281/zenodo.25462246`
- **Version:** `1.0.0`
- **License:** CC-BY-4.0

## Contents

- `main.pdf` — Compiled manuscript (A4, PDF).
- `main.tex` — LaTeX source.
- `verify_h131.py` — Standalone pure-standard-library exact rational verifier (`fractions.Fraction`, `math`; zero assertions, zero floating-point operations, zero file writes).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Verification

Run the exact verifier in either strict isolated mode:

```bash
python3 -I -S -B verify_h131.py
python3 -I -B -O verify_h131.py
```

Both invocations produce byte-identical output reporting `SUMMARY: 12/12 checks PASSED`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25462246
