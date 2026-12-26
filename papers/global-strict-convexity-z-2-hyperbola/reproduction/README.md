# Global Strict Convexity on Z_{>=2} and the Hyperbola (c-2)(d-2)=36 for Defect-Ratio Log-Convexity

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Website:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.0
**Concept DOI:** 10.5281/zenodo.24763403
**DOI:** doi:10.5281/zenodo.25460795
**License:** CC-BY-4.0

## Contents
- `main.pdf`: Compiled manuscript (A4 single-column).
- `main.tex`: Complete LaTeX source.
- `verify_h128.py`: Standalone exact rational verifier (Python 3 standard library only: `fractions.Fraction`, `math`; zero floats, zero assertions, zero writes).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksum manifest.

## Reproducibility
Run in dual isolation modes:
```bash
python3 -I -S -B verify_h128.py
python3 -I -B -O verify_h128.py
```
Both modes produce byte-identical output and pass 14/14 exact checks.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25460795
