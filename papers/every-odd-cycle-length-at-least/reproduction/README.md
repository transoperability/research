# Every Odd Cycle of Length at Least Five Admits a Two-Component Luce-Mixture Trisecant

Version 1.0.0 (18 December 2026) — Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326).

## Contents
- `paper/main.tex` — LaTeX source (4 pp. A4, zero errors, zero warnings, zero overfull boxes)
- `paper/main.pdf` — Compiled PDF
- `verification/verify_odd_cycle_trisecants.py` — Pure standard-library `Fraction` + `math.isqrt` interval arithmetic verifier (447/447 exact checks; 3/3 negative controls)
- `RUN_RECORD.md` — Exact execution log, environment, and SHA-256 digests
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Integrity manifest

## Reproduction
```bash
python3 -I -B verification/verify_odd_cycle_trisecants.py
python3 -I -B -O verification/verify_odd_cycle_trisecants.py
```
Expected stdout SHA-256: `8a4494e842243c2d06b0ab136123e203db3f39fa5b1307290aba706bc4ca9f40`.
Negative controls (`neg1`, `neg2`, `neg3`) each exit with return code `1`.

## Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404835
