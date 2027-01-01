# Sharper Query Bounds and Exponent Collapse for Maximum Boolean Influence (v1.0.3)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)

## Contents
- `max_influence_exponent_collapse_1.0.3.pdf`: Compiled A4 manuscript (10 pp.).
- `main.tex`: LaTeX manuscript source.
- `verify_bao_de_kannan_2612_48966_max_influence.py`: Portable pure-integer standard-library verifier (`sys` only, zero floats, zero assertions, zero true divisions).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Summary of changes from v1.0.1 through v1.0.3.
- `RUN_RECORD.md`: Deterministic build and verification record.
- `SHA256SUMS`: SHA-256 manifest for all 7 non-manifest files.

## Build Parity
- Manuscript PDF: `max_influence_exponent_collapse_1.0.3.pdf` (`168389` bytes, `10 pp.` A4, SHA-256 `b27650ad6cc0e248afc58c0e65f06886ed24725088c2c1bd61deca83218b2438`)
- LaTeX source: `main.tex` (SHA-256 `a1b3019c1ca7e11e9701b6885cb4ad73d2e288273f87a93676e01e12020ca410`)
- Verifier script: `verify_bao_de_kannan_2612_48966_max_influence.py` (SHA-256 `baa67c08a47552fe91a9819008b0b6ad58ca7b3947a556409e24818e16cc9b3e`)

## Verification
Run from the extracted top folder:
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verify_bao_de_kannan_2612_48966_max_influence.py
python3 -I -S -B -O -W error verify_bao_de_kannan_2612_48966_max_influence.py
```
Both Python runs exit `0` with empty stderr and identical stdout (`1746` bytes, SHA-256 `0417b1a210a6ede5a26158ced442428f9e6464177ca65de95c78892abcc14ac6`).
Adversarial negative controls (`--negative 1` through `--negative 4`) exit `1`, and invalid CLI flags (`--bogus`, `--negative 9`) exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858472
