# Van de Vusse CSTR Reaction Network (1.0.0)

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY

## Contents
- `van_de_vusse_cstr_1.0.0.tex`: LaTeX manuscript source.
- `van_de_vusse_cstr_1.0.0.pdf`: Compiled manuscript PDF.
- `verify_van_de_vusse_cstr.py`: 7-gate pure-rational Python 3.9+ verifier (0 float, 0 assert, 0 ast.Div, 0 eval/exec).
- `generate_fig1.py`: Script generating Figure 1 (`fig1_van_de_vusse.pdf`, `fig1_van_de_vusse.png`).
- `fig1_van_de_vusse.pdf`, `fig1_van_de_vusse.png`: Figure 1 assets.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproduction
From the unpacked directory:
```bash
python3 -I -B verify_van_de_vusse_cstr.py
python3 -I -B -O verify_van_de_vusse_cstr.py
sha256sum -c SHA256SUMS
```
Expected output: `SUMMARY: 7 of 7 gates passed` (0-byte diff between `-I -B` and `-I -B -O`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141135
