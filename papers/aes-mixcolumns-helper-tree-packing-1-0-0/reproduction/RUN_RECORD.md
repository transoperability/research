# Run record — version 1.0.0, 5 December 2026

Fresh unpack of `aes-mixcolumns-helper-tree-packing-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C2 verification/verify_aes_mixcol_global_lb55.py | PASS | 2.2 s | AES_MIXCOL_GLOBAL_LB55_PASS min1..6=[5, 4, 3, 4, 3, 2] dp[22]=31 dp[23]=33 s_min=23 L_ge=55 negctrl=3 small16_L_ge=28 bl |
| C2 certificates/AesMixColGlobalLB55.lean | PASS | 3.1 s | 'AesMixColGlobalLB55.small_gate_bound' depends on axioms: [propext, Quot.sound] |
| tectonic main.tex | PASS |  | 0 warnings, 3 pages |
