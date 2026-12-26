# Exact Mod-19683 Quadratic Perturbation Law and Third-Digit Symmetry Breaking

Version 1.0.0 (19 December 2026) — Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)

## Contents
- `paper/main.tex` — LaTeX source
- `paper/main.pdf` — compiled PDF
- `paper/fig_mod19683_exc5.pdf` — vector valuation plot (derived from exact verifier output)
- `verification/verify_mod19683_exc5.py` — standalone read-only Python 3.9+/3.12+ exact verifier (`31/31` checks, `0.043 s`, `DIFF=0`, 3 negative mutations exit `1`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Quick Reproduction
```bash
python3 -I -B verification/verify_mod19683_exc5.py
python3 -I -B -O verification/verify_mod19683_exc5.py
```
Expected stdout SHA-256: `a0f007e1a6dbd3b02faee0f8b28128fef9369b70d011f297dec282947dcea8b9`.

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25408738
