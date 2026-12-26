# C12 Large-Grid Certified Witnesses: Four-Mode Untwisted Profiles on (6,4), (7,3), and (7,4)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, www.transoperability.com · www.transoperability.org, ORCID `0009-0007-6512-3326`)  
**Version:** 1.0.5 (26 December 2026)  
**Concept record:** `doi:10.5281/zenodo.25397669`  
**Previous public version (1.0.4):** `doi:10.5281/zenodo.25635402`  
**Earlier public versions:** (1.0.3) `doi:10.5281/zenodo.25616638` · (1.0.2) `doi:10.5281/zenodo.25543401` · (1.0.1) `doi:10.5281/zenodo.25504569`

## Contents
- `main.tex` — LaTeX manuscript source
- `main.pdf` — Compiled PDF manuscript (A4, 3 pages)
- `verify.py` — Pure-integer verifier (exact scaled LDL^T + Neumann inertia, exact Davis--Kahan inequality, 3D cubical lower-star link counts; outputs `counts_match=True` with no exhaustiveness claim; rejects unexpected arguments with exit code `2` and supports `--negative` in-memory mutation control)
- `c12_large_grid_witnesses.json` — Certified witness data and verbatim base weight arrays `(w_h, w_v)` for 35 listed witnesses (SHA-256 `e722816e4478233faa1f913d1a9105c9a708f76ba81cf7494167160b544003be`)
- `SHA256SUMS` — Deterministic SHA-256 manifest
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`

## Reproducibility
```bash
python3 -I -S -B -W error verify.py
python3 -I -S -B -O -W error verify.py
python3 -I -S -B -W error verify.py --negative
```
Both full runs produce identical stdout (`0`-byte diff). `verify.py` certifies the 35 listed witnesses and top-degree homology ranks on `(6,4) x C12` (untwisted and half-twist are Q-perfect; point-inversion `sigma` is F2-perfect only since `b_*(M_sigma; Q) = (1,1,1,1)`). It does not compute an upper-bound certificate over unrecorded modes.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640109
