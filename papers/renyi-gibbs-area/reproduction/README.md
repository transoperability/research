# Sharp Rényi Interpolation, Petz Affinity Sharpening, and Two-Qubit Spectral Width for Purified Gibbs States

Version 1.0.3 — January 2, 2027
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)

## Contents
- `paper/main.pdf` — compiled manuscript
- `paper/main.tex` — LaTeX source
- `verify_renyi_area_law.py` — standalone pure-integer verifier (standard library only)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — version history
- `RUN_RECORD.txt` — verification execution record
- `SHA256SUMS` — SHA-256 checksums for all files

## Build Parity
Compile `paper/main.tex` with two-pass `pdflatex` (standard TeX Live packages: `geometry`, `amsmath`, `amssymb`, `amsthm`, `booktabs`, `fontenc`, `inputenc`, `hyperref`) and run the verifier under all invocation modes below:
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_renyi_area_law.py
python3 -I -B -O verify_renyi_area_law.py
```
Both verifier runs produce identical stdout ending in `ALL_5_CHECKS_PASS RENYI_GIBBS_AREA_2612_48681`.
Negative controls: `--negative 1` through `4` exit with code 1. Unknown flags exit with code 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25873039
