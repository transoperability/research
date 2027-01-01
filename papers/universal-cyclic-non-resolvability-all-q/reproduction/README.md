# Cyclic Non-Resolvability for All $q \ge 3$ and Order-$25$ $1/5$-ACFU Classification

- Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
- Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com)
- Version: 1.0.1 (January 1, 2027)
- Concept DOI: https://doi.org/10.5281/zenodo.25421516
- Previous version: v1.0.0 (https://doi.org/10.5281/zenodo.25421517)
- Prior series Concept DOI: https://doi.org/10.5281/zenodo.24864452 (v1.0.1: https://doi.org/10.5281/zenodo.24985507)

## Contents
- `paper/main.tex`: LaTeX source (`16,262` bytes, SHA-256 `c1ae000321166fce5d0aa6bde0d225354b67e873b7a5f2dfddb63e4e54b754a6`).
- `paper/main.pdf`: Deterministically compiled A4 PDF (4 pages, `90,919` bytes, SHA-256 `71198e3f642d271103ce7219b24490f1d37ddc648c0e291263a412b2cd7033a9`).
- `verification/verify.py`: Pure-integer AST-audited verifier (`54ba55311de5494ca4198d30b49071b6b324a4d1dea7564ba5076cedbca59379`) with built-in negative controls and witness cross-checking.
- `witnesses/order25_acfu_summary.json`: Exact block, orbit, omitted-subgroup profile, sharpness, and $\mathbb{F}_9^2$ summary witness.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --negative-bad-block
python3 -I -B verification/verify.py --negative-bad-count
python3 -I -B verification/verify.py --negative-bad-witness
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25873063
