# Admissible ranges and stable extensions in compact argumentation frameworks of order ten

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/N10_DRAT_CERTIFICATE_20261204.md`
- `raw/C3FreeResidualGate.lean`
- `raw/ResidualGate.lean`
- `raw/seal_n10_all_drat.py`
- `verification/lean_mapping.md`
- `witnesses/seal_n10_all_drat_node2_20261204.log`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true raw/ResidualGate.lean`
- `cd raw && "$HOME/.elan/bin/lean" -DwarningAsError=true -o ResidualGate.olean ResidualGate.lean && LEAN_PATH=. "$HOME/.elan/bin/lean" -DwarningAsError=true C3FreeResidualGate.lean`
- `/usr/bin/python3 -I -B -O raw/seal_n10_all_drat.py`
