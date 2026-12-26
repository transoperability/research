# Monotone Prefix-Permutation Cross-Spine Ambient Absorption in Weighted Graph Burning

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: `0009-0007-6512-3326`)
- **Version**: 1.0.0 (December 16, 2026)
- **Concept DOI**: `10.5281/zenodo.25064290`
- **Web**: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — Two-column LaTeX manuscript.
- `prefix_perm_cross_spine_absorption_1.0.0.pdf` — Compiled 2-page PDF.
- `verification/verify.py` — Pure-integer dual-mode verifier (`--mode=exact` Dijkstra and `--mode=alt` Floyd-Warshall).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing Verification
```bash
python3 -B verification/verify.py --mode=exact --out exact.json
python3 -B verification/verify.py --mode=alt --out alt.json
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623475
