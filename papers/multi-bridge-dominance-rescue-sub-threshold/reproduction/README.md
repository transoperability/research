# SELF-24763403-H46 (1.0.0)

**Title:** Multi-Bridge Dominance Rescue and Sub-Threshold Stabilization in Average-Degree-Equalized Coalition Games
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, South Korea; ORCID: 0009-0007-6512-3326)
**Concept DOI:** 10.5281/zenodo.24763403
**Release Status:** 1.0.0 (EXTERNAL_RELEASE: HOLD)

## Contents
- `main.tex` — LaTeX source of the manuscript
- `main.pdf` — Compiled 3-page A4 PDF
- `verify_multibridge_dominance.py` — Standalone exact rational (`fractions.Fraction`) verifier
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Cryptographic checksums

## Reproduction
```bash
python3 -I -B verify_multibridge_dominance.py
python3 -I -B -O verify_multibridge_dominance.py
```
Expected output:
`THM1_CHECKS=21 THM2_CHECKS=8 THM3_CHECKS=4 NEG_CONTROLS=2 STATUS=PASS_ALL`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622825
