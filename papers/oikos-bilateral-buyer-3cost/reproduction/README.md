# A welfare guarantee of 0.82 for buyer-offering with a reserve on a three-cost parameter cube

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.2`).
- `paper/main.tex` — LaTeX source.
- `verification/BuyerOfferingThreeCost.lean`
- `verification/lean_scope.md`
- `verification/verify_3cost_20261204.py` — exact rational interval proof on $[1/20, 1]^3$.
- `verification/verify_independence_and_below_1_20.py` — exact rational verification of the $[1/25, 1/20]$ and $[1/100, 1/20]$ extensions, the $[1/1000, 1/20]$ interval-certificate breakdown, and exact grid evaluations.
- `witnesses/k3_witnesses.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/BuyerOfferingThreeCost.lean`
- `python3 -I -B verification/verify_3cost_20261204.py`
- `python3 -I -B verification/verify_independence_and_below_1_20.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25230124
