# Universal k=3,4 Pure-Z Quinary Galois Barrier Across All F5^n and Minimum-Dimension S7 Spectral Release in 7x7 Binary Walsh Submatrices

Version 1.0.3 (post-release review revision of version 1.0.2, `doi:10.5281/zenodo.25633348`, version 1.0.1, `doi:10.5281/zenodo.25617837`, and version 1.0.0, `doi:10.5281/zenodo.25317790`; concept record `doi:10.5281/zenodo.25317789`).

## Contents
- `paper/main.tex` — LaTeX source for version 1.0.3
- `paper/universal-k-3-4-pure-z-1.0.3.pdf` — compiled PDF
- `evidence/verify.py` — standalone read-only pure-integer Python 3 verifier (unchanged from 1.0.2; zero floats, zero `/`, `//`, `%`, zero `assert`, imports only `itertools` and `sys`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -O -W error evidence/verify.py
```
Both modes produce byte-identical output covering all 380,128 exact evaluations (including the rank-1 quinary exhaustion of 100 pairs at $k=3$ and 25 pairs at $k=4$), the $\mathbb{F}_2^4$ orbit exhaustion, and all four Taylor-shift largest-root certificates.

The verifier also supports `--negative` (mutates the $q_3$ constant term from $-5$ to $-6$, exits with code `1`) and rejects unrecognized flags with exit code `2`.

Concept record: https://doi.org/10.5281/zenodo.25317789
Previous versions: https://doi.org/10.5281/zenodo.25633348 (1.0.2), https://doi.org/10.5281/zenodo.25617837 (1.0.1), https://doi.org/10.5281/zenodo.25317790 (1.0.0)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638575
