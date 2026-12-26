# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `mathematica-capset-c7-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/verify_capset_c7.py | PASS | 1.3 s | [TARGET-1] (7,288) allowed=213: d_all=+16.771810, d_no111=+6.587374, d_no_both=-10656/1093 (-9.749314) |
| C2 verification/verify_capset_c7.py | PASS | 1.5 s | ALL CHECKS PASS (0 FAIL, elapsed=1.44s) -> (7,288) REDUCTION + {111,110,67} & {110,110,68} ELIMINATION VERIFIED |
| C3 verification/verify_capset_c7_v2.py | PASS | 1.7 s | ALL CHECKS PASS (0 FAIL, elapsed=1.58s) -> (7,288) REDUCTION + FULL {111,110,67}, {110,110,68}, {112,109,67} ELIMINATION |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
