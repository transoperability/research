# Welfare below 0.793291 for seller-offering with arbitrary price caps

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.3`).
- `paper/main.tex` — LaTeX source.
- `DISCOVERY.md`
- `raw/REPORT.md`
- `verification/SellerOfferingCap.lean`
- `verification/lean_scope.md`
- `verification/verify_seller_cap_20261203.py` — exact rational evaluation of buyer-value and gap caps.
- `verification/verify_gap_structure_and_small_example.py` — exact pure-integer verification of the $2\times 2$ gap-cap example, the $820+40+901=1{,}761$ probe decomposition, and piecewise constancy.
- `witnesses/seller_cap_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/SellerOfferingCap.lean`
- `python3 -I -B verification/verify_seller_cap_20261203.py`
- `python3 -I -B verification/verify_gap_structure_and_small_example.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25229885
