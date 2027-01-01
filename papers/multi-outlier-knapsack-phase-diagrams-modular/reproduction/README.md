# Multi-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)  
**Version:** 1.0.5  
**Concept DOI:** `10.5281/zenodo.25445507` (previous v1.0.4 DOI: `10.5281/zenodo.25871626`)  
**License:** CC-BY-4.0

## Contents of the extracted top folder

- `multioutlier-knapsack-phase-diagrams_1.0.5.pdf` — Compiled 9-page A4 manuscript (PDF).
- `main.tex` — LaTeX source of the manuscript.
- `fig_multioutlier_phase.pdf` — Two-panel vector phase diagram (`m = 2` at `d = 8` and `m = 3` at `d = 7`).
- `verify_multioutlier_phase.py` — Standalone exact integer/rational Python verification script (`fractions` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Summary of post-release review revisions through v1.0.5.
- `RUN_RECORD.md` — Deterministic build and verification record.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification

From the extracted top folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verify_multioutlier_phase.py
python3 -I -S -B -O -W error verify_multioutlier_phase.py
python3 -I -S -B -W error verify_multioutlier_phase.py --negative   # exits with code 2
python3 -I -S -B -W error verify_multioutlier_phase.py --bogus      # exits with code 2
```

## Build Parity

From the extracted top folder, the candidate manuscript PDF reproduces bit-for-bit with three passes of `pdflatex` under:

```bash
SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25877294
