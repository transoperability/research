# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `stop-loss-strike-placement-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 8/8 OK; the file set equals the list |
| C1 verification/verify_combined_v_capability.py | PASS | 0.0 s | combined_V_PASS W1_duality_2dist=1/4 W2_StrikeMaster_symbolic&S5_nonunif_1/36<7/162=PROVED W3_NoiseShield=1/2 W4_Syn |
| paper-named verifier verification/verify_strike_placement_bounds.py | PASS | 0.3 s | STRIKE_BOUNDS_PASS C1_witness C2_cell_bound C3_closed_form C4_refutation_44over1701<1over36 C5_planar |
| tectonic main.tex | PASS |  | 0 warnings, 5 pages |
