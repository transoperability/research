# Verification of the input manuscript

The checks below were run on the 13 December 2026 submission. The publication build uses Tectonic and a fresh checksum list.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/U1SqChiralN7.lean | UNCHANGED (v1.0.0) | 1.5 s | 'branch1_ratio_strictly_increasing' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_u1sq_n7_v1.py | PASS | 0.1 s | ALL_VERIFIED H<=2_hits=0 H_min=3 poly_grid=49x2 distinct_samples=16 |
| C3 verification/verify_mod3_height3_v1.py | PASS | 0.1 s | strict_h2_sets=12288 x_balanced=1056 mod3_obstructed=1056 surviving_h2=0 witness_h3_valid=True |
| pdflatex main.tex (2 passes) | PASS |  | 0 errors, 0 warnings, 14 pages |
