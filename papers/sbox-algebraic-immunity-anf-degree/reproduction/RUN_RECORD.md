# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `sbox-algebraic-immunity-anf-degree-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/verify_sbox_algebraic_immunity.py | PASS | 0.1 s | SBOX_ALG_CERT_PASS count=5 aes_deg=7_r2=39_bad_r2=38 4bit_r2=P21_M21_S21_G21 negctrl=3 time=0.02s |
| C1 verification/indep_sbox_ai.py | PASS | 0.3 s | INDEP_SBOX_AI_DONE all_match=True wall=0.23s |
| tectonic main.tex | PASS |  | 0 warnings, 3 pages |
