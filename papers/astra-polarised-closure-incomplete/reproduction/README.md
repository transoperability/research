# Polarised closure ranks on four baseline graphs and at two Gaussian ring models

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY / transoperability.com · .org / ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (version `1.0.4`).
- `certificates/astra_closure_conditioning_proof.md`
- `verification/verify_astra_closure_v1.py` — core gauge-rank, slice-rank, ring-rank, and 384-tree conditioning verifier (pure-Python graph routines, `.convert_to(sp.QQ)` portability fix, `-O`-immune).
- `verification/verify_astra_closure_v2.py` — extended verifier (`C_3` spectral split, uniform-EVPA `GL(2,C)` absorption & parity congruence, step-size sensitivity, 49D row-space projector equality).
- `witnesses/astra_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_astra_closure_v1.py --time`
- `python3 -I -B verification/verify_astra_closure_v2.py --time`
- `python3 -O -I -B verification/verify_astra_closure_v1.py --time`
- `python3 -O -I -B verification/verify_astra_closure_v2.py --time`

Concept DOI: https://doi.org/10.5281/zenodo.24705124 (previous public version 1.0.3: https://doi.org/10.5281/zenodo.25534866)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622687
