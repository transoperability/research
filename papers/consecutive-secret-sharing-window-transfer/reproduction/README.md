# Fixed-window entropy bounds for consecutive secret sharing

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `shift_farkas_exact.json`
- `verification/ShiftTransferTheorem.lean`
- `verification/lean_scope.md`
- `verification/verify_circle_c12_exact.py`
- `verification/verify_shift_transfer_exact.py`
- `verification/verify_window_w11_c11_exact.py`

## Replay

Run from this folder:

- `/usr/bin/python3 -I -B -O verification/verify_shift_transfer_exact.py`
- `/usr/bin/python3 -I -B -O verification/verify_shift_transfer_exact.py`
- `lean -DwarningAsError=true verification/ShiftTransferTheorem.lean`
- `python3 -I -B -O verification/verify_window_w11_c11_exact.py`
- `python3 -I -B -O verification/verify_circle_c12_exact.py`
