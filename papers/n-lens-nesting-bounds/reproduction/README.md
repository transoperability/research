# Nesting bounds and exact tree counts for general N-point-mass gravitational lens critical curves

Version 1.0.1 (1 January 2027) — Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

## Contents
- `Jung_2026_n-lens-nesting-bounds.pdf`: compiled 4-page A4 manuscript.
- `paper/main.tex`: LaTeX source file.
- `verification/verify_release.py`: pure-integer verifier (`census=5` for $N=1\dots 5$ under both $Z_{\mathrm{enc}}\le 2N-2$ and $Z_{\mathrm{enc}}=2N-2$, tree-metric bounds `max d`/`max d_pole`/`max k`, Table 1 witness membership, and positive/negative controls; unknown CLI flags exit `2`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856660
