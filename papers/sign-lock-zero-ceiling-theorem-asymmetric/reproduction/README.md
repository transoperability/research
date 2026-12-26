# A Sign-Lock Zero-Ceiling Theorem and Asymmetric Dual-Floor Envelope for Bounded Third Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Web: https://b2agi.com · https://www.transoperability.com · https://www.transoperability.org
Version: 1.0.4
Date: 26 December 2026
Concept DOI: https://doi.org/10.5281/zenodo.25512996
Previous public versions: v1.0.3 https://doi.org/10.5281/zenodo.25643088, v1.0.2 https://doi.org/10.5281/zenodo.25641404, v1.0.1 https://doi.org/10.5281/zenodo.25638253, v1.0.0 https://doi.org/10.5281/zenodo.25512997

## Contents
- `paper.pdf`: 3-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_sign_lock.pdf`: Vector figure (2 panels).
- `raw/make_fig1.py`: Script that regenerates `fig1_sign_lock.pdf`.
- `verify_asym_floor_dual.py`: Pure exact-rational interval verifier (`fractions`, `math.isqrt`, `sys`; zero floating-point literals, zero `assert` statements, zero disk writes).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
Run the verifier in standard, optimized, and negative-control modes:
```sh
python3 -I -S -B -W error verify_asym_floor_dual.py
python3 -I -S -B -W error -O verify_asym_floor_dual.py
python3 -I -S -B -W error verify_asym_floor_dual.py --negative
```
Expected summary: `PASSED=14 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); non-zero exit status `2` for `--negative`; exit status `1` for unknown command-line flags.

Compile the manuscript:
```sh
pdflatex paper.tex && pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645120
