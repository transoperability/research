# Non-Adjacency Deficit and Cut-Bridge Thresholds (1.0.0)

**Title:** Non-Adjacency Deficit and Cut-Bridge Thresholds for Non-Clique Pure-Module Peeling in Average-Degree-Equalized Coalition Games
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, South Korea; ORCID: 0009-0007-6512-3326)
**Concept DOI:** 10.5281/zenodo.24763403
**Version:** 1.0.0

## Contents
- `main.tex` — LaTeX source of the manuscript
- `main.pdf` — Compiled 3-page A4 PDF
- `verify_nonclique_peeling.py` — Standalone exact rational (`fractions.Fraction`) verifier
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Cryptographic checksums

## Reproduction
```bash
python3 -I -S -B verify_nonclique_peeling.py
python3 -I -B -O verify_nonclique_peeling.py
```
Expected output:
`THM1_CHECKS=639 EXHAUSTIVE_CONFIGS=126 ADV_CHECKS=3 NEG_CONTROLS=2 STATUS=PASS_ALL`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25397789
