# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `binary-branch-numbers-circulant-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C2 verification/verify.py | PASS | 0.4 s | m=8 n=32 D(A)=6 D(A^T)=6 singular_submatrices=0 thm1prime_bound=59 PASS |
| C2 verification/verify_bitbranch_d6_20261205.py | PASS | 0.2 s | BITBRANCH_D6_PASS m16: D=6,Dt=6,thm1'=30 / m32: D=6,Dt=6,thm1'=59 (0.23s) |
| tectonic main.tex | PASS |  | 0 warnings, 5 pages |
