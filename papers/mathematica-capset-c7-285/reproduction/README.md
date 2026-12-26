# A conditional upper bound of 285 for caps in AG(7,3)

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/TARGET_NOTE.md`
- `proof_files/mapping_capset_c7_285.md`
- `verification/CapsetC7_285.lean`
- `verification/verify_capset_c7_285.py`
- `witnesses/SHA256SUMS`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/CapsetC7_285.lean`
- `/usr/bin/python3 -I -B -O verification/verify_capset_c7_285.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/CapsetC7_285.lean`
- `/usr/bin/python3 -I -B -O verification/verify_capset_c7_285.py`
