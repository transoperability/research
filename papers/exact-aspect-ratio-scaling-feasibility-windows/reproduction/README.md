# Exact Aspect-Ratio Scaling, Feasibility Windows, and Global Fourth-Moment Dominance of Double-Pinned Three-Point Laws on [-L, M]

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Version: 1.0.1 (21 December 2026)

## Contents
- `SELF-24961794-H104_v1.0.1.pdf` — 2-page A4 manuscript PDF (sole PDF in archive)
- `paper.tex` — LaTeX source
- `fig1_double_pinned_asym.png` — 300 DPI PNG Figure 1 (aspect-ratio lock and global dominance)
- `verify_double_pinned_asym.py` — Pure stdlib exact rational verifier (`fractions.Fraction`, `sys`)
- `raw/make_fig1.py` — Deterministic generator for Figure 1 (`pathlib.Path`, `numpy`, `matplotlib`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS.txt`

## Verification Commands
```
python3 -I -B verify_double_pinned_asym.py
python3 -O verify_double_pinned_asym.py
python3 -I -B verify_double_pinned_asym.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25483417
