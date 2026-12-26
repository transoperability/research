# Weighted Corona Products in Graph Burning: Leaf-Star Saturation, Late-Round Deficits, and Clique-Module Divergence

Author: **Henry Chan Jung** (B2AGI · TRANSOPERABILITY)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Related record: https://doi.org/10.5281/zenodo.25064290

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled 3-page A4 PDF manuscript.
- `verification/verify.py` — Pure-integer, zero-I/O dual-solver verification script (Dijkstra vs. Floyd–Warshall, exact bitmask burning-number search, and non-expansive retraction checks).
- `CHANGELOG.md` — Summary of revisions in version 1.0.0.
- `CITATION.cff` — Citation metadata file.
- `RUN_RECORD.md` — Reproduction commands, exit codes, and output hashes.
- `SHA256SUMS` — SHA-256 checksums for package files.

## Reproduction
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --negative   # expects exit code 1
python3 -I -B verification/verify.py --bogus      # expects exit code 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650594
