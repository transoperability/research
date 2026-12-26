# Monotone cycles against alternating paths of orders three and four

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Project links: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper (Version 1.0.5).
- `paper/main.tex` — LaTeX source.
- `DISCOVERY.md`
- `raw/REPORT.md`
- `verification/OrderedRamseyMcAp.lean`
- `verification/lean_scope.md`
- `verification/verify_ordered_ramsey_mc_ap_20261203.py`
- `verification/verify_ordered_ramsey_mc_ap_v2.py`
- `witnesses/ordered_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_ordered_ramsey_mc_ap_20261203.py`
- `python3 -I -B verification/verify_ordered_ramsey_mc_ap_v2.py`
- `python3 -I -B -O verification/verify_ordered_ramsey_mc_ap_v2.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/OrderedRamseyMcAp.lean`

Concept DOI: https://doi.org/10.5281/zenodo.24789067
Previous released version (1.0.4): https://doi.org/10.5281/zenodo.25601793

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628786
