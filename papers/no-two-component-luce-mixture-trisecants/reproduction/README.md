# No Two-Component Luce-Mixture Trisecants on Graphs Containing a Triangle

Version 1.0.0 (18 December 2026) — Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326).

## Contents
- `paper/main.tex` — LaTeX source (5 pp. A4, zero warnings, zero `-rc` strings)
- `paper/main.pdf` — Compiled PDF
- `verification/verify_k3_no_trisecant.py` — Pure standard-library `Fraction` dual-mode verification script (1,847/1,847 exact checks; 3/3 negative controls)
- `RUN_RECORD.md` — Exact execution log, environment, and SHA-256 digests
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Integrity manifest

## Reproduction
```bash
python3 -I -B verification/verify_k3_no_trisecant.py
python3 -I -B -O verification/verify_k3_no_trisecant.py
```
Expected stdout SHA-256: `2b552f220dd2beb13d7f3d1860a4cb0eea763b0229be901d1a225462f60c5f6d`.
Negative controls (`neg1`, `neg2`, `neg3`) each exit with return code `1`.

## Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404987
