# Nilpotency-Class Ceilings for Diagonal Clifford Hierarchies in Quantum Double Codes (v1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)

## Contents
- `cyclotomic_clifford_nilpotency_1.0.1.pdf`: Compiled manuscript PDF (7 pages, A4).
- `main.tex`: LaTeX manuscript source.
- `verify_cheng_wang_wu_2612_49147_cyclotomic_clifford.py`: Portable pure-integer standard-library verifier (`sys` only, zero floats, zero assertions).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Summary of changes from v1.0.0 to v1.0.1.
- `RUN_RECORD.md`: Deterministic build and verification record.
- `SHA256SUMS`: SHA-256 manifest for packaged files.

## Verification
Run from the extracted top folder:
```bash
python3 -I -S -B -W error verify_cheng_wang_wu_2612_49147_cyclotomic_clifford.py
python3 -I -S -B -O -W error verify_cheng_wang_wu_2612_49147_cyclotomic_clifford.py
```
Both runs exit `0` with empty stderr and identical stdout (`1092` bytes, SHA-256 `fb76dcb6bd91550f17c4392e06b5c202b98199da4dbff500bb4093589666a70a`).
Adversarial negative controls (`--negative 1` through `--negative 4`) exit `1`, and invalid CLI flags (`--bogus`) exit `2`.

## Build Parity
- Compiled PDF: `cyclotomic_clifford_nilpotency_1.0.1.pdf` (`143714` bytes, `7` pages via `pdfinfo`)
- PDF SHA-256: `9e1b687ed6896edca6a9cb820db7397e2a99c898f80d7e3701b1ab7e543e6d32`
- `main.tex` SHA-256: `3fec0b0e3ed0e248a50a4e82424958ec41a192ee882629d6480887219146acca`
- `verify_cheng_wang_wu_2612_49147_cyclotomic_clifford.py` SHA-256: `d79fc9ff1abb70d4408add9a7ebef00cf0ac781c74b2aa62739e0b5b2e1b9513`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25854377
