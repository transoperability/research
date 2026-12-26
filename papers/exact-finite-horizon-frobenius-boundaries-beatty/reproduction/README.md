# Exact Finite-Horizon Frobenius Boundaries, Beatty-Defect Hole Counts, and Dual-Cap Cut-Cone Realizability

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)
- **Web**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: `1.0.2`
- **DOI**: `10.5281/zenodo.25547648` (placeholder)
- **Previous public version (1.0.1)**: `10.5281/zenodo.25510624`
- **Version 1.0.0**: `10.5281/zenodo.25446180`
- **License**: CC-BY-4.0

## Contents

- `dualcap_frob_boundary_1.0.2.pdf` — Compiled manuscript (9 pages, A4, vector figure included).
- `main.tex` — Complete LaTeX source.
- `fig_dualcap_frob.pdf` — Two-panel vector figure (Beatty-defect hole domes and three-block Apéry thresholds).
- `verify_dualcap_frob.py` — Standalone zero-dependency exact integer and rational (`fractions`, `sys`) verification script.
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Build and verification record.
- `SHA256SUMS` — Cryptographic checksums for all release files.

## Reproducibility

Run the standalone verifier in isolated normal, optimized, and negative-control modes (Python 3.8+ required, no external packages):

```bash
python3 -I -S -B verify_dualcap_frob.py
python3 -I -S -B -O verify_dualcap_frob.py
python3 -I -S -B verify_dualcap_frob.py --negative # Expected exit code: 2
```

Zenodo record and replay archive: https://doi.org/10.5281/zenodo.25547648 (placeholder)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547648
