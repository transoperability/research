# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `techne-overhang-n5-global-bp1-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/TechneOverhangN5Bp1_v2.lean | PASS | 0.7 s | 'TechneOverhangN5Bp1.parabolic_2481_count' does not depend on any axioms |
| C1 verification/verify_techne_n5_bp1_v3.py | PASS | 3.9 s | TECHNE_OVERHANG_N5_BP1_VERIFIED py=3.12.13 z5_exact=True s5_gt_13_10=True n22_root_signs=(neg,pos) n22_farkas_hi=-0.2402 |
| C2 verification/TechneOverhangN5Bp1_v2.lean | PASS | 0.6 s | 'TechneOverhangN5Bp1.loaded_spine_4k_le_n' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_techne_n5_bp1_v3.py | PASS | 3.8 s | TECHNE_OVERHANG_N5_BP1_VERIFIED py=3.12.13 z5_exact=True s5_gt_13_10=True n22_root_signs=(neg,pos) n22_farkas_hi=-0.2402 |
| C4 verification/verify_techne_n5_bp1_v3.py | PASS | 4.1 s | TECHNE_OVERHANG_N5_BP1_VERIFIED py=3.12.13 z5_exact=True s5_gt_13_10=True n22_root_signs=(neg,pos) n22_farkas_hi=-0.2402 |
| tectonic main.tex | PASS |  | 0 warnings, 13 pages |
