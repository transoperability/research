# Two laminar families at the tree-packing threshold of 3t/2

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/EndpointArithmetic.lean`
- `verification/endpoint_packing.py`
- `verification/endpoint_verify.py`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/EndpointArithmetic.lean`
- `python3 -I -B verification/endpoint_packing.py`
- `python3 -I -B -O verification/endpoint_verify.py`
