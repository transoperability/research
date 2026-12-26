# Run record — version 1.0.1, 2 December 2026

Fresh unpack of `ars-mondrian-m67-1.0.1.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 16/16 OK; the file set equals the list |
| C1 verification/verify_mondrian.py | PASS | 10.4 s | PASS OEIS n=67 k=20 defect=16 (exact cover & non-congruent OK) |
| C2 verification/verify_mondrian.py | PASS | 9.3 s | PASS DP67 windows=64 band=[165..1120] total=93349 (<< 1e8 gate) k_range=[4..26] k<=7=1051 |
| C3 verification/verify_mondrian.py | PASS | 8.8 s | ALL MONDRIAN M67 VERIFICATION CHECKS PASS (0 FAIL) |
| C3 verification/verify_side9_exact.py | PASS | 0.0 s | PASS n=9 defect<=5 exact exhaustive first-uncovered check: 2/2 UNSAT (total_nodes=451) => M(9) >= 6 |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
