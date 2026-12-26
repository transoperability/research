# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `mathematica-parity-separated-bias-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/verify_parity_bias_20261202.py | PASS | 1.0 s | PARITY_BIAS_PASS dp_max_n=4000 conj10_1_even=all(8..4000) rmk10_2=all(2..4000) conj10_3_even=all(2..4000) cu |
| C1 verification/verify_parity_bias_eq26_20261202.py | PASS | 1.1 s | PARITY_EQ26_PASS eq_set=[2,6] strict_other_even_le_4000=True negctrl=1/1 |
| C2 verification/verify_parity_bias_20261202.py | PASS | 1.1 s | PARITY_BIAS_PASS dp_max_n=4000 conj10_1_even=all(8..4000) rmk10_2=all(2..4000) conj10_3_even=all(2..4000) cu |
| C3 verification/verify_parity_bias_20261202.py | PASS | 1.1 s | PARITY_BIAS_PASS dp_max_n=4000 conj10_1_even=all(8..4000) rmk10_2=all(2..4000) conj10_3_even=all(2..4000) cu |
| tectonic main.tex | PASS |  | 0 warnings, 6 pages |
