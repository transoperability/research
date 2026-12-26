# Exact Quartic Factorization and Z[1/2]-Integrality of the Galois-Invariant Half of the Odd-Cycle Luce-Mixture Laurent Tower

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
- **Version:** `1.0.0` (19 December 2026)
- **Web:** https://transoperability.com · https://transoperability.org

## Contents
- `paper/main.pdf`: 3-page A4 manuscript (zero LaTeX warnings, zero overfulls).
- `paper/main.tex` and `paper/fig_hensel_half.pdf`: full reproducible LaTeX source and vector figure.
- `verification/verify_hensel_half.py`: standalone, read-only, standard-library Python 3.9+ exact rational verifier (zero floats, zero assertions, zero filesystem writes).
- `RUN_RECORD.md`: clean-room 4-way verification record and mutation test results.
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce
```bash
python3 verification/verify_hensel_half.py
```
Expected exit code `0`, `CHECKS_PASSED: 461/461`, stdout SHA-256 `85efd28dcabe54316d5378ce476e86b0139a0663dc0ac8fd70e78b765db77398`.

## Use of AI tools
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404959
