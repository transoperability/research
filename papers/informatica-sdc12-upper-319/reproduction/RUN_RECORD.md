# Run record — version 1.0.3, 4 December 2026

Fresh unpack of `informatica-sdc12-upper-319-1.0.3.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 21/21 OK; the file set equals the list |
| C1 certificates/VT320_UPPER_319_FULL.zip | PASS | 286.5 s | CLOSED: size 320 is impossible; larger codes would have a size-320 subset. |
| C1 verification/VT319OuterCover.lean | PASS | 4.7 s | 'outer_profile_covered' depends on axioms: [propext, Quot.sound] |
| C1 certificates/check_sdc12_fee_cover.py | PASS | 0.1 s | MISSING_LEAF_CONTROL_PASS feeproof_21_21_1365-1_2218-0_2902-0_3414-0_2388-0_2734-0_2394-1.json {1365: 1, 2218: 0, 2386:  |
| C2 verification/check_vt0.py | PASS | 0.0 s | VT0_12 size 316 deletion_correcting True |
| C3 verification/audit_sdc12_independent.py | PASS | 70.3 s | SDC12_INDEPENDENT_AUDIT_PASS total_dt=70.29s |
| tectonic main.tex | PASS |  | 0 warnings, 4 pages |
