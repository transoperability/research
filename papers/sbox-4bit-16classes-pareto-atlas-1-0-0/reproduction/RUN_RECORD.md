# Run record — version 1.0.0, 6 December 2026

Fresh unpack of `sbox-4bit-16classes-pareto-atlas-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 14/14 OK; the file set equals the list |
| C1 verification/verify_sbox_16classes_pareto.py | PASS | 1.7 s | SBOX_16CLASSES_PARETO_ALL_PASS time=1.697s |
| C2 verification/Optimal4BitPareto.lean | PASS | 1.9 s | "PARETO_LEAN_PASS" |
| C2 verification/indep_sbox_pareto.py | PASS | 10.7 s | PARETO_INDEPENDENT_PASS |
| tectonic main.tex | PASS |  | 0 warnings, 4 pages |
