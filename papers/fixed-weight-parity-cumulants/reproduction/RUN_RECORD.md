# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `fixed-weight-parity-cumulants-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 7/7 OK; the file set equals the list |
| C1 verification/verify_hqc_v51_higher_cumulants.py | PASS | 0.1 s | HQC_V51_57_PASS H3_1_Krawtchouk_k1_4_Exact H3_2_Cyclotomic_F11(1650_pairs)_SignFlip H3_3_HQC135_v51_Cumulants_VarRed neg |
| C2 verification/verify_parity_moments.py | PASS | 0.1 s | VERIFIED_FIXED_WEIGHT_PARITY checks=48 |
| tectonic main.tex | PASS |  | 0 warnings, 3 pages |
