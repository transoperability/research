# Run record — version 1.0.1, 2 December 2026

Fresh unpack of `ars-perkins-quilt-f121-1.0.1.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/verify_perkins.py | PASS | 0.1 s | PASS SAT UPPER_BOUND_f121   n=121 N=20 gcd=1 area=14641 exact_cover=OK |
| C2 verification/verify_perkins.py | PASS | 0.1 s | ALL PERKINS F121 VERIFICATION CHECKS PASS (0 FAIL) |
| C3 verification/verify_perkins.py | PASS | 0.1 s | PASS SCALING_PILOT n=12..30 (N=10..14) verified; conservative step ratio=9.09x -> projected unconstrained N=19 ~ 1.84e+1 |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
