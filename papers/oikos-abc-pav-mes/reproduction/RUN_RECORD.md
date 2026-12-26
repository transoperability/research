# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `oikos-abc-pav-mes-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/verify_oikos_abc_v1.py | PASS | 1.3 s | ABC_PAV_MES_VERIFIED glued=4 n3_k12=True n3_k9_mes=True n3_pav_1swap_impossible=2..11 |
| C2 verification/verify_oikos_abc_v1.py | PASS | 1.2 s | ABC_PAV_MES_VERIFIED glued=4 n3_k12=True n3_k9_mes=True n3_pav_1swap_impossible=2..11 |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
