# Balanced-flow barriers and exact capacity-two two-sided OCRS bounds (Version 1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Date: January 1, 2027

## Files and Checksums

- `paper/main.pdf` (5 pp., A4): `d9fd974944999e9a481cd4e8ff2038e223dd0853b2283aaa0ec92e33fa2a9c97`
- `paper/main.tex`: `81c7b2a9a659c637e11c72b83f9c57f981f2d5226f0f75109bbee35bf1c4fc62`
- `verification/verify_two_sided_ocrs.py`: `e3cdb61f3ad4c417bf0aa90258485a565e8f81848188bedfbd76b6a44f6cbb45`
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproduction

The script checks selected legacy integer inequalities from Version 1.0.0; the theorems rest on the written proofs. It is byte-identical to Version 1.0.0 and Version 1.0.1. Run from the archive top folder with no arguments:

```bash
python3 -I -B verification/verify_two_sided_ocrs.py
python3 -I -B -O verification/verify_two_sided_ocrs.py
python3 -I -B verification/verify_two_sided_ocrs.py --negative 1
```

Both `-I -B` and `-I -B -O` return byte-identical output and exit code 0 (`ALL_CHECKS_PASSED TWO_SIDED_OCRS_V1_0_0`). Negative controls `--negative 1..4` exit with code 1; unrecognized flags exit with code 2.

Verify archive integrity with:

```bash
sha256sum -c SHA256SUMS
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25838689
Previous Version 1.0.1: https://doi.org/10.5281/zenodo.25851948
Prior Version 1.0.0: https://doi.org/10.5281/zenodo.25838690

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856220
