# Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)  
**Version:** 1.0.2  
**Concept DOI:** `10.5281/zenodo.25445472` (previous v1.0.1 DOI: `10.5281/zenodo.25849299`, earlier v1.0.0 DOI: `10.5281/zenodo.25445473`)  
**License:** CC-BY-4.0

## Contents

- `fibonacci-chamber-complexity_1.0.2.pdf` — Compiled manuscript (PDF).
- `main.tex` — LaTeX source of the manuscript.
- `fig_fibonacci_chamber.pdf` — Two-panel vector figure (`K = 4, 5` Klein sails and exhaustive `K_max(2, d, d)` for `2 <= d <= 60`).
- `verify_fibonacci_chamber.py` — Standalone exact integer/rational Python verification script (`fractions` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Summary of post-release review revisions from v1.0.0 through v1.0.2.
- `RUN_RECORD.md` — Deterministic build and verification record.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification

```bash
python3 -I -S -B -W error verify_fibonacci_chamber.py
python3 -I -S -B -O -W error verify_fibonacci_chamber.py
python3 -I -S -B -W error verify_fibonacci_chamber.py --negative   # exits with code 2
python3 -I -S -B -W error verify_fibonacci_chamber.py --bogus      # exits with code 2
sha256sum -c SHA256SUMS
```

## Build Parity

- Compiled manuscript: `fibonacci-chamber-complexity_1.0.2.pdf` (8 pp., A4, 160864 bytes)
- `fibonacci-chamber-complexity_1.0.2.pdf` SHA-256: `605f7be2a0b2473894df72b6afa2eecf04211a4ad5b5503f141f1e6b728ffe70`
- `main.tex` SHA-256: `cb5e874acca429bd1b5438911511c2e0e23245fa03bdec4015b75eaaea18176b`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25852496
