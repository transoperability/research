# Exact Variance Ceiling, Coalescence Geometry, and Complete Fiber Phase Diagram of the Pinned-Endpoint Kurtosis Minimizer

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Version: 1.0.0 (21 December 2026)

## Contents
- `SELF-24961794-H102_v1.0.0.pdf` — 2-page A4 manuscript PDF
- `paper.tex` — LaTeX source
- `fig1_kurt_exact_fiber.pdf` — Vector Figure 1 (phase diagram and shared-evaluation sign flip)
- `verify_kurt_exact_fiber.py` — Pure stdlib exact rational verifier (`fractions.Fraction`, `sys`)
- `raw/make_fig1.py` — Deterministic generator for Figure 1 (`pathlib.Path`, `numpy`, `matplotlib`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS.txt`

## Verification Commands
```
python3 -I -B verify_kurt_exact_fiber.py
python3 -O verify_kurt_exact_fiber.py
python3 -I -B verify_kurt_exact_fiber.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466435
