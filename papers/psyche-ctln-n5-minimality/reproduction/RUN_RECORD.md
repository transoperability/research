# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `psyche-ctln-n5-minimality-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 12/12 OK; the file set equals the list |
| C1 verification/CtlnStructuralExclusion.lean | PASS | 0.6 s | 'row_domination_strict' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_ctln_n5_complete.py | PASS | 35.8 s | CTLN N=5 COMPLETE: 9607/9607 NON-CLIQUES CLOSED (twin=4216, mod3=260, rdom=4446, z3_2var=685, sat=0, unk=0) |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
