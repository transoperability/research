# The First Tetracosic Congruence Modulo $3^{75}$ ($0 \le k < 120$)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.1 · 24 December 2026
Concept DOI: https://doi.org/10.5281/zenodo.25542819 (previous version 1.0.0: https://doi.org/10.5281/zenodo.25542820)

## Contents
- `paper/main.tex` — LaTeX manuscript (A4)
- `paper/main.pdf` — Compiled PDF manuscript (A4)
- `paper/generate_fig.py` — Vector figure generator
- `paper/fig1_tetracosic_3p75.pdf` — Support and defect split visualization (plots certified values)
- `verification/verify_mod608266787713357709119683992618861307_tetracosic.py` — Standalone read-only pure-stdlib exact verifier (`fractions`, `math`, `sys`; zero floats, asserts, or file writes)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod608266787713357709119683992618861307_tetracosic.py
python3 -I -B -O verification/verify_mod608266787713357709119683992618861307_tetracosic.py
```
Expected result: `passed=95 failed=0`, zero-byte diff between standard and `-O` runs, stdout SHA-256 `a1f3a9ace8098707ddcdc256664ef70fd6a9ba4979e1f88e70bc2748e3ed2300`.
Mutation tests (`--mutate 1`, `--mutate 2`, `--mutate 3`) each exit with code `1` (`passed=94 failed=1`), and unrecognized CLI arguments exit with code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25542819

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612791
