# One-node control of directed degree-five XOR networks at every odd order at least eleven

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `proof_files/mapping_vita_schur_infinite.md`
- `verification/VitaXorBnSchurInfinite.lean`
- `verification/verify_vita_schur_infinite.py`
- `witnesses/vita_schur_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/VitaXorBnSchurInfinite.lean`
- `/usr/bin/python3 -I -B verification/verify_vita_schur_infinite.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/VitaXorBnSchurInfinite.lean`
- `/usr/bin/python3 -I -B verification/verify_vita_schur_infinite.py`
