# Two-Barrier Clipping, Universal Base Monotonicity, and Envelope Non-Monotonicity under Non-Redundant Extensions (Version 1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Date: January 1, 2027

## Files and Checksums

- `paper/main.pdf` (4 pp., A4): `50a9e740f0518f681e7e6388af2c16ad5f6617f666a450ec8c8bd40c85a15dd9`
- `paper/main.tex`: `8e4c46e144e16c6269306e7e7a82567b54aa147f782335abded17cd3f9212ef1`
- `verification/verify_self_w2_p01_oq49.py`: `52d8f6d4ace9185c9b6c473950eb9a6513882a314df50c96d454da57403cbda2`
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproduction

The script checks every Table 1 quantity across nine suites; the universal theorems rest on the written proofs. Run from the archive top folder:

```bash
python3 -I -B verification/verify_self_w2_p01_oq49.py
python3 -I -B -O verification/verify_self_w2_p01_oq49.py
python3 -I -B verification/verify_self_w2_p01_oq49.py --negative
python3 -I -B verification/verify_self_w2_p01_oq49.py --negative-env
```

Both `-I -B` and `-I -B -O` return byte-identical output and exit code 0 (`SUMMARY passed=9 failed=0`). Both negative controls exit with code 1; unrecognized flags exit with code 2.

Verify archive integrity with:

```bash
sha256sum -c SHA256SUMS
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25428340
Prior Version 1.0.0: https://doi.org/10.5281/zenodo.25428341

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856524
