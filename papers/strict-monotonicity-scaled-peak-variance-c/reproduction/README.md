# Strict Monotonicity of the Scaled Peak Variance and Non-Monotonicity of (m+1)(theta_m^*)^2

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.1, 21 December 2026  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `scaled_peak_monotonicity_v1.0.1.pdf` — Typeset 2-page A4 manuscript (Version 1.0.1).
- `paper.tex` — LaTeX source file.
- `verify_scaled_peak_monotonicity.py` — Pure standard-library exact rational verifier (`fractions:Fraction`, `sys`; zero floats).
- `raw/make_fig1.py` — Figure 1 generator (`matplotlib`, `numpy`, `pathlib:Path`).
- `raw/fig1.png` — 300 DPI raster figure included in the manuscript.
- `RUN_RECORD.txt` — Exact verification commands, AST import audit, and stdout snapshot.
- `CHANGELOG.md` — Release notes for Versions 1.0.0 and 1.0.1.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS.txt` — SHA-256 digests of the 9 archived files.

## Verification

```bash
python3 -I -B verify_scaled_peak_monotonicity.py
python3 -O verify_scaled_peak_monotonicity.py
python3 -I -B verify_scaled_peak_monotonicity.py --negative   # expects exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469635

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25488773
