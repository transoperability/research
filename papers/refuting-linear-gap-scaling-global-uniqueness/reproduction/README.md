# Refuting Linear Gap Scaling: Global Uniqueness, Exact h^(3/2) Puiseux Expansion, and Rare Split Hub Degrees for the Quartic Switching Gap

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Concept DOI:** 10.5281/zenodo.24763403  
**Record DOI:** 10.5281/zenodo.25459020  
**Version:** 1.0.1 (December 21, 2026)

## Contents

- `main.tex`: LaTeX source for the 3-page A4 manuscript.
- `main.pdf`: Compiled PDF (3 pages, A4).
- `verify_h126.py`: Standalone standard-library exact rational/integer verifier (`fractions.Fraction`, `math`; zero floats, zero asserts, zero dynamic execution, zero file writes).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 digests of the packaged files.

## Reproducibility

```bash
python3 -I -S -B verify_h126.py
python3 -I -B -O verify_h126.py
```

Both modes produce byte-identical output ending with `checks=6177 errors=0 STATUS=PASS`.

To verify package checksums:

```bash
shasum -a 256 -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489545
