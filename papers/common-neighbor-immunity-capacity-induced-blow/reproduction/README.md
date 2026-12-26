# Common-Neighbor Immunity and Capacity-Induced Blow-Up in Multi-Bridge Non-Clique Pure-Module Peeling

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, South Korea)
ORCID: https://orcid.org/0009-0007-6512-3326
Predecessor paper (concept DOI): https://doi.org/10.5281/zenodo.24763403 (Version 1.0.1)
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `main.tex`: LaTeX source for the paper (3 pp., A4).
- `main.pdf`: Compiled PDF.
- `verify_multibridge_peeling.py`: Exact-arithmetic Python verifier using only standard-library modules (`fractions`, `itertools`).
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums for all payload files.

## Reproduction

```bash
python3 -I -S -B verify_multibridge_peeling.py
python3 -I -B -O verify_multibridge_peeling.py
```

Both modes produce identical output ending with:

`MULTIBRIDGE_CHECKS=117 EXHAUSTIVE_K4_VECS=225 NEG_CONTROLS=2 STATUS=PASS_ALL`

To verify package checksums:

```bash
shasum -a 256 -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25398576

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489096
