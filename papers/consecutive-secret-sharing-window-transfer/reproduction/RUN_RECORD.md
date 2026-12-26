# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `consecutive-secret-sharing-window-transfer-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/verify_shift_transfer_exact.py | PASS | 0.1 s | SHIFT_TRANSFER_ALL_PASS time=0.007s |
| C2 verification/verify_shift_transfer_exact.py | PASS | 0.1 s | CERT_OK k=4 W=7 B_shift=7/4 K=45/2 active=20 |
| C3 verification/ShiftTransferTheorem.lean | PASS | 0.3 s | 'ConsecutiveSSShiftTransfer.circle_window_misses_W' depends on axioms: [propext, Quot.sound] |
| C4 verification/verify_window_w11_c11_exact.py | PASS | 0.0 s | WINDOW_W11_C11_REPLAY_ALL_PASS negctrl=3/3 time=0.018s |
| C4 verification/verify_circle_c12_exact.py | PASS | 0.1 s | CIRCLE_C12_REPLAY_ALL_PASS negctrl=3/3 time=0.041s |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
