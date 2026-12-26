# An upper bound of 319 for binary single-deletion-correcting codes of length 12

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/VT320_UPPER_319_FULL.zip`
- `certificates/audit_sdc12_global_three_independent.py`
- `certificates/check_sdc12_fee_cover.py`
- `certificates/sdc12_companion_replay.log`
- `certificates/sdc12_fee_cover.log`
- `certificates/sdc12_independent_audit.log`
- `verification/VT12_WEIGHT_CAP_REPLAY_v1.1.zip`
- `verification/VT12_WEIGHT_CAP_REPLAY_v1.2.zip`
- `verification/VT319OuterCover.lean`
- `verification/audit_sdc12_independent.py`
- `verification/caps_cover.py`
- `verification/check_fee_profiles_independent.py`
- `verification/check_vt0.py`
- `verification/replay_sdc12_companion.py`
- `verification/verify_vt0_lower.py`
- `witnesses/vt0_12.txt`

## Replay

Run from this folder:

- `python3 -u -S -B verification/replay_sdc12_companion.py`
- `lean -DwarningAsError=true verification/VT319OuterCover.lean`
- `python3 -I -B certificates/check_sdc12_fee_cover.py`
- `python3 -I -B verification/check_vt0.py`
- `python3 -I -B verification/audit_sdc12_independent.py # Requires Python 3.10 or newer.`
