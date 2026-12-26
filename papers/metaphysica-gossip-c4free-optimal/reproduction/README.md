# Minimum call counts for small graphs in bidirectional epistemic gossip

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (Version 1.0.3).
- `certificates/P5_d2_L9.cnf`
- `certificates/P5_d2_L9.drat`
- `certificates/Spider7_d2_L16.cnf`
- `certificates/Spider7_d2_L16.drat`
- `verification/verify_gossip_c4free.py`
- `verification/verify_path_propagation.py`
- `witnesses/gossip_witnesses.json`

## Replay

Run from this folder:

- `d=$(mktemp -d) && cp verification/verify_gossip_c4free.py verification/verify_path_propagation.py witnesses/gossip_witnesses.json $d/ && python3 -I -B $d/verify_gossip_c4free.py && python3 -I -B -O $d/verify_path_propagation.py`
- `drat-trim certificates/Spider7_d2_L16.cnf certificates/Spider7_d2_L16.drat`
- `drat-trim certificates/P5_d2_L9.cnf certificates/P5_d2_L9.drat`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639851
