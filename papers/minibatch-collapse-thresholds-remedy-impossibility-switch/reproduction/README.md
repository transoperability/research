# Minibatch collapse thresholds and remedy impossibility for Switch routing (Version 1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Date: January 1, 2027

## Files and Checksums

- `paper/main.pdf` (4 pp., A4): `3d9d71d0db9a39f99dfadc908a74d3e3b2a914d38dc2d69e364f2b1acf0e5f33`
- `paper/main.tex`: `b16b7e04a93f96c84cf4028076506cd0128b27697b49f794d7dc1b479c05c833`
- `verification/verify_switch_topk.py`: `921c48913cb80cfab6ecbd931d530754c694d13df26d2b0d61ac01d6d45bd9c4`
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproduction

Run from the archive top folder with no arguments:

```bash
python3 -I -B verification/verify_switch_topk.py
python3 -I -B -O verification/verify_switch_topk.py
python3 -I -B verification/verify_switch_topk.py --negative 1
```

Both `-I -B` and `-I -B -O` return byte-identical output and exit code 0 (`ALL_CHECKS_PASSED_SWITCH_TOPK_V1_0_0`), verifying `UNIVERSAL_CROSSOVER_EXACT=16/16`, `RANKED_QUADRATIC_ENTRIES_VERIFIED=350232`, and `DISJOINT_SPLIT_EXHAUSTIVE_CHECKS=57733` alongside the IID witness identities and soft-L2 / cross-monomial sample checks. Negative controls `--negative 1..4` exit with code 1; unrecognized flags exit with code 2.

Verify archive integrity with:

```bash
sha256sum -c SHA256SUMS
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25838724
Prior Version 1.0.0: https://doi.org/10.5281/zenodo.25838725

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25851990
