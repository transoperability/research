# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `informatica-mixed-covering-kolev-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/MixedCoveringBounds.lean | PASS | 1.1 s | 'MixedCoveringBounds.triple_d2_unique_point' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_mixed_covering.py | PASS | 3.1 s | VERIFIED_OK posctrl=5/5 a3_18_dist>=3 cnf_exact=True drat_verified=True w1=10 w2=40 w3=192 triple_d2=260 conflicts=6075  |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
