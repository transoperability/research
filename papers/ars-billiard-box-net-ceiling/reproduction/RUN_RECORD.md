# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `ars-billiard-box-net-ceiling-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/BilliardBoxCeiling.lean | PASS | 2.2 s | 'ArsBilliardCeiling.three_reflection_obstruction_mod2N' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_symmetric_strip.py | PASS | 0.1 s | VERIFIED_ARS_BILLIARD_BOX_CEILING crt_families=3(4_8_16) n15_collapses=2((6,10),(10,6)) pq_ok=4/4 no_3center=N3..44(42/4 |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
