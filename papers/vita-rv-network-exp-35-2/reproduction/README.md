# Star bounds at 35/2 in the component model of reticulation-visible phylogenetic networks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/SOURCES.md`
- `raw/REPORT.md`
- `verification/RvNetworkExp35.lean`
- `verification/lean_scope.md`
- `verification/verify_rv_exp35.py`
- `witnesses/rv_cluster_certificates.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/RvNetworkExp35.lean`
- `/usr/bin/python3 -I -B verification/verify_rv_exp35.py`
