# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `math-rack-simple-centerless-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C1 verification/RackSimpleCenterless.lean | PASS | 0.4 s | 'RackSimpleCenterless.psl3_prime_singer_no_tau' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_rack_simple_centerless_20261202.py | PASS | 0.2 s | VERIFIED_MATH_RACK_SIMPLE checks=154 fails=0 posctrl=4 negctrl=4 psl2_5=60 psl2_7=168 frob4=4/4 psl2_8_prim=72 q8_aut=48 |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
