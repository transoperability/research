# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `crash-safe-nonce-allocation-chacha20-poly1305-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 8/8 OK; the file set equals the list |
| C1 verification/verify_nonce_reservation.py | PASS | 0.1 s | NONCE_RESERVATION_REPLAY_PASS states=967 transitions=2281 issues=466 controls=6 |
| C1 verification/NonceReservation.lean | PASS | 0.5 s | "NONCE_RESERVATION_LEAN_PASS" |
| tectonic main.tex | PASS |  | 0 warnings, 2 pages |
