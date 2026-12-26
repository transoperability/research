# Global Root Separation, Exact Pivot Invariance, and Monotone Branch Structure of the Pinned-Endpoint Kurtosis Minimizer

Version 1.0.0 (21 December 2026) — Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

## Contents
- `SELF-24961794-H100_v1.0.0.pdf`: compiled 2-page A4 manuscript.
- `paper.tex`: LaTeX source file.
- `fig1_kurt_global_ivt.pdf`: Figure 1 vector PDF.
- `raw/make_fig1.py`: Figure 1 generation script (strictly `pathlib.Path`).
- `verify_kurt_global_ivt.py`: exact rational verifier (`fractions`, `sys`; zero floats, zero asserts; dual-mode identical under `-I -B` and `-O`; `--negative` exits `1`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification
```bash
python3 -I -B verify_kurt_global_ivt.py
python3 -O verify_kurt_global_ivt.py
python3 -I -B verify_kurt_global_ivt.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466356
