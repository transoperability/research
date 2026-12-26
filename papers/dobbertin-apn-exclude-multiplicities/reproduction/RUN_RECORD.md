# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `dobbertin-apn-exclude-multiplicities-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/verify_dobbertin_n5_n10_exact.py | PASS | 0.3 s | DOBBERTIN_APN_EXCLUDE_N25_PASS n5=3,6 n10=159,183 rn_5to25_nonneg_mod6=OK negctrl=3 time=0.26s |
| C2 verification/dobbertin_exclude_fwht.cpp | PASS | 7.0 s | n=25 (t=5, d=1082399, gcd=1): e_min=5585909, d_lower_bound=5585910, e_max=5597461, mult0_min=5592405, mult0_max=5592405, |
| tectonic main.tex | PASS |  | 0 warnings, 7 pages |
