# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `aes-2r-asymmetry-and-5r-cluster-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/verify_aes_2r_asymmetry_and_5r_trail.py | PASS | 3.1 s | AES_2R_ASYMMETRY_5R_CLUSTER_PASS medp2_1to4=53*2^-34 medp2_4to1=49*2^-35 medp2_2to3_6of6=106,81,81,81,80,80 trail5r=2^-1 |
| C2 verification/aes_5r_cluster_921439.cpp | PASS | 213.1 s | exact_numerator (over 2^182) = 2486669413020 |
| tectonic main.tex | PASS |  | 0 warnings, 7 pages |
