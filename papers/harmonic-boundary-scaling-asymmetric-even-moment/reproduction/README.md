# Harmonic-Boundary Scaling of Asymmetric Even-Moment Envelopes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0, 21 December 2026  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `harmonic_boundary_scaling_v1.0.0.pdf` — Typeset 2-page A4 manuscript (Version 1.0.0).
- `paper.tex` — LaTeX source file.
- `verify_harmonic_boundary_scaling.py` — Pure standard-library exact rational verifier (`fractions:Fraction`, `sys`; zero floats).
- `raw/make_fig1.py` — Figure 1 generator (`matplotlib`, `numpy`, `pathlib:Path`).
- `raw/fig1.png` — 300 DPI raster figure included in the manuscript.
- `RUN_RECORD.txt` — Exact verification commands, AST import audit, and stdout snapshot.
- `CHANGELOG.md` — Release notes for Version 1.0.0.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS.txt` — SHA-256 digests of the 9 archived files.

## Verification

```bash
python3 -I -B verify_harmonic_boundary_scaling.py
python3 -O verify_harmonic_boundary_scaling.py
python3 -I -B verify_harmonic_boundary_scaling.py --negative   # expects exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469593
