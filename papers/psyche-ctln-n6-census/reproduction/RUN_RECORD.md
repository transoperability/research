# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `psyche-ctln-n6-census-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 16/16 OK; the file set equals the list |
| C1 proof_files/CtlnN6Census.lean | PASS | 0.3 s | 'CtlnN6Census.three_motifs_exact_positive_equilibria' depends on axioms: [propext] |
| C2 verification/verify_psyche_ctln_v1.py | PASS | 26.9 s | CTLN_N6_VERIFIED surv3025=3025 hurwitz874=874 closed_py=861 closed_z3=10 motifs=3 q_bracket=29/25..7/6 |
| tectonic main.tex | PASS |  | 0 warnings, 10 pages |
