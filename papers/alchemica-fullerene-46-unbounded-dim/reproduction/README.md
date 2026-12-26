# The smallest (4,6)-fullerene of metric dimension four

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/enum_completeness_proof.md`
- `proof_files/fullerene_46_proof.md`
- `proof_files/mapping_fullerene_46.md`
- `verification/Fullerene46Unbounded.lean`
- `verification/verify_fullerene_46_enum_v8_20.py`
- `verification/verify_fullerene_46_unbounded.py`
- `witnesses/enum_v8_20_witnesses.json`
- `witnesses/fullerene_46_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/Fullerene46Unbounded.lean`
- `/usr/bin/python3 -I -B -O verification/verify_fullerene_46_unbounded.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/Fullerene46Unbounded.lean`
- `/usr/bin/python3 -I -B -O verification/verify_fullerene_46_unbounded.py`
- `/usr/bin/python3 -I -B -O verification/verify_fullerene_46_enum_v8_20.py`
