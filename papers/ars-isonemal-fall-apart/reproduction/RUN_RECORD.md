# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `ars-isonemal-fall-apart-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/IsonemalFallApartParity.lean | PASS | 2.0 s | 'transitive_two_scc_forces_even_n' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C1 verification/IsonemalFallApartParity.lean | PASS | 0.5 s | 'type1_mod4_eq_2_impossible' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_ars_isonemal_v2.py | PASS | 71.8 s | ALL_VERIFIED n=4..24 witnesses=236 n20=42+30 n24=134 mod4eq2=0 dt=71.75s |
| tectonic main.tex | PASS |  | 0 warnings, 11 pages |
