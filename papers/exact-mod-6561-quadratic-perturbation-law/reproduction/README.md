# Exact Mod-6561 Quadratic Perturbation Law and Two-Digit Ternary Splitting

Version: 1.0.0 (2026-12-19)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Websites: https://transoperability.com · https://transoperability.org

## Contents
- `paper/main.pdf` — 3-page A4 manuscript (Theorem 1, Proposition 2, Figure 1, Table 1, Open Questions, AI Disclosure).
- `paper/main.tex` — LaTeX source.
- `paper/fig_mod6561_exc5.pdf` — Vector figure (exact mod-6561 splitting and ternary valuation tree).
- `verification/verify_mod6561_exc5.py` — Standalone, read-only pure-Python exact verifier (Python 3.9+/3.12+ stdlib only, zero floats/asserts/eval/exec, 23/23 exact checks).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduce Verification
```bash
python3 verification/verify_mod6561_exc5.py
```
Expected exit code: `0`, `CHECKS_PASSED: 23/23`, stdout SHA-256 `0a6ef779a4e932792040ef7cc0465c2f210d2b52aaf82340b6816738cc23b9c3`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25407260
