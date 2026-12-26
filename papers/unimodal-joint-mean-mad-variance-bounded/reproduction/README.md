# Unimodal Joint Mean--MAD--Variance Bounded-Support Risk Envelopes (Version 1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID https://orcid.org/0009-0007-6512-3326)
Previous public version DOI: doi:10.5281/zenodo.25315009

## Contents
- `paper/main.pdf`: Typeset manuscript (version 1.0.1).
- `paper/main.tex`: LaTeX source.
- `verification/verify_release.py`: Pure standard-library exact rational verifier.
- `CHANGELOG.md`: Summary of changes in version 1.0.1.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums of all files in this archive (excluding `SHA256SUMS`).

## Verification
```bash
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
```
Both commands produce byte-identical output and exit with code 0.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547818
