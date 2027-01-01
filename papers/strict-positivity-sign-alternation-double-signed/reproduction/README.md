# Strict Positivity and Sign Alternation for Double-Signed Tripod Generating Functions

Version 1.0.1 (January 2, 2027) — Henry Chan Jung, B2AGI · TRANSOPERABILITY (ORCID 0009-0007-6512-3326, https://www.transoperability.com)

Concept DOI: https://doi.org/10.5281/zenodo.25872163
Previous version (1.0.0) DOI: https://doi.org/10.5281/zenodo.25872164

## Contents and SHA-256 Digests
- `paper/double-signed-tripod-generating-functions-1.0.1.pdf` — compiled A4 manuscript (8 pages) — `01589adeb5ecaa5365ccc97a1cd7e8b88282bb9578674933cf73fc50eb0a7320`
- `paper/main.tex` — LaTeX source — `51724dc27a400d6b39822583fa3dd06148c0b33042315d5d1110e41a63455fca`
- `verification/verify_tripod_qseries.py` — pure-integer standard-library verification script (degree 60) — `eec2fd5804d08cf67724de7e76179857de7de0f1cbb48a995b016bf0baebd3f4`
- `CHANGELOG.md` — revision notes — `4c1c33b7baa1033b26a93956cf106c7a041f96776392598ba144474ad5fa5c4f`
- `CITATION.cff` — citation metadata — `e9c68dc6d4f8c932527f13508f294cdbab631f54b1bee9faceac382b5ecc0c5a`
- `README.md` — overview and reproduction commands
- `SHA256SUMS` — SHA-256 digests of the 6 non-checksum files above

## Reproducing Verification
```bash
python3 -I -B verification/verify_tripod_qseries.py
python3 -I -B -O verification/verify_tripod_qseries.py
```
Both commands exit with status 0 and produce identical output (`ALL_CHECKS_PASSED TRIPOD_QSERIES_2612_50658`).
Negative controls `--negative 1` through `--negative 4` exit with status 1; invalid `--negative` values (e.g., `0`, `5`, `x`) and unrecognized flags exit with status 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876684

## Final deposited PDF

The deposited file paper/double-signed-tripod-generating-functions-1.0.1.pdf was typeset again with its version DOI on page 1: 128094 bytes, SHA-256 01589adeb5ecaa5365ccc97a1cd7e8b88282bb9578674933cf73fc50eb0a7320. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
