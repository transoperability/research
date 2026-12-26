# Three-Point Nevanlinna–Pick Closed Form, Shift-Hierarchy Independence, and a Four-Node Obstruction for Regge Trajectories

- **Version**: `1.0.1` (25 December 2026)
- **Author**: Henry Chan Jung, B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`, ORCID `0009-0007-6512-3326`)
- **Primary Reference**: Avik Banerjee, Debsubhra Chakraborty, Rick S. Gupta, and Tejaswini Majumdar, *Duality shapes Regge trajectories: Convexity and Nevanlinna–Pick positivity*, `arXiv:2612.35453v1` `[hep-th]` (TIFR/TH/26-40, 21 December 2026).

## Contents

- `paper/main.tex` — LaTeX source of the manuscript (including Figure 1 in TikZ).
- `paper/regge_nevanlinna_pick_three_point_1.0.1.pdf` — Compiled US Letter PDF.
- `evidence/verify_regge_pick.py` — Standalone, read-only exact `Fraction` verifier (Python 3 standard library only, zero floats, zero `assert`, zero `/`, `//`, or `%` AST operators). Gates `G0A`, `G2A`–`G2D`, `G2F`, `G3A`–`G3E`, `G4D`–`G4E`, and `G5A` check claims in the manuscript; groups `G1`, `G2E`, and `G4A`–`G4C` are exploratory companion checks not claimed as theorems in the paper.
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Exact verification commands and outputs.
- `SHA256SUMS` — SHA-256 digests for all files in this package.

## Reproduction

```bash
python3 -I -S -B -W error evidence/verify_regge_pick.py
python3 -I -S -B -O -W error evidence/verify_regge_pick.py
python3 -I -S -B -W error evidence/verify_regge_pick.py --negative
python3 -I -S -B -W error evidence/verify_regge_pick.py --mutate 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621288
