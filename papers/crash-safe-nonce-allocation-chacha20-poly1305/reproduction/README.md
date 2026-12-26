# Crash-Safe Nonce Allocation for ChaCha20–Poly1305

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/NonceReservation.lean`
- `verification/lean_scope.md`
- `verification/verify_nonce_reservation.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_nonce_reservation.py`
- `lean -DwarningAsError=true verification/NonceReservation.lean`
