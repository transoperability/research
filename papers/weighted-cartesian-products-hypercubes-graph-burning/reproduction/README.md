# Weighted Cartesian Products and Hypercubes in Graph Burning: Hamming-Volume Thresholds and Anisotropic Dimension Freezing

Version: `1.0.0`
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Related record: https://doi.org/10.5281/zenodo.25064290

## Contents
- `paper/main.tex` — LaTeX source of the manuscript (3 pages, two-column A4).
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify.py` — Pure-integer dual-solver verification script (Dijkstra vs. Floyd–Warshall, zero external dependencies).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --negative   # expected exit code 1
python3 -I -B verification/verify.py --bogus      # expected exit code 2
```
Expected result: `CHECKS=497`, `FAILURES=0`, `MPR_STRICT_IMPROVEMENTS=4`, exit code `0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649894
