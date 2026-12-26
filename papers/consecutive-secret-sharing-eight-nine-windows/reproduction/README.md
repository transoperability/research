# Consecutive secret sharing in windows of eight and nine sites

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `shift_farkas_w9_exact.json`
- `verification/ShiftTransferW9Bounds.lean`
- `verification/lean_scope.md`
- `verification/verify_shift_transfer_w9_exact.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_shift_transfer_w9_exact.py`
- `lean -DwarningAsError=true verification/ShiftTransferW9Bounds.lean`
