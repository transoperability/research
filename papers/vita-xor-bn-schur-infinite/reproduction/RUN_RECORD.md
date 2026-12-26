# Run record — version 1.0.0, 4 December 2026

Fresh unpack of `vita-xor-bn-schur-infinite-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/VitaXorBnSchurInfinite.lean | PASS | 0.2 s | 'VitaXorBnSchurInfinite.thm_4t3_res_gcd_and_f4' depends on axioms: [propext] |
| C1 verification/verify_vita_schur_infinite.py | PASS | 1.1 s | SCHUR_INFINITE_VERIFIED_OK sym_biv=True res_4t1_gcd=1 res_4t3_gcd=7_f4_closed=True 4t1_dims=48(13..201) 4t3_dims=48 |
| C2 verification/VitaXorBnSchurInfinite.lean | PASS | 0.2 s | 'VitaXorBnSchurInfinite.thm_4divk_universal_diff' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_vita_schur_infinite.py | PASS | 1.1 s | SCHUR_INFINITE_VERIFIED_OK sym_biv=True res_4t1_gcd=1 res_4t3_gcd=7_f4_closed=True 4t1_dims=48(13..201) 4t3_dims=48 |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
