# Cyclic cuts in cubic reductions of isolated-pentagon fullerenes after three vertex deletions

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/fullerene_gate1_proof.md`
- `verification/FullereneGate1Theory.lean`
- `verification/mapping_fullerene_gate1.md`
- `verification/verify_fullerene_gate1.py`
- `witnesses/ipr_n84_92_d23.json`
- `witnesses/n102_d23.csv`
- `witnesses/n102_d3_wit.txt`
- `witnesses/n84_92_d3_wit.txt`

## Replay

Run from this folder:

- `$HOME/.elan/bin/lean -DwarningAsError=true verification/FullereneGate1Theory.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_fullerene_gate1.py`
