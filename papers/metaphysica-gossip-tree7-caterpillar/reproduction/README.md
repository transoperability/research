# Depth-two gossip in sixteen calls on seven-vertex caterpillars

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/Spider7_d2_L16.cnf`
- `certificates/Spider7_d2_L16.drat`
- `verification/verify_tree7_all11.py`
- `witnesses/tree7_all11.json`

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS`
- `python3 -I -B verification/verify_tree7_all11.py`

- `d=$(mktemp -d) && cp verification/verify_tree7_all11.py witnesses/tree7_all11.json $d/ && python3 -I -B -O $d/verify_tree7_all11.py`
- `drat-trim certificates/Spider7_d2_L16.cnf certificates/Spider7_d2_L16.drat`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25230365
