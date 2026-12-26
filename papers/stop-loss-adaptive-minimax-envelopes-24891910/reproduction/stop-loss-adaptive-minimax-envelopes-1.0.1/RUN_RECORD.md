# Run record — version 1.0.1, 7 December 2026

Fresh unpack of `stop-loss-adaptive-minimax-envelopes-1.0.1.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 7/7 OK; the file set equals the list |
| C1 verification/verify_alpha_rho_matching_upper.py | PASS | 0.3 s | STOPLOSS_MATCHING_PASS AR1_TelescopingCap_1_2 AR2_AdaptiveUpper_9_4q2(9_runs) AR3_WitnessReplay(256_grids,1093_pairs) negctrl= |
| C2 verification/verify_adaptive_lower.py | PASS | 0.1 s | ADAPTIVE_LOWER_CHECK_PASS grids=2048 |
| tectonic main.tex | PASS |  | 0 warnings, 4 pages |
