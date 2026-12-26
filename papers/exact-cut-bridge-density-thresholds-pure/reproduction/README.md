# SELF-24763403-H44 (1.0.0)

**Title:** Exact Cut-Bridge Density Thresholds for Pure-Module Peeling in Average-Degree-Equalized Coalition Games
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, South Korea; ORCID: 0009-0007-6512-3326)
**Concept DOI:** 10.5281/zenodo.24763403
**Release Status:** 1.0.0 (EXTERNAL_RELEASE: HOLD)

## Contents
- `main.tex` — LaTeX source of the manuscript
- `main.pdf` — Compiled 3-page A4 PDF
- `verify_k_bridge_avg_eq.py` — Standalone exact rational (`fractions.Fraction`) verifier
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Cryptographic checksums

## Reproduction
```bash
python3 -I -B verify_k_bridge_avg_eq.py
python3 -I -B -O verify_k_bridge_avg_eq.py
```
Expected output:
`THM1_CHECKS=504 GRID_CHECKS=297 INSTANCE_CHECKS=14 NEG_CONTROLS=2 STATUS=PASS_ALL`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25397621
