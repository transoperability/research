# No positive limit cycles in the Banaji–Boros–Hofbauer three-reaction system

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/bbh_dulac_certificate.json`
- `proof_files/mapping_bbh_limit_cycle.md`
- `verification/BbhDulacBounds.lean`
- `verification/verify_bbh_limit_cycle.py`
- `witnesses/bbh_verification_report.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/BbhDulacBounds.lean`
- `/usr/bin/python3 -I -B verification/verify_bbh_limit_cycle.py`
- `lean -DwarningAsError=true verification/BbhDulacBounds.lean`
- `/usr/bin/python3 -I -B verification/verify_bbh_limit_cycle.py`
- `/usr/bin/python3 -I -B verification/verify_bbh_limit_cycle.py`
- `/usr/bin/python3 -I -B verification/verify_bbh_limit_cycle.py`
