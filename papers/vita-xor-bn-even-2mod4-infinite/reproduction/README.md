# One-node control of loopless degree-six XOR networks at orders 14, 18, 22 and beyond

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/vita_even_2mod4_proof.md`
- `proof_files/VitaXorBnEven2Mod4.lean`
- `verification/mapping_vita_even_2mod4.md`
- `verification/verify_vita_even_2mod4.py`
- `witnesses/vita_even_2mod4_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/VitaXorBnEven2Mod4.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_vita_even_2mod4.py`
- `test -f certificates/vita_even_2mod4_proof.md && echo CERT_DOC_OK`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_vita_even_2mod4.py`
