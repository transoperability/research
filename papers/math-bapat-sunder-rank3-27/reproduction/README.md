# A real rank-three counterexample of order 27 to the Bapat–Sunder eigenvalue conjecture

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/DISCOVERY_v2.md`
- `inputs/GIANTS_v2.md`
- `inputs/SOURCES.md`
- `raw/REPORT.md`
- `raw/REPORT_v2.md`
- `verification/BapatSunderReal.lean`
- `verification/REPLAY_LOG_20261203.txt`
- `verification/lean_scope.md`
- `verification/verify_bapat_sunder_rank3_27.py`
- `witnesses/rank3_n27_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/BapatSunderReal.lean`
- `/usr/bin/python3 -I -B verification/verify_bapat_sunder_rank3_27.py`
