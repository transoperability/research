# Eleven-Vertex Trees Switch Defect-Ratio Profiles: The Exact Trio at c = 10

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Concept DOI:** 10.5281/zenodo.25454660  
**Previous version (v1.0.1):** 10.5281/zenodo.25513481  
**Version:** 1.0.2  
**Date:** 2026-12-26

## Summary

This package contains the 3-page A4 manuscript (`main.pdf`, source `main.tex`), citation metadata (`CITATION.cff`), revision log (`CHANGELOG.md`), exact checksums (`SHA256SUMS`), and the standalone pure-integer/rational verifier (`verify_h122.py`) proving that exactly three non-isomorphic trees on 11 vertices and 10 edges switch between the globally strictly U-shaped defect-ratio profiles `(6, 10, 11)` (`C = 6`) and `(2, 6, 10, 11)` (`C = 7`) at uniform weight `c = 10` via isolated degree-2 inclusion, certifying the full quadratic window `10 <= c <= 19` for the trio's base markings, and sweeping `n = 11, c = 3..9` and `3 <= n <= 10, c = 3..40` (zero switching trees under the necessary local condition).

## Reproducibility

Run the standalone verifier using only the Python 3 standard library (Python 3.9+):

```bash
python3 -I -S -B verify_h122.py
python3 -I -B -O verify_h122.py
```

Expected output (byte-identical across both modes):

```text
checks=170 errors=0 STATUS=PASS
```

Perturbation check (modifies the constant term of `P1` by `+1`, prints `FAIL`, and exits with status `1`):

```bash
python3 -I -S -B verify_h122.py --negative
```

Unrecognized arguments exit with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25634808
