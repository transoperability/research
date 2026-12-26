# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `math-additive-divisible-256-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/verify_divisible_256_20261202.py | PASS | 0.1 s | DIV256_PASS checks=12 fails=0 pg62_W=16_skew120=7_sec_mom=2176 planes=37_lines=28_beta=65 max_ell=11_sum=1382_slack |
| C2 verification/verify_divisible_256_20261202.py | PASS | 0.1 s | DIV256_PASS checks=12 fails=0 pg62_W=16_skew120=7_sec_mom=2176 planes=37_lines=28_beta=65 max_ell=11_sum=1382_slack |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
