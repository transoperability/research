# One-node controllability of directed 7-7-XOR Boolean networks at every odd order from 15

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/vita_odd_k7_proof.md`
- `proof_files/VitaXorBnOddK7.lean`
- `verification/__pycache__/verify_vita_odd_k7.cpython-312.pyc`
- `verification/mapping_vita_odd_k7.md`
- `verification/verify_vita_odd_k7.py`
- `witnesses/k7_witnesses.json`

## Replay

Run from this folder:

- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_vita_odd_k7.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/VitaXorBnOddK7.lean`
- `test -f certificates/vita_odd_k7_proof.md && echo CERT_DOC_OK`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_vita_odd_k7.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/VitaXorBnOddK7.lean`
- `test -f certificates/vita_odd_k7_proof.md && echo CERT_DOC_OK`
