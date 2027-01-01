# Tight Counterfactual Bandit Risk Bounds under Positive Quadrant Dependence (v1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)

## Contents
- `main.tex`: LaTeX manuscript source.
- `pqd_counterfactual_bandits_1.0.2.pdf`: Typeset manuscript PDF (7 pages, A4).
- `verify_zecchin_simeone_2612_48563.py`: Portable pure-integer standard-library verifier (`sys` only, zero floats, zero assertions, zero true-divisions).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Summary of revisions across v1.0.0, v1.0.1, and v1.0.2.
- `RUN_RECORD.md`: Deterministic build and verification record.
- `SHA256SUMS`: SHA-256 manifest for archive files.

## Verification
Run from the extracted top folder:
```bash
python3 -I -S -B -W error verify_zecchin_simeone_2612_48563.py
python3 -I -S -B -O -W error verify_zecchin_simeone_2612_48563.py
```
Both runs exit `0` with empty stderr and identical stdout (`1370` bytes, SHA-256 `9222202f63cf06ea58ea4da5f9d92bed8eb01952599b7c4f4a7f27d1d5b559ed`).
Adversarial negative controls (`--negative 1` through `--negative 4`) exit `1`, and invalid CLI flags (`--bogus`, invalid `--negative`) exit `2`.

## Build Parity
Rebuilding `main.tex` with 3-pass `pdflatex` under `SOURCE_DATE_EPOCH=1798761600` and `FORCE_SOURCE_DATE=1` reproduces `pqd_counterfactual_bandits_1.0.2.pdf` (`140943` bytes, SHA-256 `dd605f896729c7479ba6a76a9aa24cdbee2b7c02d3e6a39f2c7c00a2ed4bbe76`) byte-for-byte. Verify all archive checksums from the extracted top folder with:
```bash
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25844691

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25855897
